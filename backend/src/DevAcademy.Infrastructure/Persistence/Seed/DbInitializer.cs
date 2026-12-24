using DevAcademy.Application.Abstractions;
using DevAcademy.Domain.Entities;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Logging;

namespace DevAcademy.Infrastructure.Persistence.Seed;

/// <summary>
/// تهيئة الداتابيز عند الإقلاع: إنشاء/ترحيل الـ Schema ثم زرع المحتوى وحساب أدمن
/// من الإعدادات إن وُجد. لا يوجد أدمن افتراضي في Production من غير إعداد صريح.
/// </summary>
public static class DbInitializer
{
    public static async Task InitializeAsync(
        AppDbContext db, IConfiguration config, IPasswordHasher hasher,
        ILogger logger, CancellationToken ct = default)
    {
        var provider = config["Database:Provider"] ?? "SqlServer";
        if (provider.Equals("InMemory", StringComparison.OrdinalIgnoreCase))
        {
            await db.Database.EnsureCreatedAsync(ct);
            logger.LogWarning("Database provider is InMemory: البيانات تضيع عند إيقاف السيرفر (للتجربة فقط)");
        }
        else if (db.Database.GetMigrations().Any())
        {
            await db.Database.MigrateAsync(ct);
        }
        else
        {
            await db.Database.EnsureCreatedAsync(ct);
            logger.LogWarning("لا توجد Migrations، تم إنشاء الـ Schema بـ EnsureCreated. أنشئ Migration قبل Production");
        }

        if (!await db.Tracks.AnyAsync(ct))
        {
            db.Tracks.AddRange(ContentSeed.Tracks);
            db.Lessons.AddRange(ContentSeed.Lessons);
            db.InterviewQuestions.AddRange(ContentSeed.Questions);
            db.AiTools.AddRange(ContentSeed.AiTools);
            await db.SaveChangesAsync(ct);
            logger.LogInformation("تم زرع المحتوى: {Tracks} مسارات، {Lessons} درسًا، {Questions} سؤال انترفيو",
                ContentSeed.Tracks.Count, ContentSeed.Lessons.Count, ContentSeed.Questions.Count);
        }

        var adminEmail = config["Seed:AdminEmail"]?.Trim().ToLowerInvariant();
        var adminPassword = config["Seed:AdminPassword"];
        if (!string.IsNullOrWhiteSpace(adminEmail) && !string.IsNullOrWhiteSpace(adminPassword)
            && !await db.Users.AnyAsync(u => u.Email == adminEmail, ct))
        {
            db.Users.Add(new User
            {
                Name = config["Seed:AdminName"] ?? "مدير المنصة",
                Email = adminEmail,
                PasswordHash = hasher.Hash(adminPassword),
                Role = Roles.Admin,
            });
            await db.SaveChangesAsync(ct);
            logger.LogInformation("تم إنشاء حساب الأدمن من الإعدادات: {Email}", adminEmail);
        }
    }
}
