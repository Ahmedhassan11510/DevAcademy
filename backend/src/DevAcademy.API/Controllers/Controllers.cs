using System.Security.Claims;
using DevAcademy.Application.Dtos;
using DevAcademy.Application.Services;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.RateLimiting;

namespace DevAcademy.API.Controllers;

// Controllers رفيعة: تستقبل الطلب، تنادي Service، ترجع الرد. لا منطق شغل هنا.

[ApiController]
[Route("api")]
public class ContentController(IContentService content) : ControllerBase
{
    [HttpGet("tracks")]
    public async Task<IActionResult> Tracks(CancellationToken ct) =>
        Ok(await content.GetTracksAsync(ct));

    [HttpGet("lessons")]
    public async Task<IActionResult> Lessons(
        [FromQuery] string? track, [FromQuery] string? level, CancellationToken ct) =>
        Ok(await content.GetLessonsAsync(track, level, ct));

    [HttpGet("lessons/search")]
    public async Task<IActionResult> Search([FromQuery] string q, CancellationToken ct) =>
        Ok(await content.SearchLessonsAsync(q, ct));

    [HttpGet("lessons/{slug}")]
    public async Task<IActionResult> Lesson(string slug, CancellationToken ct) =>
        Ok(await content.GetLessonAsync(slug, ct));

    [HttpGet("interview")]
    public async Task<IActionResult> Interview(
        [FromQuery] string? topic, [FromQuery] string? level, CancellationToken ct) =>
        Ok(await content.GetQuestionsAsync(topic, level, ct));

    [HttpGet("ai-tools")]
    public async Task<IActionResult> AiTools(CancellationToken ct) =>
        Ok(await content.GetAiToolsAsync(ct));

    [HttpGet("stats")]
    public async Task<IActionResult> Stats(CancellationToken ct) =>
        Ok(await content.GetStatsAsync(ct));
}

[ApiController]
[Route("api/auth")]
[EnableRateLimiting("auth")]
public class AuthController(IAuthService auth) : ControllerBase
{
    private const string RefreshCookie = "refresh_token";

    [HttpPost("register")]
    public async Task<IActionResult> Register(RegisterRequest req, CancellationToken ct)
    {
        var session = await auth.RegisterAsync(req, ct);
        SetRefreshCookie(session);
        return Ok(session.Response);
    }

    [HttpPost("login")]
    public async Task<IActionResult> Login(LoginRequest req, CancellationToken ct)
    {
        var session = await auth.LoginAsync(req, ct);
        SetRefreshCookie(session);
        return Ok(session.Response);
    }

    [HttpPost("refresh")]
    public async Task<IActionResult> Refresh(CancellationToken ct)
    {
        var session = await auth.RefreshAsync(Request.Cookies[RefreshCookie], ct);
        SetRefreshCookie(session);
        return Ok(session.Response);
    }

    [HttpPost("logout")]
    public async Task<IActionResult> Logout(CancellationToken ct)
    {
        await auth.LogoutAsync(Request.Cookies[RefreshCookie], ct);
        Response.Cookies.Delete(RefreshCookie, CookieOptions());
        return NoContent();
    }

    [Authorize]
    [HttpGet("me")]
    public async Task<IActionResult> Me(CancellationToken ct) =>
        Ok(await auth.GetMeAsync(CurrentUserId(), ct));

    private int CurrentUserId() =>
        int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);

    private void SetRefreshCookie(AuthSession session) =>
        Response.Cookies.Append(RefreshCookie, session.RefreshToken, CookieOptions(session.RefreshTokenExpiresAtUtc));

    private CookieOptions CookieOptions(DateTime? expires = null) => new()
    {
        HttpOnly = true,                       // JavaScript لا يراها: حماية من سرقة XSS
        Secure = Request.IsHttps,              // HTTPS في الإنتاج، HTTP محليًا للتطوير فقط
        SameSite = SameSiteMode.Lax,           // حماية CSRF مع عمل الفرونت المحلي
        Path = "/api/auth",                    // تُرسل لمسارات الجلسة فقط
        Expires = expires,
        IsEssential = true,
    };
}

[ApiController]
[Route("api/progress")]
[Authorize]
public class ProgressController(IProgressService progress) : ControllerBase
{
    // UserId من التوكن دائمًا، لا من الطلب: منع الوصول لتقدم مستخدم آخر (IDOR)
    private int CurrentUserId() =>
        int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);

    [HttpGet]
    public async Task<IActionResult> Get(CancellationToken ct) =>
        Ok(await progress.GetCompletedAsync(CurrentUserId(), ct));

    [HttpPost("{lessonId:int}")]
    public async Task<IActionResult> Complete(int lessonId, CancellationToken ct)
    {
        await progress.CompleteAsync(CurrentUserId(), lessonId, ct);
        return NoContent();
    }

    [HttpDelete("{lessonId:int}")]
    public async Task<IActionResult> Uncomplete(int lessonId, CancellationToken ct)
    {
        await progress.UncompleteAsync(CurrentUserId(), lessonId, ct);
        return NoContent();
    }
}

[ApiController]
[Route("api/admin/lessons")]
[Authorize(Policy = "AdminOnly")]   // الحماية الحقيقية هنا في الباك، لا في إخفاء زرار بالفرونت
public class AdminLessonsController(IContentService content) : ControllerBase
{
    [HttpPost]
    public async Task<IActionResult> Create(LessonUpsertRequest req, CancellationToken ct)
    {
        var lesson = await content.CreateLessonAsync(req, ct);
        return CreatedAtAction(nameof(ContentController.Lesson), "Content",
            new { slug = lesson.Slug }, lesson);
    }

    [HttpPut("{id:int}")]
    public async Task<IActionResult> Update(int id, LessonUpsertRequest req, CancellationToken ct) =>
        Ok(await content.UpdateLessonAsync(id, req, ct));

    [HttpDelete("{id:int}")]
    public async Task<IActionResult> Delete(int id, CancellationToken ct)
    {
        await content.DeleteLessonAsync(id, ct);
        return NoContent();
    }
}
