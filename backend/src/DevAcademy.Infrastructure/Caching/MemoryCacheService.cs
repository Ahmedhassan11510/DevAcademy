using DevAcademy.Application.Abstractions;
using Microsoft.Extensions.Caching.Memory;

namespace DevAcademy.Infrastructure.Caching;

/// <summary>
/// MemoryCache داخل عملية السيرفر: سريع وبسيط لسيرفر واحد.
/// لو المشروع كبر لأكتر من سيرفر، استبدل التنفيذ ده بـ Redis من غير لمس الخدمات.
/// لا تخزن بيانات شخصية بمفتاح عام أبدًا (تسريب بين المستخدمين).
/// </summary>
public class MemoryCacheService(IMemoryCache cache) : ICacheService
{
    public bool TryGet<T>(string key, out T? value) => cache.TryGetValue(key, out value);

    public void Set<T>(string key, T value, TimeSpan ttl) =>
        cache.Set(key, value, new MemoryCacheEntryOptions
        {
            AbsoluteExpirationRelativeToNow = ttl,
            Size = 1,
        });

    public void Remove(string key) => cache.Remove(key);
}
