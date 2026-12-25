using System.Text.Json;
using DevAcademy.Domain.Entities;

namespace DevAcademy.Application.Dtos;

// DTOs منفصلة عن Entities: نرجع للعميل الحقول المطلوبة فقط، بلا تسريب داخلي.

public record TrackDto(string Slug, string Name, string Icon, string Color,
    string Tagline, string Description, int SortOrder, int LessonCount)
{
    public static TrackDto From(Track t, int lessonCount) =>
        new(t.Slug, t.Name, t.Icon, t.Color, t.Tagline, t.Description, t.SortOrder, lessonCount);
}

public record LessonListDto(int Id, string TrackSlug, string Slug, string Title,
    string Level, string Group, int Minutes, string Summary, IReadOnlyList<string> Tags, int SortOrder)
{
    public static LessonListDto From(Lesson l) => new(l.Id, l.TrackSlug, l.Slug, l.Title,
        l.Level, l.LessonGroup, l.Minutes, l.Summary, Split(l.Tags, ','), l.SortOrder);

    internal static IReadOnlyList<string> Split(string value, char sep) =>
        string.IsNullOrWhiteSpace(value)
            ? []
            : value.Split(sep, StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries);
}

public record LessonSectionDto(string Title, string Explanation, string Example, string Mistake);
public record ComparisonDto(string Title, IReadOnlyList<string> Headers,
    IReadOnlyList<IReadOnlyList<string>> Rows);

public record LessonDto(int Id, string TrackSlug, string Slug, string Title, string Level,
    string Group, int Minutes, string Summary, IReadOnlyList<string> Body, IReadOnlyList<string> KeyPoints,
    string CodeTitle, string Code, string Exercise, IReadOnlyList<string> Tags, int SortOrder,
    IReadOnlyList<LessonSectionDto> Sections, ComparisonDto? Comparison)
{
    private static readonly JsonSerializerOptions JsonOptions = new() { PropertyNameCaseInsensitive = true };

    public static LessonDto From(Lesson l) => new(l.Id, l.TrackSlug, l.Slug, l.Title, l.Level,
        l.LessonGroup, l.Minutes, l.Summary,
        l.Body.Split("\n\n", StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries),
        LessonListDto.Split(l.KeyPoints, '\n'),
        l.CodeTitle, l.Code, l.Exercise, LessonListDto.Split(l.Tags, ','), l.SortOrder,
        Parse<List<LessonSectionDto>>(l.SectionsJson) ?? [],
        Parse<ComparisonDto>(l.ComparisonJson));

    private static T? Parse<T>(string json)
    {
        try { return JsonSerializer.Deserialize<T>(json, JsonOptions); }
        catch (JsonException) { return default; }
    }
}

public record QuestionDto(int Id, string Topic, string Level, string Question, string Answer,
    string Detail, string Example, IReadOnlyList<string> FollowUps, string Tip)
{
    public static QuestionDto From(InterviewQuestion q) => new(q.Id, q.Topic, q.Level,
        q.Question, q.Answer, q.Detail, q.Example, ParseFollowUps(q.FollowUpsJson), q.Tip);

    private static IReadOnlyList<string> ParseFollowUps(string json)
    {
        try { return JsonSerializer.Deserialize<List<string>>(json) ?? []; }
        catch (JsonException) { return []; }
    }
}

public record AiToolDto(int Id, string Name, string Category, string BestFor,
    string HowToUse, string PromptExample, string Caution)
{
    public static AiToolDto From(AiTool t) =>
        new(t.Id, t.Name, t.Category, t.BestFor, t.HowToUse, t.PromptExample, t.Caution);
}

public record StatsDto(int Tracks, int Lessons, int Questions, int AiTools, int TotalMinutes);

// ---- Auth ----
public record RegisterRequest(string Name, string Email, string Password);
public record LoginRequest(string Email, string Password);
public record UserDto(int Id, string Name, string Email, string Role)
{
    public static UserDto From(User u) => new(u.Id, u.Name, u.Email, u.Role);
}

/// <summary>ما يرجع للفرونت: Access Token قصير فقط. الـ Refresh يروح في HttpOnly Cookie.</summary>
public record AuthResponse(UserDto User, string AccessToken, DateTime AccessTokenExpiresAtUtc);

/// <summary>نتيجة داخلية تحمل الـ Refresh الخام ليضعه الـ Controller في الكوكي، لا يخرج في JSON.</summary>
public record AuthSession(AuthResponse Response, string RefreshToken, DateTime RefreshTokenExpiresAtUtc);

// ---- Admin ----
public record LessonUpsertRequest(
    string TrackSlug, string Slug, string Title, string Level, int Minutes,
    string Summary, string Body, string KeyPoints, string CodeTitle, string Code,
    string Exercise, string Tags, int SortOrder, bool IsPublished);
