using DevAcademy.Application.Common;
using Microsoft.AspNetCore.Diagnostics;
using Microsoft.EntityFrameworkCore;

namespace DevAcademy.API.Middleware;

/// <summary>هيدرز أمان على كل رد: تقليل أثر XSS والتضمين الخادع وتسريب الـ Referrer.</summary>
public class SecurityHeadersMiddleware(RequestDelegate next)
{
    public async Task InvokeAsync(HttpContext context)
    {
        var headers = context.Response.Headers;
        headers["X-Content-Type-Options"] = "nosniff";
        headers["X-Frame-Options"] = "DENY";
        headers["Referrer-Policy"] = "strict-origin-when-cross-origin";
        // الـ API ردوده JSON فأقوى CSP ممكنة هي منع كل شيء، لكن صفحة Swagger UI
        // (Development فقط) تحتاج سكربتات وستايلات inline وإلا تظهر بيضاء
        headers["Content-Security-Policy"] = context.Request.Path.StartsWithSegments("/swagger")
            ? "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'"
            : "default-src 'none'; frame-ancestors 'none'";
        headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()";
        await next(context);
    }
}

/// <summary>
/// معالج أخطاء عام: ردود ProblemDetails موحدة بلا Stack Trace أو تفاصيل داتابيز للعميل،
/// والتفاصيل الكاملة في اللوج فقط مع TraceId للربط بين شكوى المستخدم واللوج.
/// </summary>
public class GlobalExceptionHandler(ILogger<GlobalExceptionHandler> logger) : IExceptionHandler
{
    public async ValueTask<bool> TryHandleAsync(
        HttpContext http, Exception exception, CancellationToken ct)
    {
        var (status, title) = exception switch
        {
            NotFoundException => (StatusCodes.Status404NotFound, exception.Message),
            ValidationException => (StatusCodes.Status400BadRequest, exception.Message),
            UnauthorizedException => (StatusCodes.Status401Unauthorized, exception.Message),
            ForbiddenException => (StatusCodes.Status403Forbidden, exception.Message),
            ConflictException => (StatusCodes.Status409Conflict, exception.Message),
            DbUpdateConcurrencyException => (StatusCodes.Status409Conflict,
                "تم تعديل البيانات من مستخدم آخر، حدّث الصفحة وحاول مرة أخرى"),
            _ => (StatusCodes.Status500InternalServerError, "حدث خطأ غير متوقع، حاول مرة أخرى"),
        };

        if (status >= 500)
            logger.LogError(exception, "Unhandled error {TraceId}", http.TraceIdentifier);
        else
            logger.LogWarning("Request failed {Status} {TraceId}: {Message}",
                status, http.TraceIdentifier, exception.Message);

        http.Response.StatusCode = status;
        await http.Response.WriteAsJsonAsync(new
        {
            type = $"https://httpstatuses.io/{status}",
            title,
            status,
            traceId = http.TraceIdentifier,
        }, ct);
        return true;
    }
}
