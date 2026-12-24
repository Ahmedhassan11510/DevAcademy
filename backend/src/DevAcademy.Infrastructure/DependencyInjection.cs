using DevAcademy.Application.Abstractions;
using DevAcademy.Infrastructure.Caching;
using DevAcademy.Infrastructure.Persistence;
using DevAcademy.Infrastructure.Persistence.Repositories;
using DevAcademy.Infrastructure.Security;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;

namespace DevAcademy.Infrastructure;

public static class DependencyInjection
{
    public static IServiceCollection AddInfrastructure(
        this IServiceCollection services, IConfiguration config)
    {
        // Provider قابل للتبديل من الإعدادات: SqlServer للإنتاج، InMemory للتجربة السريعة بلا SQL Server
        var provider = config["Database:Provider"] ?? "SqlServer";
        services.AddDbContext<AppDbContext>(options =>
        {
            if (provider.Equals("InMemory", StringComparison.OrdinalIgnoreCase))
            {
                options.UseInMemoryDatabase("DevAcademy");
            }
            else
            {
                var connection = config.GetConnectionString("DefaultConnection")
                    ?? throw new InvalidOperationException(
                        "ConnectionStrings:DefaultConnection غير موجودة في الإعدادات");
                options.UseSqlServer(connection, sql =>
                {
                    sql.MigrationsAssembly(typeof(AppDbContext).Assembly.FullName);
                    sql.EnableRetryOnFailure(3);
                });
            }
        });
        services.AddScoped<IUnitOfWork>(sp => sp.GetRequiredService<AppDbContext>());

        // Repositories والخدمات المعتمدة على DbContext = Scoped (نفس عمر الـ Request)
        services.AddScoped<ITrackRepository, TrackRepository>();
        services.AddScoped<ILessonRepository, LessonRepository>();
        services.AddScoped<IInterviewRepository, InterviewRepository>();
        services.AddScoped<IAiToolRepository, AiToolRepository>();
        services.AddScoped<IUserRepository, UserRepository>();
        services.AddScoped<IRefreshTokenRepository, RefreshTokenRepository>();
        services.AddScoped<IProgressRepository, ProgressRepository>();

        // الكاش Singleton Thread-Safe، ومسجل بسقف حجم حتى لا يأكل الذاكرة بلا حد
        services.AddMemoryCache(o => o.SizeLimit = 1024);
        services.AddSingleton<ICacheService, MemoryCacheService>();

        var jwtSection = config.GetSection(JwtOptions.SectionName);
        services.Configure<JwtOptions>(o =>
        {
            o.Issuer = jwtSection["Issuer"] ?? o.Issuer;
            o.Audience = jwtSection["Audience"] ?? o.Audience;
            o.Key = jwtSection["Key"] ?? "";
            if (int.TryParse(jwtSection["AccessTokenMinutes"], out var minutes)) o.AccessTokenMinutes = minutes;
            if (int.TryParse(jwtSection["RefreshTokenDays"], out var days)) o.RefreshTokenDays = days;
        });
        services.AddSingleton<ITokenService, JwtTokenService>();
        services.AddSingleton<IPasswordHasher, BCryptPasswordHasher>();
        return services;
    }
}
