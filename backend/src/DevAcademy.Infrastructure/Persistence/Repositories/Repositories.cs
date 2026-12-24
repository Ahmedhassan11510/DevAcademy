using DevAcademy.Application.Abstractions;
using DevAcademy.Domain.Entities;
using Microsoft.EntityFrameworkCore;

namespace DevAcademy.Infrastructure.Persistence.Repositories;

// كل الاستعلامات LINQ مُعامَلة تلقائيًا من EF Core (ضد SQL Injection)،
// والقراءة بـ AsNoTracking وProjection عند الحاجة، وPagination في الداتابيز لا في الذاكرة.

public class TrackRepository(AppDbContext db) : ITrackRepository
{
    public async Task<IReadOnlyList<Track>> GetAllAsync(CancellationToken ct) =>
        await db.Tracks.AsNoTracking().OrderBy(t => t.SortOrder).ToListAsync(ct);

    public Task<bool> ExistsAsync(string slug, CancellationToken ct) =>
        db.Tracks.AnyAsync(t => t.Slug == slug, ct);
}

public class LessonRepository(AppDbContext db) : ILessonRepository
{
    public async Task<IReadOnlyList<Lesson>> GetPublishedAsync(string? trackSlug, CancellationToken ct)
    {
        var query = db.Lessons.AsNoTracking().Where(l => l.IsPublished);
        if (!string.IsNullOrWhiteSpace(trackSlug))
            query = query.Where(l => l.TrackSlug == trackSlug);
        return await query.OrderBy(l => l.TrackSlug).ThenBy(l => l.SortOrder).ToListAsync(ct);
    }

    public Task<Lesson?> GetBySlugAsync(string slug, CancellationToken ct) =>
        db.Lessons.AsNoTracking().FirstOrDefaultAsync(l => l.Slug == slug && l.IsPublished, ct);

    public Task<Lesson?> GetByIdAsync(int id, CancellationToken ct) =>
        db.Lessons.FirstOrDefaultAsync(l => l.Id == id, ct);   // Tracking: سيُعدل أو يُحذف

    public Task<bool> SlugExistsAsync(string slug, int? exceptId, CancellationToken ct) =>
        db.Lessons.AnyAsync(l => l.Slug == slug && (exceptId == null || l.Id != exceptId), ct);

    public void Add(Lesson lesson) => db.Lessons.Add(lesson);
    public void Remove(Lesson lesson) => db.Lessons.Remove(lesson);
}

public class InterviewRepository(AppDbContext db) : IInterviewRepository
{
    public async Task<IReadOnlyList<InterviewQuestion>> GetAsync(string? topic, string? level, CancellationToken ct)
    {
        var query = db.InterviewQuestions.AsNoTracking();
        if (!string.IsNullOrWhiteSpace(topic)) query = query.Where(q => q.Topic == topic);
        if (!string.IsNullOrWhiteSpace(level)) query = query.Where(q => q.Level == level);
        return await query.OrderBy(q => q.SortOrder).ToListAsync(ct);
    }
}

public class AiToolRepository(AppDbContext db) : IAiToolRepository
{
    public async Task<IReadOnlyList<AiTool>> GetAllAsync(CancellationToken ct) =>
        await db.AiTools.AsNoTracking().OrderBy(t => t.SortOrder).ToListAsync(ct);
}

public class UserRepository(AppDbContext db) : IUserRepository
{
    public Task<User?> GetByEmailAsync(string email, CancellationToken ct) =>
        db.Users.FirstOrDefaultAsync(u => u.Email == email, ct);

    public Task<User?> GetByIdAsync(int id, CancellationToken ct) =>
        db.Users.AsNoTracking().FirstOrDefaultAsync(u => u.Id == id, ct);

    public Task<bool> EmailExistsAsync(string email, CancellationToken ct) =>
        db.Users.AnyAsync(u => u.Email == email, ct);

    public void Add(User user) => db.Users.Add(user);
}

public class RefreshTokenRepository(AppDbContext db) : IRefreshTokenRepository
{
    public Task<RefreshToken?> GetByHashAsync(string tokenHash, CancellationToken ct) =>
        db.RefreshTokens.Include(t => t.User)
            .FirstOrDefaultAsync(t => t.TokenHash == tokenHash, ct);

    public void Add(RefreshToken token) => db.RefreshTokens.Add(token);

    public async Task RevokeAllForUserAsync(int userId, CancellationToken ct)
    {
        var active = await db.RefreshTokens
            .Where(t => t.UserId == userId && t.RevokedAtUtc == null)
            .ToListAsync(ct);
        foreach (var token in active) token.RevokedAtUtc = DateTime.UtcNow;
    }
}

public class ProgressRepository(AppDbContext db) : IProgressRepository
{
    public async Task<IReadOnlyList<int>> GetCompletedLessonIdsAsync(int userId, CancellationToken ct) =>
        await db.UserProgress.AsNoTracking()
            .Where(p => p.UserId == userId)
            .Select(p => p.LessonId)
            .ToListAsync(ct);

    public Task<bool> LessonExistsAsync(int lessonId, CancellationToken ct) =>
        db.Lessons.AnyAsync(l => l.Id == lessonId && l.IsPublished, ct);

    public async Task CompleteAsync(int userId, int lessonId, CancellationToken ct)
    {
        var exists = await db.UserProgress.AnyAsync(
            p => p.UserId == userId && p.LessonId == lessonId, ct);
        if (exists) return;                                     // Idempotent: تكرار آمن
        db.UserProgress.Add(new UserProgress { UserId = userId, LessonId = lessonId });
        await db.SaveChangesAsync(ct);
    }

    public async Task UncompleteAsync(int userId, int lessonId, CancellationToken ct)
    {
        var row = await db.UserProgress.FirstOrDefaultAsync(
            p => p.UserId == userId && p.LessonId == lessonId, ct);
        if (row is null) return;
        db.UserProgress.Remove(row);
        await db.SaveChangesAsync(ct);
    }
}
