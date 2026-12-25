namespace DevAcademy.Domain.Entities;

/// <summary>أدوار المستخدمين. الدور يأتي من الباك إند فقط، لا يقبله التسجيل من العميل أبدًا.</summary>
public static class Roles
{
    public const string Admin = "Admin";
    public const string Student = "Student";
}

public abstract class BaseEntity
{
    public int Id { get; set; }
    public DateTime CreatedAtUtc { get; set; } = DateTime.UtcNow;
}

/// <summary>مسار تعليمي: dotnet / angular / ionic / sql / ai / security</summary>
public class Track : BaseEntity
{
    public string Slug { get; set; } = "";
    public string Name { get; set; } = "";
    public string Icon { get; set; } = "";
    public string Color { get; set; } = "";
    public string Tagline { get; set; } = "";
    public string Description { get; set; } = "";
    public int SortOrder { get; set; }
}

public class Lesson : BaseEntity
{
    public string TrackSlug { get; set; } = "";
    public string Slug { get; set; } = "";
    public string Title { get; set; } = "";
    public string Level { get; set; } = "";          // Fresh / Junior / Mid / Senior / Lead
    /// <summary>القسم/الموضوع داخل المسار (مثل: OOP بالتفصيل، Entity Framework والأداء).</summary>
    public string LessonGroup { get; set; } = "";
    public int Minutes { get; set; }
    public string Summary { get; set; } = "";
    public string Body { get; set; } = "";           // فقرات مفصولة بسطر فارغ
    public string KeyPoints { get; set; } = "";      // نقطة في كل سطر
    public string CodeTitle { get; set; } = "";
    public string Code { get; set; } = "";
    public string Exercise { get; set; } = "";
    public string Tags { get; set; } = "";           // مفصولة بفاصلة
    /// <summary>شرح مفصّل لكل نقطة (JSON): عنوان وشرح ومثال وغلطة شائعة.</summary>
    public string SectionsJson { get; set; } = "[]";
    /// <summary>جدول مقارنة "الفرق بين ده وده" (JSON) أو null.</summary>
    public string ComparisonJson { get; set; } = "null";
    public int SortOrder { get; set; }
    public bool IsPublished { get; set; } = true;

    /// <summary>Optimistic Concurrency: يمنع ضياع تعديل متزامن (يرجع 409 بدل الكتابة الصامتة).</summary>
    public byte[] RowVersion { get; set; } = [];
}

public class InterviewQuestion : BaseEntity
{
    public string Topic { get; set; } = "";          // نفس Slug المسار
    public string Level { get; set; } = "";          // Fresh / Junior / Mid / Senior / Tech Lead / Project Manager
    public string Question { get; set; } = "";
    public string Answer { get; set; } = "";
    /// <summary>شرح مفصّل ورا الإجابة المختصرة + مثال + أسئلة متابعة (JSON array).</summary>
    public string Detail { get; set; } = "";
    public string Example { get; set; } = "";
    public string FollowUpsJson { get; set; } = "[]";
    public string Tip { get; set; } = "";
    public int SortOrder { get; set; }
}

public class AiTool : BaseEntity
{
    public string Name { get; set; } = "";
    public string Category { get; set; } = "";
    public string BestFor { get; set; } = "";
    public string HowToUse { get; set; } = "";
    public string PromptExample { get; set; } = "";
    public string Caution { get; set; } = "";
    public int SortOrder { get; set; }
}

public class User : BaseEntity
{
    public string Name { get; set; } = "";
    public string Email { get; set; } = "";
    /// <summary>BCrypt Hash فقط. كلمة السر الصريحة لا تُخزن ولا تُسجل في اللوج أبدًا.</summary>
    public string PasswordHash { get; set; } = "";
    public string Role { get; set; } = Roles.Student;
    public bool IsActive { get; set; } = true;
}

/// <summary>
/// Refresh Token دوّار: يُخزن الـ Hash فقط، وكل تجديد يلغي القديم.
/// إعادة استخدام توكن ملغي = سرقة محتملة = إلغاء كل جلسات المستخدم.
/// </summary>
public class RefreshToken : BaseEntity
{
    public int UserId { get; set; }
    public User User { get; set; } = null!;
    public string TokenHash { get; set; } = "";
    public DateTime ExpiresAtUtc { get; set; }
    public DateTime? RevokedAtUtc { get; set; }
    public bool IsActive => RevokedAtUtc is null && ExpiresAtUtc > DateTime.UtcNow;
}

public class UserProgress
{
    public int UserId { get; set; }
    public int LessonId { get; set; }
    public DateTime CompletedAtUtc { get; set; } = DateTime.UtcNow;
}
