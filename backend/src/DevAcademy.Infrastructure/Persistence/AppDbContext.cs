using DevAcademy.Application.Abstractions;
using DevAcademy.Domain.Entities;
using Microsoft.EntityFrameworkCore;

namespace DevAcademy.Infrastructure.Persistence;

public class AppDbContext(DbContextOptions<AppDbContext> options)
    : DbContext(options), IUnitOfWork
{
    public DbSet<Track> Tracks => Set<Track>();
    public DbSet<Lesson> Lessons => Set<Lesson>();
    public DbSet<InterviewQuestion> InterviewQuestions => Set<InterviewQuestion>();
    public DbSet<AiTool> AiTools => Set<AiTool>();
    public DbSet<User> Users => Set<User>();
    public DbSet<RefreshToken> RefreshTokens => Set<RefreshToken>();
    public DbSet<UserProgress> UserProgress => Set<UserProgress>();

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        // كل Entity ليها Configuration منفصلة بـ Fluent API في مجلد Configurations
        modelBuilder.ApplyConfigurationsFromAssembly(typeof(AppDbContext).Assembly);
        base.OnModelCreating(modelBuilder);
    }
}
