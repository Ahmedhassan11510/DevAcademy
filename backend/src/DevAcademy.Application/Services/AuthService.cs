using System.Net.Mail;
using DevAcademy.Application.Abstractions;
using DevAcademy.Application.Common;
using DevAcademy.Application.Dtos;
using DevAcademy.Domain.Entities;

namespace DevAcademy.Application.Services;

public interface IAuthService
{
    Task<AuthSession> RegisterAsync(RegisterRequest req, CancellationToken ct);
    Task<AuthSession> LoginAsync(LoginRequest req, CancellationToken ct);
    Task<AuthSession> RefreshAsync(string? refreshToken, CancellationToken ct);
    Task LogoutAsync(string? refreshToken, CancellationToken ct);
    Task<UserDto> GetMeAsync(int userId, CancellationToken ct);
}

public class AuthService(
    IUserRepository users,
    IRefreshTokenRepository refreshTokens,
    IPasswordHasher hasher,
    ITokenService tokens,
    IUnitOfWork unitOfWork) : IAuthService
{
    public async Task<AuthSession> RegisterAsync(RegisterRequest req, CancellationToken ct)
    {
        var name = (req.Name ?? "").Trim();
        var email = NormalizeEmail(req.Email);
        if (name.Length is < 3 or > 100)
            throw new ValidationException("الاسم بين 3 و100 حرف");
        if (!IsValidEmail(email))
            throw new ValidationException("البريد الإلكتروني غير صحيح");
        ValidatePassword(req.Password);
        if (await users.EmailExistsAsync(email, ct))
            throw new ConflictException("هذا البريد مسجل من قبل، سجل دخولك");

        // الدور دائمًا Student من الباك إند، لا نقبله من العميل أبدًا (منع تصعيد صلاحيات)
        var user = new User
        {
            Name = name,
            Email = email,
            PasswordHash = hasher.Hash(req.Password),
            Role = Roles.Student,
        };
        users.Add(user);
        await unitOfWork.SaveChangesAsync(ct);
        return await IssueSessionAsync(user, ct);
    }

    public async Task<AuthSession> LoginAsync(LoginRequest req, CancellationToken ct)
    {
        var email = NormalizeEmail(req.Email);
        var user = await users.GetByEmailAsync(email, ct);

        // رسالة موحدة حتى لا نكشف هل البريد مسجل أم لا (منع تعداد الحسابات)
        if (user is null || !user.IsActive || !hasher.Verify(req.Password ?? "", user.PasswordHash))
            throw new UnauthorizedException("البريد أو كلمة السر غير صحيحة");

        return await IssueSessionAsync(user, ct);
    }

    public async Task<AuthSession> RefreshAsync(string? refreshToken, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(refreshToken))
            throw new UnauthorizedException("الجلسة غير موجودة، سجل دخولك");

        var stored = await refreshTokens.GetByHashAsync(tokens.HashToken(refreshToken), ct)
            ?? throw new UnauthorizedException("الجلسة غير صالحة، سجل دخولك");

        if (stored.RevokedAtUtc is not null)
        {
            // توكن ملغي استُخدم مرة أخرى = نسخة مسروقة غالبًا: أبطل كل جلسات المستخدم
            await refreshTokens.RevokeAllForUserAsync(stored.UserId, ct);
            await unitOfWork.SaveChangesAsync(ct);
            throw new UnauthorizedException("تم إنهاء كل الجلسات لأسباب أمنية، سجل دخولك من جديد");
        }
        if (stored.ExpiresAtUtc <= DateTime.UtcNow || !stored.User.IsActive)
            throw new UnauthorizedException("انتهت الجلسة، سجل دخولك من جديد");

        // Rotation: القديم يموت الآن ويصدر بديل جديد
        stored.RevokedAtUtc = DateTime.UtcNow;
        return await IssueSessionAsync(stored.User, ct);
    }

    public async Task LogoutAsync(string? refreshToken, CancellationToken ct)
    {
        if (string.IsNullOrWhiteSpace(refreshToken)) return;
        var stored = await refreshTokens.GetByHashAsync(tokens.HashToken(refreshToken), ct);
        if (stored is not null && stored.RevokedAtUtc is null)
        {
            stored.RevokedAtUtc = DateTime.UtcNow;
            await unitOfWork.SaveChangesAsync(ct);
        }
    }

    public async Task<UserDto> GetMeAsync(int userId, CancellationToken ct)
    {
        var user = await users.GetByIdAsync(userId, ct)
            ?? throw new NotFoundException("المستخدم غير موجود");
        return UserDto.From(user);
    }

    private async Task<AuthSession> IssueSessionAsync(User user, CancellationToken ct)
    {
        var (access, accessExpires) = tokens.CreateAccessToken(user);
        var refreshRaw = tokens.CreateRefreshToken();
        var refreshExpires = DateTime.UtcNow.Add(tokens.RefreshTokenLifetime);
        refreshTokens.Add(new RefreshToken
        {
            UserId = user.Id,
            TokenHash = tokens.HashToken(refreshRaw), // نخزن الـ Hash فقط
            ExpiresAtUtc = refreshExpires,
        });
        await unitOfWork.SaveChangesAsync(ct);
        return new AuthSession(
            new AuthResponse(UserDto.From(user), access, accessExpires),
            refreshRaw, refreshExpires);
    }

    private static string NormalizeEmail(string? email) => (email ?? "").Trim().ToLowerInvariant();

    private static bool IsValidEmail(string email)
    {
        try { return new MailAddress(email).Address == email && email.Length <= 256; }
        catch { return false; }
    }

    private static void ValidatePassword(string? password)
    {
        if (string.IsNullOrEmpty(password) || password.Length < 8)
            throw new ValidationException("كلمة السر 8 أحرف على الأقل");
        if (!password.Any(char.IsLetter) || !password.Any(char.IsDigit))
            throw new ValidationException("كلمة السر يجب أن تحتوي حروفًا وأرقامًا");
    }
}

public interface IProgressService
{
    Task<IReadOnlyList<int>> GetCompletedAsync(int userId, CancellationToken ct);
    Task CompleteAsync(int userId, int lessonId, CancellationToken ct);
    Task UncompleteAsync(int userId, int lessonId, CancellationToken ct);
}

public class ProgressService(IProgressRepository progress) : IProgressService
{
    public Task<IReadOnlyList<int>> GetCompletedAsync(int userId, CancellationToken ct) =>
        progress.GetCompletedLessonIdsAsync(userId, ct);

    public async Task CompleteAsync(int userId, int lessonId, CancellationToken ct)
    {
        if (!await progress.LessonExistsAsync(lessonId, ct))
            throw new NotFoundException("الدرس غير موجود");
        // UserId يأتي من التوكن في الـ Controller، لا من جسم الطلب (منع IDOR)
        await progress.CompleteAsync(userId, lessonId, ct);
    }

    public Task UncompleteAsync(int userId, int lessonId, CancellationToken ct) =>
        progress.UncompleteAsync(userId, lessonId, ct);
}
