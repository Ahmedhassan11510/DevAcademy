using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Design;

namespace DevAcademy.Infrastructure.Persistence;

/// <summary>
/// مصنع وقت التصميم لأدوات EF Core (dotnet ef migrations) حتى تعمل من غير تشغيل الـ API.
/// سلسلة الاتصال هنا شكلية لتوليد الـ Migration فقط، لا اتصال فعلي يحدث.
/// </summary>
public class DesignTimeDbContextFactory : IDesignTimeDbContextFactory<AppDbContext>
{
    public AppDbContext CreateDbContext(string[] args)
    {
        var options = new DbContextOptionsBuilder<AppDbContext>()
            .UseSqlServer(
                "Server=localhost;Database=DevAcademyDb;Trusted_Connection=True;TrustServerCertificate=True",
                sql => sql.MigrationsAssembly(typeof(AppDbContext).Assembly.FullName))
            .Options;
        return new AppDbContext(options);
    }
}
