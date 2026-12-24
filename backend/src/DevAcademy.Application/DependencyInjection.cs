using DevAcademy.Application.Services;
using Microsoft.Extensions.DependencyInjection;

namespace DevAcademy.Application;

public static class DependencyInjection
{
    public static IServiceCollection AddApplication(this IServiceCollection services)
    {
        services.AddScoped<IContentService, ContentService>();
        services.AddScoped<IAuthService, AuthService>();
        services.AddScoped<IProgressService, ProgressService>();
        return services;
    }
}
