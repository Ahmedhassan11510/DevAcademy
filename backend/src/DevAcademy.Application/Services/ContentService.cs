using DevAcademy.Application.Abstractions;
using DevAcademy.Application.Common;
using DevAcademy.Application.Dtos;
using DevAcademy.Domain.Entities;

namespace DevAcademy.Application.Services;

public interface IContentService
{
    Task<IReadOnlyList<TrackDto>> GetTracksAsync(CancellationToken ct);
    Task<IReadOnlyList<LessonListDto>> GetLessonsAsync(string? trackSlug, string? level, CancellationToken ct);
    Task<LessonDto> GetLessonAsync(string slug, CancellationToken ct);
    Task<IReadOnlyList<LessonListDto>> SearchLessonsAsync(string term, CancellationToken ct);
    Task<IReadOnlyList<QuestionDto>> GetQuestionsAsync(string? topic, string? level, CancellationToken ct);
    Task<IReadOnlyList<AiToolDto>> GetAiToolsAsync(CancellationToken ct);
    Task<StatsDto> GetStatsAsync(CancellationToken ct);
    Task<LessonDto> CreateLessonAsync(LessonUpsertRequest req, CancellationToken ct);
    Task<LessonDto> UpdateLessonAsync(int id, LessonUpsertRequest req, CancellationToken ct);
    Task DeleteLessonAsync(int id, CancellationToken ct);
}

/// <summary>
/// محتوى تعليمي يُقرأ كثيرًا ويُعدل نادرًا = مرشح مثالي لنمط Cache-Aside:
/// اقرأ من الكاش، عند الغياب املأه من الداتابيز، وأبطل الكاش فورًا عند أي تعديل.
/// </summary>
public class ContentService(
    ITrackRepository tracks,
    ILessonRepository lessons,
    IInterviewRepository questions,
    IAiToolRepository aiTools,
    ICacheService cache,
    IUnitOfWork unitOfWork) : IContentService
{
    private static readonly TimeSpan Ttl = TimeSpan.FromMinutes(10);

    public async Task<IReadOnlyList<TrackDto>> GetTracksAsync(CancellationToken ct)
    {
        if (cache.TryGet<IReadOnlyList<TrackDto>>("tracks", out var cached)) return cached!;
        var all = await GetAllLessonsAsync(ct);
        var result = (await tracks.GetAllAsync(ct))
            .Select(t => TrackDto.From(t, all.Count(l => l.TrackSlug == t.Slug)))
            .ToList();
        cache.Set("tracks", result, Ttl);
        return result;
    }

    public async Task<IReadOnlyList<LessonListDto>> GetLessonsAsync(string? trackSlug, string? level, CancellationToken ct)
    {
        var all = await GetAllLessonsAsync(ct);
        IEnumerable<LessonListDto> query = all;
        if (!string.IsNullOrWhiteSpace(trackSlug))
            query = query.Where(l => l.TrackSlug == trackSlug.Trim().ToLowerInvariant());
        if (!string.IsNullOrWhiteSpace(level))
            query = query.Where(l => l.Level == level.Trim());
        return query.ToList();
    }

    public async Task<LessonDto> GetLessonAsync(string slug, CancellationToken ct)
    {
        var key = $"lesson:{slug}";
        if (cache.TryGet<LessonDto>(key, out var cached)) return cached!;
        var lesson = await lessons.GetBySlugAsync(slug, ct)
            ?? throw new NotFoundException("الدرس غير موجود");
        var dto = LessonDto.From(lesson);
        cache.Set(key, dto, Ttl);
        return dto;
    }

    public async Task<IReadOnlyList<LessonListDto>> SearchLessonsAsync(string term, CancellationToken ct)
    {
        term = (term ?? "").Trim();
        if (term.Length < 2) return [];
        // بحث عميق: العنوان والملخص والوسوم أولًا، ثم نص الدرس وشرحه المفصّل
        var all = await lessons.GetPublishedAsync(null, ct);
        bool Hit(string? text) => text?.Contains(term, StringComparison.OrdinalIgnoreCase) == true;
        return all
            .Select(l => (Lesson: l, Rank:
                Hit(l.Title) ? 0 :
                Hit(l.Summary) || Hit(l.Tags) ? 1 :
                Hit(l.KeyPoints) || Hit(l.Body) || Hit(l.SectionsJson) ? 2 : -1))
            .Where(x => x.Rank >= 0)
            .OrderBy(x => x.Rank).ThenBy(x => x.Lesson.SortOrder)
            .Take(30)
            .Select(x => LessonListDto.From(x.Lesson))
            .ToList();
    }

    public async Task<IReadOnlyList<QuestionDto>> GetQuestionsAsync(string? topic, string? level, CancellationToken ct)
    {
        var key = $"questions:{topic ?? "all"}:{level ?? "all"}";
        if (cache.TryGet<IReadOnlyList<QuestionDto>>(key, out var cached)) return cached!;
        var result = (await questions.GetAsync(topic, level, ct)).Select(QuestionDto.From).ToList();
        cache.Set(key, result, Ttl);
        return result;
    }

    public async Task<IReadOnlyList<AiToolDto>> GetAiToolsAsync(CancellationToken ct)
    {
        if (cache.TryGet<IReadOnlyList<AiToolDto>>("ai-tools", out var cached)) return cached!;
        var result = (await aiTools.GetAllAsync(ct)).Select(AiToolDto.From).ToList();
        cache.Set("ai-tools", result, Ttl);
        return result;
    }

    public async Task<StatsDto> GetStatsAsync(CancellationToken ct)
    {
        var trackList = await GetTracksAsync(ct);
        var all = await GetAllLessonsAsync(ct);
        var qs = await GetQuestionsAsync(null, null, ct);
        var tools = await GetAiToolsAsync(ct);
        return new StatsDto(trackList.Count, all.Count, qs.Count, tools.Count, all.Sum(l => l.Minutes));
    }

    // ---------- Admin: تعديل المحتوى مع إبطال الكاش فورًا ----------
    public async Task<LessonDto> CreateLessonAsync(LessonUpsertRequest req, CancellationToken ct)
    {
        await ValidateUpsertAsync(req, exceptId: null, ct);
        var lesson = new Lesson();
        Apply(lesson, req);
        lessons.Add(lesson);
        await unitOfWork.SaveChangesAsync(ct);
        InvalidateLessonCaches(lesson.TrackSlug, lesson.Slug);
        return LessonDto.From(lesson);
    }

    public async Task<LessonDto> UpdateLessonAsync(int id, LessonUpsertRequest req, CancellationToken ct)
    {
        var lesson = await lessons.GetByIdAsync(id, ct)
            ?? throw new NotFoundException("الدرس غير موجود");
        await ValidateUpsertAsync(req, exceptId: id, ct);
        var oldTrack = lesson.TrackSlug;
        var oldSlug = lesson.Slug;
        Apply(lesson, req);
        await unitOfWork.SaveChangesAsync(ct);
        InvalidateLessonCaches(oldTrack, oldSlug);
        InvalidateLessonCaches(lesson.TrackSlug, lesson.Slug);
        return LessonDto.From(lesson);
    }

    public async Task DeleteLessonAsync(int id, CancellationToken ct)
    {
        var lesson = await lessons.GetByIdAsync(id, ct)
            ?? throw new NotFoundException("الدرس غير موجود");
        lessons.Remove(lesson);
        await unitOfWork.SaveChangesAsync(ct);
        InvalidateLessonCaches(lesson.TrackSlug, lesson.Slug);
    }

    private async Task<IReadOnlyList<LessonListDto>> GetAllLessonsAsync(CancellationToken ct)
    {
        if (cache.TryGet<IReadOnlyList<LessonListDto>>("lessons:all", out var cached)) return cached!;
        var result = (await lessons.GetPublishedAsync(null, ct)).Select(LessonListDto.From).ToList();
        cache.Set("lessons:all", result, Ttl);
        return result;
    }

    private void InvalidateLessonCaches(string trackSlug, string slug)
    {
        cache.Remove("lessons:all");
        cache.Remove("tracks");
        cache.Remove($"lesson:{slug}");
        _ = trackSlug; // القوائم كلها مشتقة من lessons:all فإبطالها يكفي
    }

    private async Task ValidateUpsertAsync(LessonUpsertRequest req, int? exceptId, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(req.Title) || req.Title.Length > 200)
            throw new ValidationException("عنوان الدرس مطلوب وبحد أقصى 200 حرف");
        if (string.IsNullOrWhiteSpace(req.Slug) || req.Slug.Any(char.IsWhiteSpace))
            throw new ValidationException("الـ Slug مطلوب وبلا مسافات");
        if (req.Level is not ("مبتدئ" or "متوسط" or "متقدم"))
            throw new ValidationException("المستوى يجب أن يكون: مبتدئ أو متوسط أو متقدم");
        if (req.Minutes is < 1 or > 600)
            throw new ValidationException("مدة الدرس بين دقيقة و600 دقيقة");
        if (!await tracks.ExistsAsync(req.TrackSlug, ct))
            throw new ValidationException("المسار غير موجود");
        if (await lessons.SlugExistsAsync(req.Slug, exceptId, ct))
            throw new ConflictException("يوجد درس بنفس الـ Slug");
    }

    private static void Apply(Lesson lesson, LessonUpsertRequest req)
    {
        lesson.TrackSlug = req.TrackSlug.Trim().ToLowerInvariant();
        lesson.Slug = req.Slug.Trim().ToLowerInvariant();
        lesson.Title = req.Title.Trim();
        lesson.Level = req.Level;
        lesson.Minutes = req.Minutes;
        lesson.Summary = req.Summary?.Trim() ?? "";
        lesson.Body = req.Body ?? "";
        lesson.KeyPoints = req.KeyPoints ?? "";
        lesson.CodeTitle = req.CodeTitle ?? "";
        lesson.Code = req.Code ?? "";
        lesson.Exercise = req.Exercise ?? "";
        lesson.Tags = req.Tags ?? "";
        lesson.SortOrder = req.SortOrder;
        lesson.IsPublished = req.IsPublished;
    }
}
