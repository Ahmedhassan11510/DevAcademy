using DevAcademy.Domain.Entities;

namespace DevAcademy.Application.Abstractions;

// عقود الطبقة الداخلية: Application تعرّف ما تحتاجه، وInfrastructure تنفذه.
// الاعتماد دائمًا للداخل، فتبديل SQL Server أو MemoryCache لا يلمس منطق الشغل.

public interface IUnitOfWork
{
    Task<int> SaveChangesAsync(CancellationToken ct = default);
}

public interface ITrackRepository
{
    Task<IReadOnlyList<Track>> GetAllAsync(CancellationToken ct);
    Task<bool> ExistsAsync(string slug, CancellationToken ct);
}

public interface ILessonRepository
{
    Task<IReadOnlyList<Lesson>> GetPublishedAsync(string? trackSlug, CancellationToken ct);
    Task<Lesson?> GetBySlugAsync(string slug, CancellationToken ct);
    Task<Lesson?> GetByIdAsync(int id, CancellationToken ct);
    Task<bool> SlugExistsAsync(string slug, int? exceptId, CancellationToken ct);
    void Add(Lesson lesson);
    void Remove(Lesson lesson);
}

public interface IInterviewRepository
{
    Task<IReadOnlyList<InterviewQuestion>> GetAsync(string? topic, string? level, CancellationToken ct);
}

public interface IAiToolRepository
{
    Task<IReadOnlyList<AiTool>> GetAllAsync(CancellationToken ct);
}

public interface IUserRepository
{
    Task<User?> GetByEmailAsync(string email, CancellationToken ct);
    Task<User?> GetByIdAsync(int id, CancellationToken ct);
    Task<bool> EmailExistsAsync(string email, CancellationToken ct);
    void Add(User user);
}

public interface IRefreshTokenRepository
{
    Task<RefreshToken?> GetByHashAsync(string tokenHash, CancellationToken ct);
    void Add(RefreshToken token);
    Task RevokeAllForUserAsync(int userId, CancellationToken ct);
}

public interface IProgressRepository
{
    Task<IReadOnlyList<int>> GetCompletedLessonIdsAsync(int userId, CancellationToken ct);
    Task<bool> LessonExistsAsync(int lessonId, CancellationToken ct);
    Task CompleteAsync(int userId, int lessonId, CancellationToken ct);
    Task UncompleteAsync(int userId, int lessonId, CancellationToken ct);
}

/// <summary>كاش بسيط بعقد خاص بنا: MemoryCache اليوم، Redis بكرة من غير تغيير الخدمات.</summary>
public interface ICacheService
{
    bool TryGet<T>(string key, out T? value);
    void Set<T>(string key, T value, TimeSpan ttl);
    void Remove(string key);
}

public interface IPasswordHasher
{
    string Hash(string password);
    bool Verify(string password, string hash);
}

public interface ITokenService
{
    (string Token, DateTime ExpiresAtUtc) CreateAccessToken(User user);
    string CreateRefreshToken();
    string HashToken(string rawToken);
    TimeSpan RefreshTokenLifetime { get; }
}
