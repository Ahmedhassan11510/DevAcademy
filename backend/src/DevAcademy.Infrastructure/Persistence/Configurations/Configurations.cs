using DevAcademy.Domain.Entities;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace DevAcademy.Infrastructure.Persistence.Configurations;

// قيود وفهارس في الداتابيز نفسها: خط الدفاع الأخير عن سلامة البيانات.

public class TrackConfiguration : IEntityTypeConfiguration<Track>
{
    public void Configure(EntityTypeBuilder<Track> b)
    {
        b.HasKey(t => t.Id);
        b.Property(t => t.Slug).HasMaxLength(50).IsRequired();
        b.HasAlternateKey(t => t.Slug);                 // الدرس يرتبط بالـ Slug
        b.Property(t => t.Name).HasMaxLength(100).IsRequired();
        b.Property(t => t.Color).HasMaxLength(20);
        b.HasIndex(t => t.SortOrder);
    }
}

public class LessonConfiguration : IEntityTypeConfiguration<Lesson>
{
    public void Configure(EntityTypeBuilder<Lesson> b)
    {
        b.HasKey(l => l.Id);
        b.Property(l => l.Slug).HasMaxLength(100).IsRequired();
        b.HasIndex(l => l.Slug).IsUnique();
        b.Property(l => l.Title).HasMaxLength(200).IsRequired();
        b.Property(l => l.Level).HasMaxLength(20).IsRequired();
        b.Property(l => l.Summary).HasMaxLength(1000);
        b.HasIndex(l => new { l.TrackSlug, l.SortOrder });   // يخدم قائمة المسار مرتبة
        b.HasIndex(l => new { l.IsPublished, l.TrackSlug });
        b.Property(l => l.RowVersion).IsRowVersion();          // Optimistic Concurrency
        b.HasOne<Track>().WithMany()
            .HasForeignKey(l => l.TrackSlug)
            .HasPrincipalKey(t => t.Slug)
            .OnDelete(DeleteBehavior.Restrict);
    }
}

public class InterviewQuestionConfiguration : IEntityTypeConfiguration<InterviewQuestion>
{
    public void Configure(EntityTypeBuilder<InterviewQuestion> b)
    {
        b.HasKey(q => q.Id);
        b.Property(q => q.Topic).HasMaxLength(50).IsRequired();
        b.Property(q => q.Level).HasMaxLength(20).IsRequired();
        b.HasIndex(q => new { q.Topic, q.Level, q.SortOrder });
    }
}

public class AiToolConfiguration : IEntityTypeConfiguration<AiTool>
{
    public void Configure(EntityTypeBuilder<AiTool> b)
    {
        b.HasKey(t => t.Id);
        b.Property(t => t.Name).HasMaxLength(100).IsRequired();
        b.HasIndex(t => t.SortOrder);
    }
}

public class UserConfiguration : IEntityTypeConfiguration<User>
{
    public void Configure(EntityTypeBuilder<User> b)
    {
        b.HasKey(u => u.Id);
        b.Property(u => u.Name).HasMaxLength(100).IsRequired();
        b.Property(u => u.Email).HasMaxLength(256).IsRequired();
        b.HasIndex(u => u.Email).IsUnique();            // بريد واحد = حساب واحد
        b.Property(u => u.PasswordHash).HasMaxLength(200).IsRequired();
        b.Property(u => u.Role).HasMaxLength(20).IsRequired();
    }
}

public class RefreshTokenConfiguration : IEntityTypeConfiguration<RefreshToken>
{
    public void Configure(EntityTypeBuilder<RefreshToken> b)
    {
        b.HasKey(t => t.Id);
        b.Property(t => t.TokenHash).HasMaxLength(128).IsRequired();
        b.HasIndex(t => t.TokenHash).IsUnique();
        b.HasIndex(t => new { t.UserId, t.RevokedAtUtc });
        b.HasOne(t => t.User).WithMany()
            .HasForeignKey(t => t.UserId)
            .OnDelete(DeleteBehavior.Cascade);
    }
}

public class UserProgressConfiguration : IEntityTypeConfiguration<UserProgress>
{
    public void Configure(EntityTypeBuilder<UserProgress> b)
    {
        b.HasKey(p => new { p.UserId, p.LessonId });    // إكمال واحد لكل درس لكل مستخدم
        b.HasOne<User>().WithMany().HasForeignKey(p => p.UserId)
            .OnDelete(DeleteBehavior.Cascade);
        b.HasOne<Lesson>().WithMany().HasForeignKey(p => p.LessonId)
            .OnDelete(DeleteBehavior.Cascade);
    }
}
