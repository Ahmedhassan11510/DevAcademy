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

        // مزامنة المحتوى: أول تشغيل يزرع الكل، وأي تحديث محتوى لاحق (دروس/أسئلة جديدة
        // أو شرح مفصّل) يوصل للداتابيز الموجودة من غير حذف تقدم المستخدمين أو دروس الأدمن
        var needsSync = await db.Tracks.CountAsync(ct) != ContentSeed.Tracks.Count
            || await db.Lessons.CountAsync(ct) < ContentSeed.Lessons.Count
            || await db.InterviewQuestions.CountAsync(ct) < ContentSeed.Questions.Count
            || await db.Lessons.AnyAsync(l => l.SectionsJson == "[]" || l.LessonGroup == "", ct);
        if (needsSync)
        {
            var tracks = await db.Tracks.ToDictionaryAsync(t => t.Slug, ct);
            foreach (var seed in ContentSeed.Tracks)
            {
                if (tracks.TryGetValue(seed.Slug, out var track))
                {
                    track.Name = seed.Name; track.Icon = seed.Icon; track.Color = seed.Color;
                    track.Tagline = seed.Tagline; track.Description = seed.Description;
                    track.SortOrder = seed.SortOrder;
                }
                else db.Tracks.Add(seed);
            }

            var lessons = await db.Lessons.ToDictionaryAsync(l => l.Slug, ct);
            foreach (var seed in ContentSeed.Lessons)
            {
                if (lessons.TryGetValue(seed.Slug, out var lesson))
                {
                    lesson.TrackSlug = seed.TrackSlug; lesson.Title = seed.Title;
                    lesson.Level = seed.Level; lesson.LessonGroup = seed.LessonGroup;
                    lesson.Minutes = seed.Minutes;
                    lesson.Summary = seed.Summary; lesson.Body = seed.Body;
                    lesson.KeyPoints = seed.KeyPoints; lesson.CodeTitle = seed.CodeTitle;
                    lesson.Code = seed.Code; lesson.Exercise = seed.Exercise;
                    lesson.Tags = seed.Tags; lesson.SortOrder = seed.SortOrder;
                    lesson.SectionsJson = seed.SectionsJson;
                    lesson.ComparisonJson = seed.ComparisonJson;
                }
                else db.Lessons.Add(seed);
            }

            var questions = await db.InterviewQuestions
                .ToDictionaryAsync(q => q.Topic + "|" + q.Question, ct);
            foreach (var seed in ContentSeed.Questions)
            {
                if (questions.TryGetValue(seed.Topic + "|" + seed.Question, out var question))
                {
                    question.Level = seed.Level; question.Answer = seed.Answer;
                    question.Detail = seed.Detail; question.Example = seed.Example;
                    question.FollowUpsJson = seed.FollowUpsJson; question.Tip = seed.Tip;
                    question.SortOrder = seed.SortOrder;
                }
                else db.InterviewQuestions.Add(seed);
            }

            if (!await db.AiTools.AnyAsync(ct)) db.AiTools.AddRange(ContentSeed.AiTools);
            await db.SaveChangesAsync(ct);
            logger.LogInformation("تمت مزامنة المحتوى: {Tracks} مسارات، {Lessons} درسًا، {Questions} سؤال انترفيو",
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
