# -*- coding: utf-8 -*-
"""Single source of truth for DevAcademy content.
tools/generate_content.py turns this into:
  - content/content.json
  - backend seed (C#)  -> DevAcademy.Infrastructure/Persistence/Seed/ContentSeed.cs
  - frontend fallback  -> frontend/src/app/core/content-fallback.ts
Edit content here, then re-run the generator. Never edit generated files by hand.
"""

TRACKS = [
    dict(slug="foundations", name="الأساسيات من الصفر", icon="🌱", color="#16a34a",
         tagline="ابدأ من هنا لو عمرك ما كتبت كود: برمجة وويب وGit خطوة خطوة",
         description="مسار البداية الكاملة: يعني إيه برمجة، المتغيرات والشروط والحلقات والدوال والقوائم، التفكير في حل المشاكل، إزاي الويب بيشتغل، وGit وGitHub — بتشبيهات بسيطة ومن غير افتراض أي معرفة سابقة."),
    dict(slug="dotnet", name=".NET و C#", icon="◆", color="#512bd4",
         tagline="من أساسيات C# لحد Clean Architecture والـ Performance",
         description="مسار كامل: C# وOOP وLINQ وAsync، ASP.NET Core Web API، EF Core، Dependency Injection، Caching، وتصميم معماري نظيف قابل للاختبار والتوسع."),
    dict(slug="angular", name="Angular", icon="▲", color="#dd0031",
         tagline="Components وSignals وRxJS وForms وRouting باحتراف",
         description="إزاي تبني فرونت إند سريع ومنظم: Standalone Components، Signals، RxJS، Reactive Forms، HTTP Interceptors، Guards، وLazy Loading."),
    dict(slug="ionic", name="Ionic + Capacitor", icon="⬢", color="#3880ff",
         tagline="تطبيق موبايل واحد يشتغل Android وiOS من كود Angular",
         description="بناء تطبيقات موبايل بـ Ionic وCapacitor: Navigation، Native Plugins، Secure Storage، Push Notifications، وبناء APK/AAB للنشر."),
    dict(slug="sql", name="SQL Server", icon="▦", color="#cc2927",
         tagline="Queries سريعة، Indexes صح، وتصميم داتابيز ما يقعش تحت الضغط",
         description="من SELECT وJOIN لحد Execution Plans وIndex Tuning وTransactions وStored Procedures وتصميم Schema سليم من أول مرة."),
    dict(slug="ai", name="الذكاء الاصطناعي للمطور", icon="✦", color="#0ea5a4",
         tagline="أهم أدوات AI وإزاي تستخدمها في شغلك اليومي بذكاء",
         description="ChatGPT وClaude وCopilot وCursor وغيرهم: إمتى تستخدم كل أداة، إزاي تكتب Prompt قوي، وإزاي تدمج AI API جوه تطبيقك بأمان."),
    dict(slug="architecture", name="المعمارية والاختبارات", icon="⬡", color="#7c3aed",
         tagline="Design Patterns وDDD وأنواع المعمارية والاختبارات وإزاي الكود بيشتغل",
         description="من أنماط التصميم وDomain-Driven Design لأنواع المعمارية وهيكلة الكود، وأنواع الاختبارات والـ Mock، ورحلة الكود من الكتابة للتشغيل وأنواع الـ Runtime."),
    dict(slug="security", name="السيكيورتي", icon="⬣", color="#f59e0b",
         tagline="JWT وRoles وحماية الباك والفرونت من أشهر الثغرات",
         description="Authentication وAuthorization صح، Refresh Token Rotation، حماية من SQL Injection وXSS وCSRF وIDOR، وChecklist عملية قبل أي Deploy."),
    dict(slug="algorithms", name="الخوارزميات وتصميم الأنظمة", icon="∑", color="#0891b2",
         tagline="هياكل بيانات وBig O وحل مشاكل وSystem Design للانترفيو والشغل",
         description="من هياكل البيانات والتعقيد وأنماط حل المشاكل في الانترفيو، لحد تصميم أنظمة كبيرة: Load Balancer وCaching وتوسيع الداتابيز وأمثلة كاملة بمفاضلاتها."),
    dict(slug="devops", name="النشر والـ DevOps", icon="🚀", color="#ea580c",
         tagline="Docker وCI/CD ونشر حقيقي على سيرفر بـ Domain وSSL ومراقبة",
         description="رحلة المشروع من جهازك للإنترنت: حاويات Docker، أتمتة البناء والاختبار والنشر بـ GitHub Actions، اختيار الاستضافة وHTTPS، والمراقبة والنسخ الاحتياطي بعد الإطلاق."),
    dict(slug="projects", name="مشاريع تطبيقية كاملة", icon="🏗", color="#65a30d",
         tagline="ابنِ مشاريع حقيقية خطوة بخطوة من الصفر للنهاية",
         description="مشاريع متدرجة تبنيها بنفسك: To-Do API للمبتدئ، متجر Full-Stack بـ Angular و.NET للمتوسط، وتطبيق شات Real-time بـ SignalR للمتقدم، بخطوات وكود وأخطاء شائعة."),
]

LESSONS = []

# ---------------------------------------------------------------- .NET
LESSONS += [
dict(track="dotnet", slug="dotnet-roadmap", title="خريطة .NET كاملة: هتتعلم إيه وبأي ترتيب؟", level="مبتدئ", minutes=12,
 summary="الصورة الكبيرة قبل التفاصيل: C# ثم OOP ثم ASP.NET Core ثم EF Core ثم المعمارية والسيكيورتي.",
 body=[
  "أكبر غلطة للمبتدئ إنه يقفز على ASP.NET Core قبل ما يفهم C# نفسها. الترتيب الصح: أساسيات C# (Variables, Conditions, Loops, Methods) ← OOP (Class, Interface, Inheritance, Polymorphism) ← Collections وLINQ وGenerics ← Async/Await وException Handling ← ASP.NET Core (Controllers, Middleware, DI) ← EF Core وSQL ← JWT والسيكيورتي ← Clean Architecture والـ Testing والـ Caching.",
  "كل مرحلة ليها مشروع صغير يثبتها: Console App لحساب مصروفات، ثم API بسيطة بـ In-Memory List، ثم نفس الـ API بـ EF Core وSQL Server، ثم تضيف Login وRoles، وفي الآخر تعيد هيكلته Clean Architecture. كده كل مفهوم جديد بيتبني على كود انت كاتبه وفاهمه، مش أمثلة منفصلة بتتنسي. المنصة دي نفسها مبنية بنفس الترتيب ده، وكل درس فيها مربوط بجزء حقيقي من كودها."],
 points=["ابدأ بـ C# وOOP قبل أي Framework", "مشروع صغير بعد كل مرحلة أهم من 10 فيديوهات", "افهم HTTP وJSON وREST قبل ما تكتب أول Controller", "المعمارية النظيفة مرحلة أخيرة مش أول خطوة"],
 code_title="أول API بأقل كود ممكن (Minimal API)",
 code=r'''var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/api/hello/{name}", (string name) =>
    Results.Ok(new { message = $"أهلاً {name}" }));

app.Run();''',
 exercise="اعمل Console App بيحسب مجموع مصروفات شهرية من List، واطبع أكبر مصروف ومتوسط المصروفات باستخدام LINQ.",
 tags=["roadmap", "csharp", "aspnet-core"]),

dict(track="dotnet", slug="oop-solid", title="OOP وSOLID عمليًا: كود يتعدل من غير ما ينهار", level="متوسط", minutes=20,
 summary="الفرق بين كود شغال وكود يعيش: Encapsulation وInterfaces ومبادئ SOLID الخمسة بأمثلة حقيقية.",
 body=[
  "الـ OOP مش إنك تعمل Class لكل حاجة، الـ OOP إن كل Class يكون مسؤول عن حاجة واحدة ويخفي تفاصيله الداخلية (Encapsulation). لما الـ Order يحسب مجموعه بنفسه بدل ما كل مكان في الكود يحسبه بطريقته، أي تعديل في قاعدة الحساب بيتم في مكان واحد. والـ Interface هو العقد: الكود بيعتمد على العقد مش على التنفيذ، فتقدر تبدل التنفيذ (SQL Server بدل In-Memory، أو Mock في التيست) من غير ما تلمس اللي بيستخدمه.",
  "مبادئ SOLID ترجمتها العملية: SRP كل كلاس سبب واحد للتغيير، OCP تضيف Feature جديدة بكلاس جديد مش بتعديل كود شغال، LSP أي تنفيذ بديل يشتغل مكان الأصلي من غير مفاجآت، ISP Interfaces صغيرة مركزة بدل Interface ضخم، DIP اعتمد على Abstraction مش على Concrete Class. في المنصة دي: الـ LessonService بيعتمد على ILessonRepository وICacheService، فتقدر تختبره بـ Fake Repository من غير داتابيز خالص."],
 points=["Interface = عقد، التنفيذ قابل للتبديل والتيست", "كلاس واحد = مسؤولية واحدة وسبب واحد للتغيير", "ضيف Feature بكلاس جديد بدل تعديل كود مستقر (OCP)", "لو الـ Constructor بقى فيه 8 Dependencies، الكلاس غالبًا بيعمل أكتر من حاجة"],
 code_title="DIP + OCP: إضافة طريقة دفع جديدة من غير تعديل الكود القديم",
 code=r'''public interface IPaymentMethod
{
    Task<PaymentResult> PayAsync(decimal amount, CancellationToken ct);
}

public class CardPayment : IPaymentMethod { /* ... */ }
public class WalletPayment : IPaymentMethod { /* ... */ }

// إضافة FawryPayment بكرة = كلاس جديد فقط، صفر تعديل هنا
public class CheckoutService(IEnumerable<IPaymentMethod> methods)
{
    public Task<PaymentResult> CheckoutAsync(string method, decimal amount, CancellationToken ct)
        => methods.First(m => m.GetType().Name.StartsWith(method)).PayAsync(amount, ct);
}''',
 exercise="خد كلاس عندك بيبعت Email وبيحفظ في الداتابيز وبيحسب خصم، وقسمه لثلاثة كلاسات كل واحد مسؤولية واحدة، واربطهم بـ Interfaces.",
 tags=["oop", "solid", "clean-code"]),

dict(track="dotnet", slug="clean-architecture", title="Clean Architecture: طبقات تحمي مشروعك من الفوضى", level="متوسط", minutes=22,
 summary="Domain وApplication وInfrastructure وAPI: مين يعتمد على مين وليه، بمثال المنصة دي نفسها.",
 body=[
  "الفكرة الأساسية: قواعد البيزنس في القلب (Domain) ومبتعرفش حاجة عن الداتابيز ولا الـ HTTP. حوالينها Application فيها Use Cases والـ Interfaces اللي محتاجاها، وبره خالص Infrastructure بتنفذ الـ Interfaces دي بـ EF Core وJWT وMemoryCache، والـ API هي نقطة الدخول بس: تستقبل Request وتنادي Service وترجع Response. الاعتماد دايمًا لجوه: Infrastructure تعتمد على Application، والعكس ممنوع.",
  "النتيجة العملية: لو قررت تغير SQL Server لـ PostgreSQL، أو MemoryCache لـ Redis، التغيير محصور في Infrastructure. ولو عايز تختبر منطق البيزنس، بتختبر Application بـ Fakes من غير ما تشغل داتابيز. الثمن هو ملفات أكتر في البداية، فمتطبقهاش على مشروع تجريبي صغير؛ طبّقها لما المشروع هيعيش ويكبر ويشتغل عليه أكتر من شخص."],
 points=["Domain: Entities وقواعد بيزنس، صفر Packages خارجية", "Application: Services + Interfaces + DTOs", "Infrastructure: EF Core + JWT + Cache + أي خدمة خارجية", "API: Controllers رفيعة، مفيهاش منطق بيزنس"],
 code_title="اتجاه الاعتماد: Application تعرّف العقد، Infrastructure تنفذه",
 code=r'''// Application/Abstractions/ILessonRepository.cs
public interface ILessonRepository
{
    Task<IReadOnlyList<Lesson>> GetByTrackAsync(string track, CancellationToken ct);
}

// Infrastructure/Persistence/Repositories/LessonRepository.cs
public class LessonRepository(AppDbContext db) : ILessonRepository
{
    public async Task<IReadOnlyList<Lesson>> GetByTrackAsync(string track, CancellationToken ct)
        => await db.Lessons.AsNoTracking()
                   .Where(l => l.TrackSlug == track)
                   .OrderBy(l => l.SortOrder)
                   .ToListAsync(ct);
}''',
 exercise="ارسم طبقات مشروعك الحالي على ورقة وحدد أي اعتماد ماشي في الاتجاه الغلط (مثلًا Controller بينادي DbContext مباشرة) واكتب خطة نقله.",
 tags=["clean-architecture", "ddd", "design"]),

dict(track="dotnet", slug="di-lifetimes", title="Dependency Injection وLifetimes: Singleton ولا Scoped ولا Transient؟", level="متوسط", minutes=16,
 summary="أشهر مصدر Bugs صامتة في .NET: اختيار Lifetime غلط، وإزاي تتجنب Captive Dependency.",
 body=[
  "الـ DI Container بيبني الـ Objects ويديها للي محتاجها بدل ما كل كلاس يبني احتياجاته بنفسه. الـ Lifetime بيحدد عمر الـ Instance: Singleton واحد طول عمر التطبيق (مناسب للـ Cache والإعدادات)، Scoped واحد لكل HTTP Request (مناسب للـ DbContext والـ Repositories)، Transient جديد كل مرة يتطلب (مناسب للخدمات الخفيفة عديمة الحالة).",
  "الغلطة القاتلة اسمها Captive Dependency: Singleton يمسك Scoped Service جواه، فيفضل عايش بعد ما الـ Request يخلص، وتلاقي DbContext قديم بيشارك بيانات بين مستخدمين أو بيضرب ObjectDisposedException. القاعدة: الخدمة تعيش قد أقصر عمر في اللي بتعتمد عليهم. الـ DbContext دايمًا Scoped، وأي حاجة بتعتمد عليه تبقى Scoped زيها."],
 points=["Singleton: حالة مشتركة آمنة للقراءة أو Thread-Safe", "Scoped: DbContext وRepositories وServices الشغل", "Transient: خفيف وعديم حالة", "ممنوع Singleton يعتمد على Scoped (Captive Dependency)"],
 code_title="تسجيل الخدمات في Program.cs / DependencyInjection.cs",
 code=r'''services.AddMemoryCache();                                  // Singleton داخليًا
services.AddScoped<ILessonRepository, LessonRepository>();  // مع الـ DbContext
services.AddScoped<ILessonService, LessonService>();
services.AddSingleton<ICacheService, MemoryCacheService>(); // Thread-Safe
services.AddTransient<IEmailSender, SmtpEmailSender>();     // خفيف، بلا حالة''',
 exercise="راجع تسجيلات مشروعك: أي Singleton بيعتمد على DbContext أو Repository؟ صلح الـ Lifetime واكتب سبب كل اختيار في تعليق.",
 tags=["di", "aspnet-core", "lifetime"]),

dict(track="dotnet", slug="async-linq", title="Async/Await وLINQ: أداء صح من غير تعقيد", level="متوسط", minutes=18,
 summary="ليه async بيفرق في السيرفر، وأخطاء .Result وasync void، وLINQ اللي بيتحول لـ SQL نضيف.",
 body=[
  "الـ async مش بيخلي الكود أسرع، هو بيحرر الـ Thread أثناء انتظار الداتابيز أو الشبكة، فالسيرفر يقدر يخدم Requests أكتر بنفس الموارد. القاعدة: أي عملية I/O (داتابيز، HTTP، ملفات) تبقى async من أولها لآخرها، وتمرر CancellationToken عشان لو العميل قفل الاتصال الشغل يقف بدل ما يكمل على الفاضي. تجنب .Result و.Wait() لأنهم ممكن يعملوا Deadlock ويجمدوا الـ Thread اللي انت بتحاول تحرره أصلًا.",
  "مع EF Core، الـ LINQ بيترجم لـ SQL، فالمهم تكتب Query قابلة للترجمة: فلتر واعمل Projection بـ Select قبل ما تجيب البيانات، واستخدم AsNoTracking للقراءة فقط، ومتعملش ToList بدري وبعدين تفلتر في الذاكرة. الفرق بين Query بتجيب 10 صفوف وQuery بتجيب 100 ألف صف وتفلترهم في الكود هو الفرق بين API سريعة وAPI بتقع تحت الضغط."],
 points=["I/O دايمًا async + CancellationToken", "ممنوع .Result و .Wait() و async void (إلا Event Handlers)", "Select للـ Projection قبل ToListAsync", "AsNoTracking لأي قراءة مش هتعدل عليها"],
 code_title="Query نضيفة: فلترة وProjection وPagination في الداتابيز نفسها",
 code=r'''public async Task<PagedResult<LessonDto>> SearchAsync(
    string? term, int page, int size, CancellationToken ct)
{
    var query = db.Lessons.AsNoTracking()
        .Where(l => term == null || l.Title.Contains(term));

    var total = await query.CountAsync(ct);
    var items = await query
        .OrderBy(l => l.SortOrder)
        .Skip((page - 1) * size).Take(size)
        .Select(l => new LessonDto(l.Id, l.Title, l.Level, l.Minutes))
        .ToListAsync(ct);

    return new PagedResult<LessonDto>(items, total, page, size);
}''',
 exercise="ابحث في مشروعك عن .Result أو ToList() قبل Where، وحوّلهم لـ async وQuery مفلترة في الداتابيز، وقارن الـ SQL المتولد من الـ Logs.",
 tags=["async", "linq", "performance"]),

dict(track="dotnet", slug="ef-core", title="EF Core بعمق: DbContext وMigrations وعلاقات من غير مفاجآت", level="متوسط", minutes=24,
 summary="إزاي EF بيترجم الكود لـ SQL، N+1 Problem، والفرق بين Include وSelect، وMigrations آمنة.",
 body=[
  "الـ DbContext هو وحدة شغل (Unit of Work) ومتتبع تغييرات (Change Tracker) في نفس الوقت: أي Entity جبتها من غير AsNoTracking، EF بيراقب تعديلاتها وSaveChanges بيولد UPDATE تلقائيًا. ده مريح لكنه مكلف لو جبت آلاف الصفوف للقراءة فقط. وأشهر فخ هو N+1: تجيب قائمة دروس وبعدين لكل درس Query لوحده عشان تجيب مساره، فبدل Query واحدة تعمل 101 Query. الحل Include للعلاقات اللي هتستخدمها فعلًا، أو الأفضل Select Projection بيجيب الأعمدة المطلوبة بس.",
  "الـ Migrations هي تاريخ تطور الـ Schema في الكود: كل تعديل في الـ Model يعمل Migration جديدة، وتتراجع قبل ما تتنفذ على Production، ومتتعدلش بعد ما اتنفذت على بيئة حقيقية. استخدم Fluent API في Configurations منفصلة بدل Data Annotations متناثرة، وحط Indexes على الأعمدة اللي بتفلتر وترتب بيها كتير، وUnique Constraints على الحقول اللي مينفعش تتكرر زي Email وSlug، لأن الداتابيز هي خط الدفاع الأخير."],
 points=["AsNoTracking للقراءة، Tracking للتعديل بس", "احذر N+1: Include أو Select Projection", "Fluent API Configurations منفصلة لكل Entity", "Unique Index على Email/Slug في الداتابيز مش في الكود بس"],
 code_title="Configuration بـ Fluent API + Index + Unique Constraint",
 code=r'''public class LessonConfiguration : IEntityTypeConfiguration<Lesson>
{
    public void Configure(EntityTypeBuilder<Lesson> b)
    {
        b.HasKey(l => l.Id);
        b.Property(l => l.Title).HasMaxLength(200).IsRequired();
        b.HasIndex(l => l.Slug).IsUnique();
        b.HasIndex(l => new { l.TrackSlug, l.SortOrder });
        b.HasOne<Track>().WithMany().HasForeignKey(l => l.TrackSlug)
         .HasPrincipalKey(t => t.Slug).OnDelete(DeleteBehavior.Restrict);
    }
}''',
 exercise="فعّل EF Logging في مشروعك، افتح صفحة قائمة، وعد الـ Queries اللي اتنفذت. لو أكتر من 3، دور على N+1 وصلحه بـ Include أو Projection.",
 tags=["ef-core", "migrations", "sql"]),

dict(track="dotnet", slug="memory-cache", title="MemoryCache: أسرع API بأقل تكلفة، ومتى يبقى خطر", level="متقدم", minutes=18,
 summary="Cache-Aside Pattern، انتهاء الصلاحية، إبطال الكاش عند التعديل، والفرق عن Redis.",
 body=[
  "المحتوى التعليمي بيتقرأ آلاف المرات وبيتعدل نادرًا، فهو المرشح المثالي للكاش. نمط Cache-Aside ببساطة: دور في الكاش الأول، لو مش موجود هاته من الداتابيز وخزنه بمدة انتهاء، وارجع بيه. في المنصة دي قائمة الدروس وأسئلة الانترفيو بتتخزن 10 دقايق، وأي تعديل من الأدمن بيبطل الكاش فورًا عشان المحتوى الجديد يظهر من غير انتظار.",
  "حدود MemoryCache إنه جوه عملية السيرفر الواحد: لو عندك أكتر من Instance ورا Load Balancer، كل واحد ليه كاشه، والإبطال في واحد مش هيوصل للباقي، وساعتها Redis هو الحل. ومتخزنش بيانات خاصة بمستخدم في كاش مشترك بمفتاح عام، دي ثغرة تسريب بيانات كلاسيكية: المفتاح لازم يشمل UserId لو البيانات شخصية، أو متتخزنش أصلًا."],
 points=["Cache-Aside: اقرأ من الكاش، عند الغياب املأه من الداتابيز", "مدة انتهاء قصيرة + إبطال فوري عند التعديل", "بيانات شخصية = مفتاح فيه UserId أو بلا كاش", "أكتر من سيرفر؟ Redis بدل MemoryCache"],
 code_title="Cache-Aside مع إبطال عند التعديل (من كود المنصة)",
 code=r'''public async Task<IReadOnlyList<LessonDto>> GetByTrackAsync(string track, CancellationToken ct)
{
    var key = $"lessons:{track}";
    if (cache.TryGet<IReadOnlyList<LessonDto>>(key, out var cached))
        return cached!;

    var lessons = await repo.GetByTrackAsync(track, ct);
    var dto = lessons.Select(LessonDto.From).ToList();
    cache.Set(key, dto, TimeSpan.FromMinutes(10));
    return dto;
}

// عند إنشاء/تعديل/حذف درس من الأدمن:
cache.Remove($"lessons:{track}");''',
 exercise="ضيف كاش لقائمة بتتقرأ كتير في مشروعك، وقيس زمن الاستجابة قبل وبعد بـ Stopwatch أو من تبويب Network، واتأكد إن التعديل بيبطل الكاش.",
 tags=["caching", "memorycache", "performance"]),

dict(track="dotnet", slug="middleware-errors", title="Middleware وGlobal Error Handling وLogging احترافي", level="متقدم", minutes=18,
 summary="ترتيب الـ Pipeline بيفرق، ProblemDetails للأخطاء، وLogging يفيدك وقت المشكلة فعلًا.",
 body=[
  "كل Request بيعدي على سلسلة Middleware بالترتيب اللي كتبته: Exception Handler الأول عشان يمسك أي خطأ بعده، ثم Security Headers، ثم CORS، ثم Authentication (مين انت؟)، ثم Authorization (مسموح لك بإيه؟)، ثم Rate Limiting، وفي الآخر الـ Controllers. تبديل ترتيب Authentication وAuthorization مثلًا يخلي كل حاجة ترجع 401 وانت مش فاهم ليه.",
  "الأخطاء لازم ترجع بشكل موحد ProblemDetails فيه Status وTitle وTraceId، من غير ما تسرب Stack Trace أو رسائل داتابيز للعميل، لأن دي معلومات بتساعد المهاجم. والـ Logging المفيد هو Structured Logging بخصائص قابلة للبحث (UserId, LessonId, Duration) مش رسائل نصية، ومتسجلش أبدًا Passwords أو Tokens في اللوج."],
 points=["الترتيب: Exceptions ← Headers ← CORS ← AuthN ← AuthZ ← RateLimit", "ProblemDetails موحد + TraceId، بلا Stack Trace للعميل", "Structured Logging بخصائص، مش نصوص حرة", "ممنوع تسجيل Password أو Token في أي لوج"],
 code_title="Global Exception Handler بيرجع ProblemDetails نظيف",
 code=r'''public class GlobalExceptionHandler(ILogger<GlobalExceptionHandler> logger)
    : IExceptionHandler
{
    public async ValueTask<bool> TryHandleAsync(
        HttpContext http, Exception ex, CancellationToken ct)
    {
        logger.LogError(ex, "Unhandled error {TraceId}", http.TraceIdentifier);
        var (status, title) = ex switch
        {
            NotFoundException => (404, ex.Message),
            ValidationException => (400, ex.Message),
            _ => (500, "حدث خطأ غير متوقع، حاول مرة أخرى")
        };
        http.Response.StatusCode = status;
        await http.Response.WriteAsJsonAsync(new
        {
            status, title, traceId = http.TraceIdentifier
        }, ct);
        return true;
    }
}''',
 exercise="شيل كل try/catch المكررة من الـ Controllers وحط Global Handler واحد، واتأكد إن خطأ مقصود بيرجع ProblemDetails من غير تفاصيل داخلية.",
 tags=["middleware", "logging", "aspnet-core"]),
]

# ---------------------------------------------------------------- Angular
LESSONS += [
dict(track="angular", slug="angular-roadmap", title="خريطة Angular: من Component لحد تطبيق Production", level="مبتدئ", minutes=12,
 summary="الترتيب الصح لتعلم Angular الحديث: Standalone وSignals وRouting وForms وHTTP.",
 body=[
  "Angular الحديث مختلف عن اللي في الكورسات القديمة: Standalone Components بدل NgModules، وSignals بدل الاعتماد الكلي على RxJS للحالة المحلية، وControl Flow جديد (@if و@for) بدل *ngIf و*ngFor. الترتيب الصح: TypeScript أساسي ← Components وTemplates وData Binding ← Routing ← Services وHTTP ← Reactive Forms ← Signals وRxJS ← Guards وInterceptors ← Lazy Loading والأداء.",
  "كل مرحلة بمشروع: صفحة منتجات ثابتة، ثم نفسها من API حقيقية، ثم تضيف Login وGuard، ثم Form بتسجيل وValidation. المنصة دي نفسها مثال حي: كل صفحة فيها Standalone Component، والحالة بـ Signals، والتوكن بيتلزق في الطلبات بـ Interceptor، وصفحة الأدمن محمية بـ Guard حسب الـ Role."],
 points=["اتعلم Angular الحديث: Standalone + Signals + @for/@if", "TypeScript قبل Angular، مش العكس", "Reactive Forms للفورمات الحقيقية، Template Forms للبسيط بس", "Lazy Loading من أول ما المشروع يكبر"],
 code_title="Standalone Component حديث بـ Signals",
 code=r'''@Component({
  selector: 'app-counter',
  standalone: true,
  template: `
    <button (click)="dec()">-</button>
    <span>{{ count() }}</span>
    <button (click)="inc()">+</button>
    @if (count() > 10) { <p>عديت العشرة!</p> }
  `
})
export class CounterComponent {
  count = signal(0);
  inc() { this.count.update(v => v + 1); }
  dec() { this.count.update(v => v - 1); }
}''',
 exercise="اعمل Component عداد بـ Signal وcomputed بيحسب الضعف، واعرض رسالة بـ @if لما العدد يعدي حد معين.",
 tags=["roadmap", "angular", "typescript"]),

dict(track="angular", slug="components-signals", title="Components وSignals: إدارة حالة بسيطة وسريعة", level="متوسط", minutes=18,
 summary="إمتى Signal وإمتى RxJS، وcomputed وeffect، وفخ الـ Getter اللي بيجمد الصفحة.",
 body=[
  "الـ Signal هو قيمة Angular بيعرف مين بيقراها، فلو اتغيرت بيحدث بس الأماكن المتأثرة بدل ما يفحص الشجرة كلها. استخدم signal للحالة المحلية (بحث، فلتر، تبويب مفتوح)، وcomputed للقيم المشتقة (قائمة مفلترة من قائمة أصلية + كلمة بحث)، وeffect للآثار الجانبية زي الحفظ في localStorage. أما RxJS فمكانه التدفقات الزمنية: HTTP، أحداث متكررة، Debounce للبحث، وWebSocket.",
  "فخ خطير وقعنا فيه قبل كده في تطبيقات حقيقية: ربط الـ Template بـ Getter بيبني Array جديدة كل مرة، فـ Angular يشوف مرجع جديد كل Change Detection ويعيد بناء القائمة للأبد لحد ما الصفحة تجمد على شاشة سودا. الحل: خزن النتيجة في Property أو computed، واستخدم track في @for بمفتاح ثابت، فالعناصر اللي متغيرتش متتعادش."],
 points=["Signal للحالة، computed للمشتق، effect للأثر الجانبي", "RxJS للتدفقات: HTTP وبحث وWebSocket", "ممنوع Getter بيبني Array جديدة في الـ Template", "@for دايمًا بـ track على Id ثابت"],
 code_title="بحث وفلترة بـ computed من غير إعادة بناء لا نهائية",
 code=r'''export class LessonsComponent {
  lessons = signal<Lesson[]>([]);
  search = signal('');

  filtered = computed(() => {
    const term = this.search().trim();
    return term
      ? this.lessons().filter(l => l.title.includes(term))
      : this.lessons();
  });
}
// في الـ Template:
// @for (lesson of filtered(); track lesson.id) { ... }''',
 exercise="حوّل أي Getter في مشروعك بيبني قائمة مفلترة إلى computed، وضيف track لكل @for، ولاحظ الفرق في سلاسة الصفحة.",
 tags=["signals", "components", "performance"]),

dict(track="angular", slug="routing-guards", title="Routing وGuards وLazy Loading", level="متوسط", minutes=16,
 summary="تنظيم المسارات، حماية الصفحات حسب الدور، وتحميل الكود عند الحاجة بس.",
 body=[
  "الـ Router بيحول الـ URL لComponent. نظم المسارات كشجرة تعكس أقسام التطبيق، واستخدم Lazy Loading بـ loadComponent عشان كود صفحة الأدمن مثلًا ميتحملش مع أول زيارة لصفحة الدروس، فيقل حجم الـ Bundle الأول ويسرع الفتح. ومرر الـ Id في المسار (lesson/:id) بدل ما تخزنه في Service، عشان الرابط يبقى قابل للمشاركة والرجوع بزر Back يشتغل صح.",
  "الـ Guard بيقرر هل التنقل مسموح: canActivate لصفحة الأدمن بيفحص هل المستخدم Admin، ولو لا بيحوله للوجين. بس خليك فاكر: الـ Guard تجربة استخدام مش حماية، لأن أي حد يقدر يعدل كود الفرونت. الحماية الحقيقية في الباك إند بـ [Authorize(Roles = \"Admin\")] على الـ Endpoint نفسه، والـ Guard بس بيمنع المستخدم العادي من يشوف صفحة مش بتاعته."],
 points=["Lazy Loading لكل قسم كبير بـ loadComponent", "الـ Id في الـ URL مش في Service", "Guard = تجربة استخدام، الحماية الحقيقية في الباك", "صفحة 404 ومسار افتراضي لأي رابط غلط"],
 code_title="مسارات كسولة + Guard حسب الدور",
 code=r'''export const routes: Routes = [
  { path: '', loadComponent: () => import('./pages/home').then(m => m.HomePage) },
  { path: 'lesson/:id', loadComponent: () => import('./pages/lesson').then(m => m.LessonPage) },
  {
    path: 'admin',
    canActivate: [adminGuard],
    loadComponent: () => import('./pages/admin').then(m => m.AdminPage)
  },
  { path: '**', redirectTo: '' }
];

export const adminGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  return auth.isAdmin() ? true : router.createUrlTree(['/login']);
};''',
 exercise="حوّل مسارات مشروعك لـ Lazy Loading، وقارن حجم الـ Bundle قبل وبعد من ناتج ng build.",
 tags=["routing", "guards", "lazy-loading"]),

dict(track="angular", slug="http-interceptors", title="HTTP وInterceptors: التوكن وتجديد الجلسة تلقائيًا", level="متوسط", minutes=20,
 summary="إلزاق JWT في كل طلب، التعامل مع 401 بتجديد Refresh Token مرة واحدة، ومعالجة أخطاء موحدة.",
 body=[
  "الـ Interceptor بيقف في النص بين كودك والشبكة: يضيف Authorization Header، يظهر Loading، ويتعامل مع الأخطاء بشكل موحد بدل تكرار نفس الكود في كل Service. النمط الاحترافي للجلسة: Access Token قصير العمر (15 دقيقة) في الذاكرة بس، وRefresh Token طويل في HttpOnly Cookie مبيشوفوش JavaScript أصلًا، فحتى لو حصل XSS التوكن الطويل مش متاح للسرقة.",
  "لما طلب يرجع 401 لأن الـ Access Token انتهى، الـ Interceptor بينادي /auth/refresh مرة واحدة، ولو نجح يعيد الطلب الأصلي بالتوكن الجديد من غير ما المستخدم يحس. ولو طلبات كتير وقعت في نفس اللحظة، لازم التجديد يحصل مرة واحدة والباقي يستنى نتيجته، وإلا هتعمل سباق تجديدات يبطل بعضه. المنصة دي مطبقة النمط ده بالكامل في auth.interceptor.ts."],
 points=["Access Token في الذاكرة، Refresh في HttpOnly Cookie", "Interceptor واحد للتوكن والأخطاء والـ Loading", "401 ← تجديد مرة واحدة ← إعادة الطلب الأصلي", "طلبات متوازية تستنى نفس عملية التجديد"],
 code_title="Interceptor بيجدد الجلسة ويعيد الطلب عند 401",
 code=r'''export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(AuthService);
  const token = auth.accessToken();
  const authed = token
    ? req.clone({ setHeaders: { Authorization: `Bearer ${token}` } })
    : req;

  return next(authed).pipe(
    catchError(err => {
      if (err.status === 401 && !req.url.includes('/auth/')) {
        return auth.refresh().pipe(
          switchMap(() => next(req.clone({
            setHeaders: { Authorization: `Bearer ${auth.accessToken()}` }
          })))
        );
      }
      return throwError(() => err);
    })
  );
};''',
 exercise="طبق Interceptor بيضيف التوكن وبيسجل زمن كل طلب، واتأكد من تبويب Network إن الهيدر موجود في الطلبات المحمية بس.",
 tags=["http", "interceptor", "jwt"]),

dict(track="angular", slug="reactive-forms", title="Reactive Forms وValidation زي المواقع الكبيرة", level="متوسط", minutes=16,
 summary="FormGroup وValidators مخصصة ورسائل خطأ واضحة، والفرق بين Validation الفرونت والباك.",
 body=[
  "الـ Reactive Forms بيخلي نموذج الفورم في الكود: كل حقل ليه قيمة وحالة وValidators، فتقدر تختبره وتتحكم فيه برمجيًا. اعرض رسالة الخطأ بعد ما المستخدم يلمس الحقل ويغلط (touched) مش من أول ما الصفحة تفتح، وعطّل زرار الإرسال أثناء الطلب عشان متبعتش مرتين، واعرض خطأ السيرفر في مكان واضح بدل ما الفورم تسكت.",
  "Validation الفرونت لتجربة المستخدم بس: أي حد يقدر يتجاوزها وينادي الـ API مباشرة، فالباك لازم يعيد نفس التحقق كاملًا ويرجع 400 برسائل واضحة. القاعدة الذهبية: الفرونت يمنع الغلطة البريئة، والباك يمنع الغلطة المتعمدة."],
 points=["رسائل خطأ بعد touched، مش عند فتح الصفحة", "تعطيل زرار الإرسال أثناء الطلب", "Validators مخصصة لقواعدك (قوة كلمة السر مثلًا)", "نفس الـ Validation في الباك إلزامي"],
 code_title="فورم تسجيل بـ Validation كاملة",
 code=r'''form = this.fb.nonNullable.group({
  name: ['', [Validators.required, Validators.minLength(3)]],
  email: ['', [Validators.required, Validators.email]],
  password: ['', [Validators.required, Validators.minLength(8),
                  Validators.pattern(/^(?=.*[A-Za-z])(?=.*\d).+$/)]],
});

submit() {
  if (this.form.invalid) { this.form.markAllAsTouched(); return; }
  this.auth.register(this.form.getRawValue()).subscribe({ /* ... */ });
}''',
 exercise="اعمل فورم تسجيل برسائل خطأ عربية واضحة لكل حقل، وجرّب تبعت بيانات غلط من Postman مباشرة واتأكد إن الباك بيرفضها.",
 tags=["forms", "validation", "ux"]),

dict(track="angular", slug="rxjs-essentials", title="RxJS اللي هتستخدمه فعلًا: switchMap وdebounce وtakeUntilDestroyed", level="متقدم", minutes=18,
 summary="خمسة Operators بيغطوا 90% من شغلك، وتسريبات الذاكرة اللي بتيجي من اشتراكات منسية.",
 body=[
  "مش لازم تحفظ 100 Operator. اللي هتستخدمهم يوميًا: map للتحويل، switchMap لبحث بيكنسل الطلب القديم لما تكتب حرف جديد، debounceTime لانتظار توقف الكتابة، distinctUntilChanged لمنع تكرار نفس البحث، وcatchError لمعالجة الخطأ من غير ما التدفق يموت. بحث الدروس في المنصة دي بيستخدم التركيبة دي بالضبط.",
  "كل subscribe من غير إلغاء هو تسريب ذاكرة محتمل: الـ Component اتدمر والاشتراك لسه عايش وبيحدث واجهة مش موجودة. الحل الحديث takeUntilDestroyed() أو استخدام async pipe في الـ Template اللي بيلغي الاشتراك تلقائيًا. ولو البيانات حالة محلية بسيطة، Signal أبسط من Observable أصلًا."],
 points=["switchMap للبحث: الطلب القديم بيتلغي تلقائيًا", "debounceTime(300) + distinctUntilChanged قبل أي بحث", "takeUntilDestroyed أو async pipe، مفيش subscribe منسي", "حالة محلية بسيطة؟ Signal أبسط من RxJS"],
 code_title="بحث حي بالتركيبة الصح",
 code=r'''this.searchControl.valueChanges.pipe(
  debounceTime(300),
  distinctUntilChanged(),
  switchMap(term => this.api.searchLessons(term).pipe(
    catchError(() => of([]))
  )),
  takeUntilDestroyed(this.destroyRef)
).subscribe(results => this.lessons.set(results));''',
 exercise="حوّل بحث في مشروعك لتركيبة debounce + switchMap، وراقب تبويب Network وانت بتكتب بسرعة: لازم يطلع طلب واحد أخير بس.",
 tags=["rxjs", "observables", "memory"]),
]

# ---------------------------------------------------------------- Ionic
LESSONS += [
dict(track="ionic", slug="ionic-roadmap", title="Ionic وCapacitor: تطبيق واحد لآندرويد وiOS", level="مبتدئ", minutes=14,
 summary="إزاي Ionic بيشتغل، الفرق بينه وبين Flutter وReact Native، وخطوات بناء APK.",
 body=[
  "Ionic بيبني واجهة الموبايل بتقنيات الويب (Angular هنا) وCapacitor بيغلفها في تطبيق أصلي ويديك وصول لخصائص الجهاز: كاميرا، تخزين آمن، إشعارات، GPS. الميزة الكبرى للي يعرف Angular إنه بيكتب بلغة واحدة وبيعرف كل حاجة تقريبًا، والثمن إن الأداء في الرسوميات الثقيلة أقل من الأصلي، لكنه ممتاز لتطبيقات الأعمال والمحتوى والشات.",
  "دورة الشغل: تطوير وتجربة في المتصفح بـ ionic serve، ثم ng build، ثم npx cap sync لنقل الويب لمشروع Android، ثم البناء من Android Studio أو Gradle لإنتاج APK للتجربة أو AAB للنشر على Google Play. أي تعديل ويب بعد كده محتاج build + sync من جديد، ونسيان الـ sync هو أشهر سبب لإن التعديل ميظهرش على الموبايل."],
 points=["Ionic = واجهة، Capacitor = جسر للجهاز", "جرّب في المتصفح أولًا، الجهاز للتحقق الأخير", "بعد كل تعديل: build ثم cap sync", "APK للتجربة، AAB للنشر على المتجر"],
 code_title="أوامر دورة البناء الأساسية",
 code=r'''npm install
ionic serve                 # تطوير في المتصفح
ng build                    # بناء الويب
npx cap sync android        # نقل الويب لمشروع أندرويد
npx cap open android        # فتح Android Studio للبناء والنشر''',
 exercise="ابني أي مشروع Ionic عندك لـ APK وثبته على موبايلك، وعدّل لون زرار وكرر build + sync واتأكد إن التعديل وصل للجهاز.",
 tags=["ionic", "capacitor", "android"]),

dict(track="ionic", slug="ionic-navigation", title="Navigation وLifecycle في Ionic: ليه الصفحة مش بتتحدث؟", level="متوسط", minutes=16,
 summary="ionViewWillEnter بدل ngOnInit، وStack التنقل، وتمرير البيانات بين الصفحات.",
 body=[
  "Ionic بيحتفظ بالصفحات السابقة في Stack عشان زر الرجوع يبقى فوري، فالصفحة مش بتتدمر وتتخلق كل مرة زي الويب. عشان كده ngOnInit بيشتغل مرة واحدة بس، ولو جلبت البيانات فيه هتلاقيها قديمة لما ترجع للصفحة. المكان الصح لجلب أو تحديث البيانات هو ionViewWillEnter اللي بيشتغل كل مرة الصفحة تظهر.",
  "مرر المعرفات في الـ Route (chat/:id) واجلب البيانات في الصفحة نفسها، بدل تمرير Object كامل في الذاكرة بيضيع لو التطبيق اتقفل واتفتح على نفس الصفحة. واستخدم NavController أو Router العادي بتنقل واضح، وتجنب خلط الاتنين في نفس المشروع."],
 points=["ionViewWillEnter لتحديث البيانات كل ظهور", "ngOnInit مرة واحدة بس بسبب الـ Stack", "مرر Id في المسار واجلب البيانات في الصفحة", "طريقة تنقل واحدة في المشروع كله"],
 code_title="تحديث البيانات كل مرة الصفحة تظهر",
 code=r'''export class ChatsPage {
  chats = signal<Chat[]>([]);

  ionViewWillEnter() {
    this.chatService.getChats().subscribe(c => this.chats.set(c));
  }
}''',
 exercise="في تطبيق عندك، انقل جلب البيانات من ngOnInit لـ ionViewWillEnter وجرّب ترجع للصفحة بعد تعديل من صفحة تانية.",
 tags=["ionic", "navigation", "lifecycle"]),

dict(track="ionic", slug="ionic-storage-security", title="تخزين آمن على الموبايل: التوكن مش في localStorage", level="متقدم", minutes=18,
 summary="Secure Storage وKeychain/Keystore، وHTTPS إلزامي، وإعدادات Capacitor الآمنة.",
 body=[
  "أي حاجة جوه التطبيق أو في localStorage تعتبر منشورة: أي حد يقدر يفك الـ APK ويقرأ الأسرار اللي فيه. عشان كده مفاتيح API السرية مكانها الباك إند بس، والتطبيق بينادي الباك بتوكن المستخدم نفسه. وتوكن الجلسة الطويل (Refresh Token) يتخزن في Secure Storage اللي بيستخدم Android Keystore وiOS Keychain، مش في localStorage المكشوف لأي XSS أو جهاز معموله Root.",
  "إعدادات Capacitor الآمنة: cleartext false وallowMixedContent false عشان مفيش اتصال HTTP غير مشفر، وكل الـ API على HTTPS بشهادة سليمة. وفي نسخة النشر: debuggable مقفول، وallowBackup مقفول للبيانات الحساسة، وWebView debugging مقفول. دي نفس النقاط اللي بتظهر في تقارير اختبار الاختراق زي تقرير SmartIN."],
 points=["لا أسرار في الـ APK أو environment.ts أبدًا", "Refresh Token في Secure Storage (Keystore/Keychain)", "HTTPS فقط: cleartext وmixed content مقفولين", "Release: debuggable وallowBackup مقفولين"],
 code_title="حفظ وقراءة التوكن من التخزين الآمن",
 code=r'''import { SecureStoragePlugin } from 'capacitor-secure-storage-plugin';

await SecureStoragePlugin.set({ key: 'refresh_token', value: token });
const { value } = await SecureStoragePlugin.get({ key: 'refresh_token' });
await SecureStoragePlugin.remove({ key: 'refresh_token' }); // عند تسجيل الخروج''',
 exercise="ابحث في مشروعك عن localStorage وابحث عن أي مفتاح سري في environment.ts، وانقل التوكن لتخزين آمن والمفتاح للباك إند.",
 tags=["ionic", "security", "storage"]),

dict(track="ionic", slug="ionic-performance", title="أداء Ionic: الشاشة السودا وأسبابها الحقيقية", level="متقدم", minutes=18,
 summary="درس من تجربة حقيقية: Getter بيبني Arrays كل دورة، وأيقونات غير مسجلة، وحلها.",
 body=[
  "أشهر سبب لشاشة سودا أو تجميد عند فتح تطبيق Ionic: ربط الـ Template بـ Getter بيبني Array أو Object جديد كل مرة Angular يفحص التغييرات. كل دورة فحص تلاقي مرجع جديد فتعيد بناء القائمة، وإعادة البناء تعمل دورة فحص جديدة، حلقة لا نهائية تجمد الصفحة قبل أول رسم. الحل: احسب القائمة مرة وخزنها في Property أو Signal/computed، وحدّثها بس لما البيانات أو الفلتر يتغير، وضيف trackBy/track بمفتاح ثابت لكل قائمة.",
  "السبب التاني: أيقونات ion-icon بأسماء مش مسجلة بـ addIcons، فالتطبيق يطلب ملفات SVG من الشبكة ويرجع 404 وتظهر فاضية وتزود الحلقة. سجل كل أيقونة بتستخدمها عشان تتبني جوه الـ Bundle. وضيف دايمًا رسالة تحميل ظاهرة ومعالج أخطاء في index.html يعرض الخطأ على الشاشة بدل شاشة سودا صامتة، واختبر البناء النهائي في متصفح حقيقي قبل ما تبعته لحد: نجاح الـ Build مش معناه التطبيق شغال."],
 points=["Getter بيبني Array في Template = تجميد مؤكد", "computed/Property مخزنة + track بمفتاح ثابت", "سجل كل الأيقونات بـ addIcons", "اختبر في متصفح وجهاز، الـ Build الناجح مش كفاية"],
 code_title="النمط الصح: قائمة محسوبة مرة ومخزنة",
 code=r'''// غلط: بيرجع Array جديدة كل دورة فحص
// get groups() { return this.buildGroups(); }

// صح: computed بيتحسب بس لما المدخلات تتغير
groups = computed(() => this.buildGroups(this.matches(), this.filter()));
// وفي القالب: @for (g of groups(); track g.date) { ... }''',
 exercise="ابحث في مشروعك عن get في أي Component مربوطة بالـ Template، وحوّلها لـ computed، وسجل أي أيقونة ناقصة.",
 tags=["ionic", "performance", "debugging"]),

dict(track="ionic", slug="ionic-push-native", title="Push Notifications وNative Plugins باحتراف", level="متوسط", minutes=16,
 summary="FCM للإشعارات، صلاحيات الجهاز، والتعامل مع الإشعار كتلميح مش كبيانات موثوقة.",
 body=[
  "الإشعارات بتمر عبر Firebase Cloud Messaging: التطبيق بياخد Device Token ويرسله للباك إند، والباك هو اللي يبعت الإشعار وقت الحدث. اطلب إذن الإشعارات في لحظة مفهومة للمستخدم (بعد ما يعمل حاجة تستاهل تنبيه) مش أول ما يفتح التطبيق، وحدّث الـ Token عند كل تسجيل دخول لأنه بيتغير.",
  "قاعدة أمان مهمة: محتوى الإشعار تلميح غير موثوق، ممكن يكون قديم أو متلاعب بيه. خد الـ Id بس واجلب البيانات الحقيقية من الـ API بعد فتح التطبيق، ومتفتحش أي URL جاي في الإشعار مباشرة. ونفس المنطق لأي Native Plugin: اطلب الصلاحية وقت الحاجة، واتعامل مع الرفض برسالة واضحة وبديل."],
 points=["Device Token يتبعت للباك ويتحدث مع كل دخول", "اطلب الإذن في لحظة ليها معنى للمستخدم", "الإشعار تلميح: خد Id واجلب من API", "متفتحش URL جاي من إشعار مباشرة"],
 code_title="تسجيل الإشعارات وإرسال التوكن للباك",
 code=r'''await PushNotifications.requestPermissions();
await PushNotifications.register();

PushNotifications.addListener('registration', token => {
  this.api.saveDeviceToken(token.value).subscribe();
});

PushNotifications.addListener('pushNotificationActionPerformed', action => {
  const chatId = action.notification.data?.chatId;
  if (chatId) this.router.navigate(['/chat', chatId]); // البيانات من API
});''',
 exercise="ضيف تسجيل إشعارات لمشروعك واطبع الـ Device Token، وابعته للباك وخزنه مرتبط بالمستخدم.",
 tags=["ionic", "push", "capacitor"]),
]

# ---------------------------------------------------------------- SQL
LESSONS += [
dict(track="sql", slug="sql-roadmap", title="خريطة SQL Server: من أول SELECT لحد ضبط الأداء", level="مبتدئ", minutes=12,
 summary="الترتيب الصح: أساسيات الاستعلام، JOIN، تجميع، تصميم، Indexes، ثم أداء وTransactions.",
 body=[
  "الترتيب الصح لتعلم SQL: SELECT وWHERE وORDER BY ← JOIN بأنواعه ← GROUP BY وAggregates ← Subqueries وCTE ← تصميم الجداول والعلاقات والـ Normalization ← Indexes وExecution Plans ← Transactions وLocking ← Stored Procedures وViews. كل مرحلة طبّقها على داتابيز حقيقية صغيرة زي جداول المنصة دي: Users وLessons وTracks وInterviewQuestions.",
  "أهم عادة من أول يوم: فكر في البيانات كمجموعات (Sets) مش صف صف. الـ SQL القوي بيوصف النتيجة المطلوبة مرة واحدة، والـ SQL الضعيف بيلف على الصفوف بـ Cursor أو حلقات. وكل Query تكتبها اسأل: هترجع كام صف؟ وهتتنفذ كام مرة في الثانية؟ الإجابة بتحدد هل محتاجة Index ولا لا."],
 points=["فكر Sets مش صفوف وحلقات", "JOIN وGROUP BY قلب الشغل اليومي", "التصميم الصح من الأول يوفر سنين صيانة", "كل Query: كام صف وكام مرة في الثانية؟"],
 code_title="استعلام يجمع الدروس حسب المسار والمستوى",
 code=r'''SELECT TrackSlug, Level, COUNT(*) AS Lessons, SUM(Minutes) AS TotalMinutes
FROM Lessons
WHERE IsPublished = 1
GROUP BY TrackSlug, Level
ORDER BY TrackSlug, Lessons DESC;''',
 exercise="على داتابيز المنصة، اكتب Query بتجيب عدد أسئلة الانترفيو لكل موضوع ومستوى خبرة.",
 tags=["roadmap", "sql", "sql-server"]),

dict(track="sql", slug="joins-groupby", title="JOIN وGROUP BY من غير أخطاء التكرار", level="مبتدئ", minutes=18,
 summary="INNER وLEFT JOIN، وليه النتائج بتتضاعف، وHAVING مقابل WHERE.",
 body=[
  "الـ INNER JOIN بيجيب الصفوف المتطابقة في الجدولين بس، والـ LEFT JOIN بيجيب كل صفوف الشمال حتى لو مفيش مقابل ويملى الباقي NULL. أخطر غلطة: JOIN مع جدول فيه صفوف متعددة لكل سجل فيضاعف النتائج والمجاميع من غير ما تحس. قبل ما تجمع SUM بعد JOIN، اتأكد إن كل صف في النتيجة بيمثل الحاجة اللي بتجمعها مرة واحدة بس.",
  "الفرق بين WHERE وHAVING: الـ WHERE بيفلتر الصفوف قبل التجميع، والـ HAVING بيفلتر المجموعات بعد التجميع. فلترة على عمود عادي مكانها WHERE لأنها أسرع وبتستخدم الـ Index، وفلترة على نتيجة تجميع زي COUNT أكبر من 5 مكانها HAVING."],
 points=["LEFT JOIN لما عايز الكل حتى بلا مقابل", "احذر تضاعف الصفوف بعد JOIN قبل SUM", "WHERE قبل التجميع، HAVING بعده", "COUNT(*) غير COUNT(column) مع NULL"],
 code_title="مسارات بعدد دروسها حتى لو المسار فاضي",
 code=r'''SELECT t.Name, COUNT(l.Id) AS LessonCount
FROM Tracks t
LEFT JOIN Lessons l ON l.TrackSlug = t.Slug AND l.IsPublished = 1
GROUP BY t.Name
HAVING COUNT(l.Id) >= 0
ORDER BY LessonCount DESC;''',
 exercise="اكتب Query بتجيب المستخدمين وعدد الدروس اللي خلصوها، بما فيهم اللي مخلصوش ولا درس، ورتبهم تنازليًا.",
 tags=["join", "group-by", "queries"]),

dict(track="sql", slug="schema-design", title="تصميم Schema سليم: Normalization وعلاقات وقيود", level="متوسط", minutes=20,
 summary="إزاي تقسم الجداول، أنواع العلاقات، والمفاتيح والقيود اللي تحمي بياناتك.",
 body=[
  "الـ Normalization ببساطة: كل معلومة تتخزن مرة واحدة في مكانها الصح. اسم المسار يتخزن في جدول Tracks مش مكرر في كل درس، فلو الاسم اتغير يتغير في مكان واحد. العلاقات: One-to-Many (مسار ليه دروس كتير) بمفتاح أجنبي في جهة الـ Many، وMany-to-Many (مستخدم ودروس مكتملة) بجدول وسيط فيه المفتاحين ومعلومات العلاقة زي تاريخ الإكمال.",
  "القيود هي حارس البيانات: Primary Key لكل جدول، Foreign Key يمنع درس بمسار مش موجود، Unique على Email وSlug، Check على القيم المسموحة، وNOT NULL على اللي لازم يوجد. أي قاعدة تقدر تفرضها في الداتابيز افرضها هناك، لأن الكود ممكن يغلط أو يتنسى، لكن الداتابيز مش هتسمح ببيانات فاسدة تدخل أصلًا."],
 points=["كل معلومة مرة واحدة في مكانها", "Many-to-Many = جدول وسيط", "Unique وCheck وFK في الداتابيز مش الكود بس", "أسماء واضحة وأنواع بيانات مناسبة للحجم"],
 code_title="جدول وسيط لتقدم المستخدم مع قيود كاملة",
 code=r'''CREATE TABLE UserProgress (
    UserId    INT NOT NULL REFERENCES Users(Id),
    LessonId  INT NOT NULL REFERENCES Lessons(Id),
    CompletedAt DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
    CONSTRAINT PK_UserProgress PRIMARY KEY (UserId, LessonId)
);''',
 exercise="صمم Schema لتطبيق مهام: مستخدمين ومشاريع ومهام وتصنيفات، وحدد العلاقات والقيود قبل ما تكتب أي كود.",
 tags=["design", "normalization", "schema"]),

dict(track="sql", slug="indexes-plans", title="Indexes وExecution Plans: ليه الـ Query بطيئة؟", level="متقدم", minutes=22,
 summary="Clustered وNon-Clustered، قراءة خطة التنفيذ، وIndex بيخدم الاستعلام فعلًا.",
 body=[
  "الـ Index زي فهرس الكتاب: بدل ما الداتابيز تقرأ الجدول كله (Table Scan) بتروح للصفوف المطلوبة مباشرة (Index Seek). الـ Clustered Index بيحدد ترتيب البيانات فعليًا وواحد بس لكل جدول وغالبًا هو الـ Primary Key، والـ Non-Clustered فهارس إضافية على أعمدة بتفلتر وترتب وتربط بيها كتير، وممكن تضم أعمدة إضافية بـ INCLUDE عشان الاستعلام يخلص من الفهرس نفسه.",
  "تشخيص البطء بيبدأ من Execution Plan الفعلية: دور على Table/Index Scan على جدول كبير، وعلى عمليات Sort وHash Match المكلفة، وعلى فرق كبير بين الصفوف المتوقعة والفعلية. بس كل Index بيبطأ الكتابة وبياخد مساحة، فمتعملش Index لكل عمود: اعمله للاستعلامات المتكررة البطيئة فعلًا، وراجع الفهارس غير المستخدمة واحذفها."],
 points=["Seek سريع، Scan على جدول كبير علامة خطر", "Index على أعمدة WHERE وJOIN وORDER BY المتكررة", "INCLUDE للأعمدة اللي بتتقرأ بس", "كل Index له تكلفة كتابة ومساحة"],
 code_title="Index مركب بيخدم فلترة وترتيب قائمة الدروس",
 code=r'''CREATE INDEX IX_Lessons_Track_Sort
ON Lessons (TrackSlug, SortOrder)
INCLUDE (Title, Level, Minutes);

-- تحقق من الخطة قبل وبعد
SET STATISTICS IO ON;
SELECT Title, Level, Minutes FROM Lessons
WHERE TrackSlug = 'dotnet' ORDER BY SortOrder;''',
 exercise="خد أبطأ Query عندك، شوف خطتها، وضيف Index مناسب، وقارن Logical Reads قبل وبعد بـ STATISTICS IO.",
 tags=["indexes", "performance", "execution-plan"]),

dict(track="sql", slug="transactions-locking", title="Transactions وLocking: بيانات سليمة تحت ضغط متزامن", level="متقدم", minutes=20,
 summary="ACID عمليًا، مستويات العزل، Deadlocks، وتحديثات متزامنة من غير فقدان.",
 body=[
  "الـ Transaction بيجمع عمليات لازم تنجح كلها أو تفشل كلها: تحويل رصيد، أو إنشاء مستخدم مع تقدمه الابتدائي. خصائص ACID معناها عمليًا إن مفيش حالة نصف منجزة هتتسرب للبيانات. خلي الـ Transaction قصيرة: متفتحهاش وتستنى إدخال مستخدم أو نداء شبكة، لأن الأقفال هتفضل ماسكة الصفوف وكل اللي جاي هيستنى.",
  "مستوى العزل الافتراضي Read Committed بيمنع قراءة بيانات غير ملتزمة، لكنه مش بيمنع كل سيناريوهات التزامن: تحديثين متزامنين على نفس الصف ممكن واحد يضيع التاني (Lost Update). الحل Optimistic Concurrency بـ RowVersion: التحديث بينجح بس لو النسخة متغيرتش من وقت القراءة، وEF Core بيدعمها جاهز. والـ Deadlock بيحصل لما عمليتين يمسكوا موارد بترتيب عكسي، وعلاجه ترتيب ثابت للوصول وTransactions قصيرة وإعادة محاولة."],
 points=["Transaction قصيرة، بلا انتظار شبكة أو مستخدم", "RowVersion لمنع Lost Update مع EF Core", "ترتيب وصول ثابت للجداول يقلل Deadlocks", "أعد المحاولة عند Deadlock بدل ما تفشل العملية"],
 code_title="Optimistic Concurrency بـ RowVersion في EF Core",
 code=r'''public class Lesson
{
    public int Id { get; set; }
    public string Title { get; set; } = "";
    [Timestamp]
    public byte[] RowVersion { get; set; } = [];
}
// عند الحفظ لو حد عدّل قبلك: DbUpdateConcurrencyException
// ترجع للعميل 409 Conflict بدل ما تضيع تعديله بصمت''',
 exercise="جرّب تحدث نفس الصف من نافذتين Query في نفس الوقت ولاحظ الأقفال، ثم طبّق RowVersion في مشروع EF وجرّب سيناريو التعارض.",
 tags=["transactions", "locking", "concurrency"]),

dict(track="sql", slug="sql-security", title="أمان SQL: Injection وصلاحيات أقل ما يمكن", level="متوسط", minutes=16,
 summary="Parameterized Queries دايمًا، حساب تطبيق محدود الصلاحيات، ونسخ احتياطي مجرّب.",
 body=[
  "الـ SQL Injection بيحصل لما تبني الاستعلام بلصق نص المستخدم جوه الجملة، فيقدر يدخل كود SQL يتنفذ. الحل الوحيد الموثوق هو Parameters: القيمة بتتبعت منفصلة عن الجملة ومبتتفسرش ككود أبدًا. EF Core بيعمل ده تلقائيًا في LINQ، والخطر بيظهر مع FromSqlRaw بلصق نصوص، فاستخدم الصيغة المُعامَلة دايمًا ومتثقش في أي تنقية يدوية.",
  "حساب الداتابيز اللي التطبيق بيتصل بيه لازم يكون بأقل صلاحيات ممكنة: قراءة وكتابة على جداول التطبيق بس، مش db_owner ولا sysadmin، فلو التطبيق اتخترق الضرر محدود. وفعّل تشفير الاتصال، وخزن Connection String بره الكود في Secrets أو Environment Variables، واعمل نسخ احتياطي دوري وجرّب استعادته فعلًا، لأن نسخة لم تُستعد من قبل هي أمل مش خطة."],
 points=["Parameters دايمًا، لصق النصوص ممنوع", "EF LINQ آمن، احذر FromSqlRaw باللصق", "حساب التطبيق أقل صلاحيات ممكنة", "نسخ احتياطي + تجربة استعادة دورية"],
 code_title="الغلط والصح في استعلام بحث",
 code=r'''-- غلط: حقن مباشر
-- EXEC(N'SELECT * FROM Lessons WHERE Title LIKE ...' + @term + ...)

-- صح: Parameter منفصل عن الجملة
SELECT Id, Title FROM Lessons
WHERE Title LIKE '%' + @term + '%';''',
 exercise="ابحث في مشروعك عن أي بناء SQL بلصق نصوص أو FromSqlRaw، وحوّله لParameters، وراجع صلاحيات حساب الاتصال.",
 tags=["security", "injection", "backup"]),
]

# ---------------------------------------------------------------- AI
LESSONS += [
dict(track="ai", slug="ai-tools-map", title="خريطة أدوات AI للمطور: كل أداة لمهمتها", level="مبتدئ", minutes=16,
 summary="ChatGPT وClaude وCopilot وCursor وGemini: إمتى تستخدم كل واحدة وإمتى لا.",
 body=[
  "الأدوات بتنقسم لثلاث عائلات: مساعدات محادثة عامة (ChatGPT وClaude وGemini) ممتازة للشرح والتخطيط ومراجعة الكود وتصميم الحلول، ومساعدات جوه المحرر (GitHub Copilot وCursor وWindsurf) بتكتب وتعدل كود في سياق مشروعك، وأدوات متخصصة (بحث، صور، صوت، تحليل بيانات). اختيار الأداة الصح لنصف المهمة: صمم الحل في محادثة، نفذه في المحرر، وراجعه بعينك قبل أي Commit.",
  "القاعدة الذهبية: AI مسرّع للي فاهم، ومضلّل للي بينسخ. أي كود يولده لازم تفهمه وتختبره، خصوصًا في السيكيورتي والفلوس والبيانات. ومتحطش أسرار أو بيانات عملاء حقيقية في أي أداة خارجية، واستخدم نسخ الشركات المعتمدة في الشغل. قسم أدوات AI في المنصة بيجمع أهم الأدوات وطريقة استخدام كل واحدة بمثال Prompt جاهز."],
 points=["محادثة للتخطيط والشرح، محرر للتنفيذ", "افهم واختبر أي كود مولّد قبل اعتماده", "لا أسرار ولا بيانات عملاء في أدوات خارجية", "راجع السيكيورتي والأداء بنفسك دايمًا"],
 code_title="Prompt تصميم قبل التنفيذ (انسخه وعدّله)",
 code=r'''أنا ببني API بـ .NET 8 Clean Architecture وEF Core.
المطلوب: Endpoint لبحث الدروس مع Pagination وكاش.
قبل ما تكتب كود: اقترح التصميم، الطبقات المتأثرة،
المخاطر (أداء/سيكيورتي)، وبديلين مع مفاضلة مختصرة.''',
 exercise="خد مهمة حقيقية من مشروعك وجرّبها على أداتين مختلفتين، وقارن جودة التصميم والكود وعدد التعديلات اللي احتجتها.",
 tags=["ai", "tools", "productivity"]),

dict(track="ai", slug="prompt-engineering", title="Prompt Engineering للمبرمجين: اطلب صح تاخد صح", level="متوسط", minutes=18,
 summary="سياق وقيود ومثال وشكل مخرجات: وصفة Prompt بيطلع كود قابل للاستخدام من أول مرة.",
 body=[
  "الـ Prompt الضعيف بيقول اكتب كود تسجيل دخول، والقوي بيحدد: السياق (Stack المشروع ونسخه)، المطلوب بدقة، القيود (بلا مكتبات إضافية، async، معالجة أخطاء)، شكل المخرجات (كود + شرح مختصر + حالات اختبار)، ومثال على النمط المتبع في المشروع. كل ما السياق أدق، قلت جولات التصحيح. والصق رسالة الخطأ كاملة مع الكود المحيط بدل وصفها من ذاكرتك.",
  "تقنيات بتفرق: اطلب خطة قبل الكود في المهام الكبيرة، وقسم المهمة لخطوات صغيرة قابلة للمراجعة، واطلب من النموذج ينتقد حله بنفسه (إيه الثغرات وحالات الحافة؟)، واطلب بدائل مع مفاضلات بدل حل واحد. ولو الإجابة غلط، صحح بمعلومة جديدة محددة بدل تكرار نفس الطلب بصوت أعلى."],
 points=["سياق + مطلوب + قيود + شكل مخرجات + مثال", "خطة قبل كود في المهام الكبيرة", "اطلب نقد الحل وحالات الحافة", "الصق الخطأ كاملًا مع الكود المحيط"],
 code_title="قالب Prompt احترافي لإصلاح Bug",
 code=r'''السياق: Angular 17 Standalone + Signals، صفحة قائمة دروس.
المشكلة: الصفحة بتجمد عند الفتح، لا أخطاء في الكونسول.
الكود: [الصق الـ Component]
المطلوب: حدد السبب الأرجح، اشرحه في سطرين،
ثم اعرض الإصلاح كـ Diff صغير، واذكر ما يجب اختباره بعدها.''',
 exercise="خد آخر Prompt كتبته وأعد صياغته بالقالب الكامل، وقارن عدد جولات التصحيح اللي احتجتها.",
 tags=["ai", "prompt", "productivity"]),

dict(track="ai", slug="ai-in-editor", title="Copilot وCursor: AI جوه المحرر من غير فوضى", level="متوسط", minutes=16,
 summary="إكمال تلقائي وChat وتعديل متعدد الملفات، وقواعد مراجعة الكود المولّد.",
 body=[
  "مساعد المحرر بيشوف مشروعك: يقترح إكمالًا أثناء الكتابة، ويجاوب عن كودك، ويعدل ملفات متعددة بطلب واحد. قوته في المهام النمطية: كتابة DTOs وMappings وTests وCRUD متكرر، وشرح كود قديم، وRefactoring محدود النطاق. ضعفه إنه ممكن يخترع APIs مش موجودة أو يكرر نمط غلط موجود في المشروع، فالمراجعة مش اختيارية.",
  "عادات تحميك: اشتغل على Branch واعمل Commit قبل تعديلات AI الكبيرة عشان التراجع سهل، واطلب تغييرات صغيرة وراجع الـ Diff سطر سطر، وشغّل البناء والتيست بعد كل تعديل، وعلّم المساعد قواعد مشروعك بملف تعليمات (نمط التسمية، الطبقات، ممنوعات). ولو التعديل لمس سيكيورتي أو داتابيز، راجعه مرتين."],
 points=["مهام نمطية وTests وشرح كود قديم = ملعبه", "Commit قبل تعديل كبير، ومراجعة Diff سطر سطر", "بناء وتيست بعد كل تعديل مولّد", "ملف تعليمات بقواعد مشروعك يوجه المساعد"],
 code_title="ملف تعليمات مشروع للمساعد (مثال مختصر)",
 code=r'''# قواعد المشروع
- .NET 8 Clean Architecture: ممنوع DbContext في Controllers
- كل I/O async مع CancellationToken
- DTOs منفصلة عن Entities، لا تسريب لكلمات السر
- Angular: Standalone + Signals، track في كل @for''',
 exercise="اكتب ملف تعليمات لمشروعك الحالي وجرّب مهمة نمطية بالمساعد، وراجع الـ Diff وقارن التزامه بالقواعد قبل وبعد.",
 tags=["ai", "copilot", "cursor"]),

dict(track="ai", slug="ai-api-integration", title="دمج AI API في تطبيقك: من المفتاح لحد التحكم في التكلفة", level="متقدم", minutes=22,
 summary="نداء نموذج من الباك إند بأمان، Streaming، حدود استخدام، وتعامل مع أخطاء النموذج.",
 body=[
  "القاعدة الأولى: مفتاح AI API يعيش في الباك إند بس، والفرونت بينادي Endpoint عندك وانت بتنادي النموذج. كده تقدر تفرض Authentication وRate Limit لكل مستخدم، وتراقب التكلفة، وتمنع إساءة الاستخدام. خزن المفتاح في Secrets أو Environment Variables، وحط سقف إنفاق وتنبيهات، وسجل الاستخدام بعدد الـ Tokens لكل مستخدم.",
  "تجربة الاستخدام: الردود الطويلة بتتبعت Streaming جزء جزء عشان المستخدم يشوف تقدم بدل انتظار صامت. والتعامل مع المخرجات: النموذج ممكن يهلوس أو يرجع JSON مش سليم، فاتحقق من الشكل قبل الاستخدام، واطلب Structured Output بمخطط محدد لما تحتاج بيانات، وحط Timeout وإعادة محاولة محدودة وFallback برسالة واضحة. ومتعتمدش على مخرجات النموذج في قرارات مالية أو أمنية من غير تحقق برمجي."],
 points=["المفتاح في الباك إند فقط، أبدًا في الفرونت", "Rate Limit وسقف تكلفة ومراقبة Tokens", "Streaming للردود الطويلة", "تحقق من شكل المخرجات، النموذج ممكن يهلوس"],
 code_title="Endpoint آمن بينادي النموذج من الباك إند",
 code=r'''[Authorize]
[EnableRateLimiting("ai")]
[HttpPost("ask")]
public async Task<IActionResult> Ask(AskRequest req, CancellationToken ct)
{
    // المفتاح من الإعدادات السرية، لا يصل للفرونت أبدًا
    var answer = await aiClient.AskAsync(
        systemPrompt: "أنت مساعد تعليمي في .NET وAngular",
        userPrompt: req.Question, ct);
    return Ok(new { answer });
}''',
 exercise="صمم Endpoint مساعد ذكي لمنصة تعليمية: حدد حدود الاستخدام اليومية، وشكل الرد، وخطة التعامل مع انقطاع الخدمة.",
 tags=["ai", "api", "integration"]),

dict(track="ai", slug="ai-rag-agents", title="RAG وAgents: AI بيجاوب من بياناتك وينفذ مهام", level="متقدم", minutes=20,
 summary="Embeddings وبحث دلالي، ومتى تحتاج RAG فعلًا، وحدود الـ Agents الآمنة.",
 body=[
  "النموذج العام ميعرفش بيانات شركتك. حل RAG: قسم مستنداتك لأجزاء، حوّلها لـ Embeddings (تمثيل رقمي للمعنى)، خزنها في Vector Database، وعند السؤال اجلب أقرب الأجزاء معنى وحطها في سياق النموذج ليجاوب منها مع ذكر المصدر. كده الإجابات مبنية على بياناتك وقابلة للتحديث من غير إعادة تدريب، وتقدر تقيد الوصول حسب صلاحيات المستخدم قبل الاسترجاع.",
  "الـ Agent خطوة أبعد: نموذج بيخطط وينادي أدوات (بحث، داتابيز، APIs) وينفذ خطوات متسلسلة. قوته في المهام متعددة الخطوات، وخطره إنه ينفذ فعلًا غلط بثقة. القواعد: أدوات محدودة الصلاحيات، موافقة بشرية قبل أي فعل لا رجعة فيه (حذف، إرسال، دفع)، سجل كامل لكل خطوة، وحد أقصى لعدد الخطوات والتكلفة. ابدأ بـ RAG للإجابة، ومتروحش للـ Agents إلا بمهمة واضحة وحدود صارمة."],
 points=["RAG = استرجاع من بياناتك + إجابة بمصدر", "قيّد الاسترجاع بصلاحيات المستخدم", "Agent بأدوات محدودة وموافقة قبل الأفعال الخطرة", "سجل خطوات وحد أقصى للتكلفة والخطوات"],
 code_title="تدفق RAG في خمس خطوات",
 code=r'''// 1) تقسيم المستندات لأجزاء صغيرة
// 2) Embeddings لكل جزء وتخزينها في Vector DB
// 3) سؤال المستخدم -> Embedding -> أقرب أجزاء
// 4) الأجزاء + السؤال في Prompt النموذج
// 5) إجابة مبنية على المصادر مع ذكرها للمستخدم''',
 exercise="اختر مجموعة مستندات عندك وصمم خط RAG لها: حجم الأجزاء، طريقة التحديث، وقيود الصلاحيات، من غير كود.",
 tags=["ai", "rag", "agents"]),
]

# ---------------------------------------------------------------- Security
LESSONS += [
dict(track="security", slug="jwt-roles", title="JWT وRoles: Authentication وAuthorization صح", level="متوسط", minutes=22,
 summary="الفرق بين مين انت ومسموح لك بإيه، بنية التوكن، وPolicies بدل فحوص متناثرة.",
 body=[
  "الـ Authentication بيجاوب مين انت (Login ناجح)، والـ Authorization بيجاوب مسموح لك بإيه (Admin يقدر يضيف درس، Student لا). الـ JWT توكن موقّع بيحمل Claims زي UserId والRole وتاريخ الانتهاء، والسيرفر بيتحقق من التوقيع من غير ما يرجع للداتابيز كل مرة. التوكن مش مشفر، أي حد يقدر يقرأ محتواه، فمتحطش فيه أسرار، وحمايته في التوقيع وقصر عمره.",
  "طبق الصلاحيات بـ Policies مسماة (AdminOnly) بدل تكرار أسماء الأدوار في كل مكان، وافحص الملكية على مستوى السجل: مستخدم مسجل دخول مش معناه يقدر يعدل بيانات غيره، دي ثغرة IDOR الشهيرة. والفحص دايمًا في الباك إند على كل Endpoint، وإخفاء الزرار في الفرونت مجرد تجربة استخدام. المنصة دي فيها Roles: Admin وStudent، وEndpoints الأدمن محمية بـ Policy."],
 points=["AuthN مين انت، AuthZ مسموح لك بإيه", "JWT موقّع مش مشفر: لا أسرار جواه", "Policies مسماة بدل أسماء أدوار متناثرة", "افحص ملكية السجل، احذر IDOR"],
 code_title="حماية Endpoint بسياسة دور الأدمن",
 code=r'''builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("AdminOnly", p => p.RequireRole("Admin"));
});

[Authorize(Policy = "AdminOnly")]
[HttpPost]
public async Task<IActionResult> CreateLesson(CreateLessonDto dto, CancellationToken ct)
{
    var lesson = await lessons.CreateAsync(dto, ct);
    return CreatedAtAction(nameof(GetById), new { id = lesson.Id }, lesson);
}''',
 exercise="جرّب تنادي Endpoint أدمن بتوكن Student وبمن غير توكن، واتأكد إن الرد 403 و401 على الترتيب، مش 200 ولا 500.",
 tags=["jwt", "roles", "authorization"]),

dict(track="security", slug="refresh-token-rotation", title="Refresh Token Rotation: جلسة طويلة بأمان عالٍ", level="متقدم", minutes=20,
 summary="Access قصير وRefresh دوّار في HttpOnly Cookie، وكشف سرقة التوكن وإبطال الجلسات.",
 body=[
  "المعادلة: Access Token عمره 15 دقيقة في ذاكرة الفرونت، وRefresh Token عمره أيام في HttpOnly Secure Cookie مبيوصلهاش JavaScript. عند انتهاء الـ Access، الفرونت بينادي /auth/refresh والباك يتحقق من الـ Refresh ويصدر Access جديد وRefresh جديد ويلغي القديم، ده اسمه Rotation. الباك بيخزن Hash الـ Refresh Token في الداتابيز مش قيمته، فتسريب الداتابيز ميديش جلسات جاهزة.",
  "قوة الـ Rotation في كشف السرقة: لو Refresh قديم اتستخدم بعد ما اتلغى، معناها نسخة مسروقة، فالباك يلغي كل جلسات المستخدم فورًا ويجبره يسجل دخول من جديد. وكلمة السر بتتخزن بـ BCrypt أو Argon2 بملح تلقائي، أبدًا بنص صريح أو Hash سريع زي MD5 وSHA256 لوحدهم. وعند تسجيل الخروج أو تغيير كلمة السر، أبطل كل الـ Refresh Tokens."],
 points=["Access 15 دقيقة في الذاكرة، Refresh في HttpOnly Cookie", "Rotation: كل تجديد يلغي القديم", "خزن Hash الـ Refresh وكلمة سر بـ BCrypt", "إعادة استخدام قديم = إلغاء كل الجلسات"],
 code_title="تجديد مع Rotation وكشف إعادة الاستخدام",
 code=r'''public async Task<AuthResult> RefreshAsync(string refreshToken, CancellationToken ct)
{
    var hash = Hash(refreshToken);
    var stored = await repo.GetByHashAsync(hash, ct)
        ?? throw new UnauthorizedException("جلسة غير صالحة");

    if (stored.RevokedAt != null) // توكن ملغي اتستخدم تاني = سرقة محتملة
    {
        await repo.RevokeAllForUserAsync(stored.UserId, ct);
        throw new UnauthorizedException("تم إنهاء كل الجلسات لأسباب أمنية");
    }
    stored.RevokedAt = DateTime.UtcNow;
    return await IssueTokensAsync(stored.User, ct); // Access + Refresh جديد
}''',
 exercise="تتبع دورة جلسة في المنصة: سجل دخول، استنى انتهاء الـ Access أو احذفه من الذاكرة، ولاحظ التجديد التلقائي في تبويب Network.",
 tags=["jwt", "refresh-token", "sessions"]),

dict(track="security", slug="owasp-top", title="OWASP عمليًا: الثغرات اللي هتقابلك فعلًا وحلولها", level="متوسط", minutes=24,
 summary="Injection وXSS وCSRF وIDOR وBroken Access Control بأمثلة وحلول مباشرة.",
 body=[
  "أشهر الثغرات عمليًا: Injection وحله Parameters، وXSS وحله عدم حقن HTML غير موثوق والاعتماد على ترميز Angular التلقائي وتجنب bypassSecurityTrustHtml، وCSRF بيظهر لما تعتمد على Cookies وحله SameSite وAnti-Forgery Tokens للعمليات الحساسة، وIDOR/Broken Access Control وحله فحص الصلاحية والملكية في الباك على كل سجل، وتسريب بيانات زائدة في الـ DTOs وحله إرجاع الحقول المطلوبة بس.",
  "قواعد عامة تحميك من أغلب القائمة: متثقش في أي مدخل من العميل وتحقق منه في الباك، أقل صلاحيات لكل حساب وخدمة، رسائل خطأ عامة بلا تفاصيل داخلية، تحديث المكتبات دوريًا، وRate Limiting على Login والعمليات الحساسة ضد التخمين. تقارير اختبار الاختراق الحقيقية، زي اللي شفناه في SmartIN، أغلب بنودها بتدور حوالين النقاط دي بالضبط: Endpoints بلا Authorization وأسرار مكشوفة وثقة زائدة في العميل."],
 points=["Parameters ضد Injection، ترميز ضد XSS", "SameSite + Anti-Forgery ضد CSRF مع Cookies", "فحص ملكية كل سجل ضد IDOR", "DTOs بالحقول المطلوبة بس، بلا تسريب"],
 code_title="فحص ملكية يمنع IDOR",
 code=r'''[Authorize]
[HttpPut("progress/{lessonId}")]
public async Task<IActionResult> Complete(int lessonId, CancellationToken ct)
{
    // UserId من التوكن نفسه، مش من جسم الطلب
    var userId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
    await progress.CompleteAsync(userId, lessonId, ct);
    return NoContent();
}''',
 exercise="راجع Endpoints مشروعك: أي واحد بياخد UserId من الطلب بدل التوكن؟ وأي واحد بلا Authorize وهو بيعدل بيانات؟ صلحهم.",
 tags=["owasp", "xss", "idor"]),

dict(track="security", slug="frontend-security", title="سيكيورتي الفرونت إند: اللي تقدر تحميه واللي لا", level="متوسط", minutes=16,
 summary="لا أسرار في الفرونت، CSP وSecurity Headers، والتعامل الآمن مع الروابط والمحتوى.",
 body=[
  "أي حاجة وصلت للمتصفح أو الموبايل تعتبر منشورة: مفاتيح API السرية وقواعد الصلاحيات الحقيقية مكانها الباك إند. دور الفرونت: ميخزنش توكنات طويلة في localStorage، ميحقنش HTML من مصادر غير موثوقة، يتحقق من الروابط الخارجية قبل فتحها، ويعرض رسائل خطأ آمنة. والـ Guard وإخفاء الأزرار تجربة استخدام، والحماية الفعلية في الباك.",
  "Security Headers بتضيف طبقة قوية: Content-Security-Policy بيحدد مصادر السكربتات المسموحة فيقلل أثر XSS، وX-Content-Type-Options وReferrer-Policy وFrame-Options ضد التضمين الخادع، وHSTS بيجبر HTTPS. المنصة دي بتضيف الهيدرز دي من الباك إند بـ Middleware، وCORS مقيد بنطاقات الفرونت المعروفة بس مع AllowCredentials للكوكيز."],
 points=["لا أسرار في كود الفرونت أبدًا", "توكن طويل في HttpOnly Cookie مش localStorage", "CSP وHSTS وSecurity Headers من السيرفر", "CORS بنطاقات محددة، مش نجمة مع Credentials"],
 code_title="Security Headers بـ Middleware",
 code=r'''app.Use(async (ctx, next) =>
{
    var h = ctx.Response.Headers;
    h["X-Content-Type-Options"] = "nosniff";
    h["X-Frame-Options"] = "DENY";
    h["Referrer-Policy"] = "strict-origin-when-cross-origin";
    h["Content-Security-Policy"] = "default-src 'self'";
    await next();
});''',
 exercise="افحص موقعك بأداة فحص هيدرز، وضيف الناقص، واتأكد إن CORS مش مفتوح بنجمة مع AllowCredentials.",
 tags=["frontend", "csp", "headers"]),

dict(track="security", slug="security-checklist", title="Checklist السيكيورتي قبل أي Deploy", level="متقدم", minutes=14,
 summary="قائمة فحص عملية للباك والفرونت والداتابيز والنشر، امش عليها بند بند.",
 body=[
  "قبل النشر راجع: كل Endpoint حساس عليه Authorize وفحص ملكية، كلمات السر BCrypt والتوكنات قصيرة ودوّارة، المدخلات متحقق منها في الباك والاستعلامات بـ Parameters، الأسرار بره الكود في Secrets واتبدلت لو اتسربت يومًا، Rate Limiting على Login، رسائل خطأ عامة وLogging بلا أسرار، وHTTPS وSecurity Headers وCORS مقيد.",
  "وعلى مستوى التشغيل: حساب داتابيز أقل صلاحيات، نسخ احتياطي مجرّب الاستعادة، تحديثات مكتبات دورية وفحص ثغراتها، نسخة Release بلا أدوات Debug ولا Swagger مكشوف للعامة في Production، وخطة استجابة لو حصل اختراق: إبطال جلسات، تدوير أسرار، ومراجعة لوجات. السيكيورتي مش خطوة أخيرة، هي عادة في كل قرار تصميم."],
 points=["Authorize وملكية على كل Endpoint حساس", "أسرار بره الكود وتدوير عند أي تسريب", "Rate Limit وHTTPS وهيدرز وCORS مقيد", "Swagger وDebug مقفولين في Production"],
 code_title="Rate Limiting على تسجيل الدخول ضد التخمين",
 code=r'''builder.Services.AddRateLimiter(options =>
{
    options.AddFixedWindowLimiter("auth", o =>
    {
        o.PermitLimit = 10;
        o.Window = TimeSpan.FromMinutes(1);
    });
});
// على Controller الدخول: [EnableRateLimiting("auth")]''',
 exercise="امش على الـ Checklist دي على مشروعك الحالي واكتب البنود الناقصة مرتبة بالأخطر، وابدأ بإصلاح أول ثلاثة.",
 tags=["checklist", "deployment", "security"]),
]

# ---------------------------------------------------------------- AI tools
AI_TOOLS = [
 dict(name="Claude", category="مساعد محادثة وكود", best_for="شرح عميق، تصميم حلول، مراجعة كود طويل، وكتابة كود نظيف بسياق كبير",
      how="اديله سياق المشروع والقيود، اطلب خطة قبل التنفيذ، وخليه ينتقد الحل ويقترح بدائل بمفاضلات.",
      prompt="راجع الكود ده من ناحية السيكيورتي والأداء، ورتب المشاكل بالأخطر مع إصلاح كل واحدة.",
      caution="اتحقق من أي API أو مكتبة يقترحها، وراجع الكود قبل الاعتماد."),
 dict(name="ChatGPT", category="مساعد محادثة عام", best_for="شرح سريع، توليد أمثلة، تحليل بيانات، ومساعدة في الكتابة والتوثيق",
      how="حدد دور النموذج ومستوى الشرح، واطلب أمثلة عملية وحالات اختبار مع أي كود.",
      prompt="اشرح الفرق بين Singleton وScoped بمثال عملي وغلطة شائعة لكل واحد.",
      caution="ممكن يهلوس في تفاصيل حديثة، اتحقق من المصادر الرسمية."),
 dict(name="GitHub Copilot", category="مساعد جوه المحرر", best_for="إكمال كود أثناء الكتابة، Tests، وكود نمطي متكرر في سياق مشروعك",
      how="اكتب تعليق واضح أو توقيع دالة وسيبه يقترح، واستخدم الشات لشرح وتعديل ملفات محددة.",
      prompt="اكتب Unit Tests للدالة دي تغطي الحالات الطبيعية والحافة والخطأ.",
      caution="راجع الاقتراحات، ممكن يكرر نمط غلط موجود في المشروع."),
 dict(name="Cursor", category="محرر مدعوم بـ AI", best_for="تعديلات متعددة الملفات، Refactoring، وفهم مشروع كبير بسرعة",
      how="حدد الملفات ذات الصلة في السياق، اطلب تغييرات صغيرة، وراجع الـ Diff قبل القبول.",
      prompt="ضيف Pagination وبحث لصفحة الدروس بنفس نمط صفحة المنتجات الموجودة.",
      caution="اعمل Commit قبل تعديلات كبيرة عشان التراجع يبقى سهل."),
 dict(name="Gemini", category="مساعد محادثة وبحث", best_for="بحث ومقارنة أدوات، شرح بوسائط متعددة، وتكامل مع خدمات Google",
      how="استخدمه للمقارنات والبحث الحديث، واطلب مصادر وروابط للتحقق.",
      prompt="قارن بين Redis وMemoryCache لتطبيق .NET على سيرفرين، مع توصية وسببها.",
      caution="اتحقق من الروابط والأرقام قبل ما تبني عليها قرار."),
 dict(name="v0 / Lovable", category="توليد واجهات", best_for="نماذج واجهات سريعة وأفكار تصميم أولية قبل التنفيذ الحقيقي",
      how="اوصف الشاشة والمكونات والألوان، وخد الناتج كنقطة بداية تعيد بناءها بنمط مشروعك.",
      prompt="صفحة دروس تعليمية عربية RTL ببطاقات مسارات وبحث وفلاتر، تصميم داكن حديث.",
      caution="الناتج نموذج أولي، مش كود Production جاهز بلا مراجعة."),
 dict(name="Perplexity", category="بحث بالمصادر", best_for="إجابات سريعة موثقة بمصادر عن مكتبات وأخطاء وتحديثات",
      how="اسأل سؤالًا محددًا وافتح المصادر الأصلية للتحقق قبل التطبيق.",
      prompt="ما أحدث تغييرات Angular Signals في آخر إصدار؟ مع روابط رسمية.",
      caution="المصادر ممكن تكون قديمة، راجع تاريخ كل مصدر."),
 dict(name="OpenAI / Anthropic API", category="دمج AI في تطبيقك", best_for="مساعد ذكي، تلخيص، تصنيف، وبحث دلالي جوه منتجك",
      how="المفتاح في الباك إند فقط، مع Rate Limit وسقف تكلفة ومراقبة Tokens وStreaming للردود الطويلة.",
      prompt="نظام: أنت مساعد تعليمي. أجب من المحتوى المرفق فقط واذكر الدرس المصدر.",
      caution="تحقق من شكل المخرجات، النموذج ممكن يهلوس."),
 dict(name="Whisper", category="تحويل صوت لنص", best_for="تفريغ محاضرات واجتماعات وتحويلها لملخصات قابلة للبحث",
      how="فرّغ الصوت ثم مرر النص لنموذج لغوي للتلخيص واستخراج المهام.",
      prompt="لخص الاجتماع ده في قرارات ومهام بأصحابها ومواعيدها.",
      caution="راجع الأسماء والأرقام في التفريغ قبل الاعتماد."),
 dict(name="Midjourney / DALL·E", category="توليد صور", best_for="صور توضيحية وأفكار بصرية للواجهات والمحتوى",
      how="اوصف الأسلوب والألوان والتكوين بدقة، وولّد بدائل واختار وعدّل.",
      prompt="رسمة مسطحة حديثة لمطور أمام شاشات كود، ألوان بنفسجية وزرقاء، بلا نص.",
      caution="راجع حقوق الاستخدام التجاري لكل أداة."),
]

# ---------------------------------------------------------------- Interview
# topic: dotnet/angular/ionic/sql/ai/security, level: Junior/Mid/Senior
QUESTIONS = [
 # .NET
 dict(topic="dotnet", level="Junior", q="إيه الفرق بين Class وInterface وإمتى تستخدم كل واحد؟",
  a="الـ Class تنفيذ فعلي فيه حالة وسلوك، والـ Interface عقد بيحدد إيه اللي التنفيذ يقدمه من غير ما يقول إزاي. تستخدم Interface لما عايز تبدل التنفيذ أو تختبره بـ Mock أو تفصل طبقات، وClass لما عندك تنفيذ واحد واضح. في Clean Architecture الـ Application تعرّف Interfaces والـ Infrastructure تنفذها.",
  tip="اذكر مثال من مشروعك: ILessonRepository وتنفيذه بـ EF Core."),
 dict(topic="dotnet", level="Junior", q="يعني إيه async/await وليه مهم في Web API؟",
  a="الـ async بيحرر الـ Thread أثناء انتظار عمليات I/O زي الداتابيز والشبكة، فالسيرفر يخدم طلبات أكتر بنفس الموارد. هو مش بيخلي العملية نفسها أسرع. لازم السلسلة كلها تبقى async مع CancellationToken، وتجنب .Result و.Wait() لأنهم ممكن يجمدوا الـ Thread ويعملوا Deadlock.",
  tip="فرّق بين سرعة العملية الواحدة وعدد الطلبات المتزامنة."),
 dict(topic="dotnet", level="Junior", q="إيه الفرق بين Value Type وReference Type في C#؟",
  a="الـ Value Type زي int وstruct بيخزن القيمة نفسها وبيتنسخ عند الإسناد، والـ Reference Type زي class وstring بيخزن مرجع للكائن في الـ Heap فالإسناد بينسخ المرجع وبيشارك نفس الكائن. string حالة خاصة: Reference لكنه Immutable فأي تعديل بيخلق نسخة جديدة.",
  tip="مثال عملي على تعديل كائن من مرجعين يوضح الفكرة."),
 dict(topic="dotnet", level="Mid", q="اشرح Lifetimes الـ Dependency Injection وغلطة Captive Dependency.",
  a="Singleton نسخة واحدة طول عمر التطبيق، Scoped نسخة لكل Request، Transient نسخة جديدة كل طلب. الـ DbContext لازم Scoped. Captive Dependency لما Singleton يمسك Scoped فيعيش بعده ويشارك حالة بين مستخدمين أو يضرب ObjectDisposed. القاعدة: الخدمة عمرها قد أقصر اعتمادياتها.",
  tip="اذكر إن الـ Cache Singleton آمن لأنه Thread-Safe وعديم حالة مستخدم."),
 dict(topic="dotnet", level="Mid", q="إزاي تتعامل مع N+1 Problem في EF Core؟",
  a="بتظهر لما تجيب قائمة وبعدين لكل عنصر Query منفصلة لعلاقة. الحل Include للعلاقات المطلوبة أو الأفضل Select Projection بيجيب الأعمدة اللازمة في Query واحدة، مع AsNoTracking للقراءة. باكتشفها من EF Logging وعدّ الـ Queries لصفحة واحدة.",
  tip="اذكر إنك بتتحقق باللوجات مش بالتخمين."),
 dict(topic="dotnet", level="Senior", q="إمتى تطبق Clean Architecture وإمتى تبقى Over-Engineering؟",
  a="تطبقها لما المشروع هيعيش ويكبر وفريق هيشتغل عليه ومنطق البيزنس معقد أو قابل للتغيير، لأنها بتعزل البيزنس عن الداتابيز والويب وتسهل التيست وتبديل البنية التحتية. لمشروع صغير أو نموذج أولي سريع، طبقات كتير بتبطئ وتزود ملفات بلا عائد، وساعتها هيكل أبسط أنضف. القرار حسب عمر المشروع وتعقيده مش حسب الموضة.",
  tip="المقابل بيقيس حكمك الهندسي، اذكر تكلفة وعائد كل اختيار."),
 dict(topic="dotnet", level="Senior", q="API بطيئة تحت الضغط، هتشخص وتصلح إزاي بالترتيب؟",
  a="أبدأ بقياس: Logs وMetrics وTracing أعرف أبطأ Endpoints والزمن رايح فين، داتابيز ولا كود ولا شبكة. أراجع الـ Queries والخطط والفهارس، ثم الكاش للمحتوى المتكرر، ثم تقليل البيانات المرجعة وPagination، ثم فحص Blocking calls وThread Pool، وأخيرًا التوسع الأفقي وRedis لو أكتر من سيرفر. كل خطوة بقياس قبل وبعد.",
  tip="رتب من الأرخص للأغلى واذكر أدوات قياس حقيقية."),
 # Angular
 dict(topic="angular", level="Junior", q="إيه الفرق بين Component وService في Angular؟",
  a="الـ Component مسؤول عن العرض والتفاعل في جزء من الواجهة، والـ Service مسؤول عن منطق وبيانات مشتركة زي نداء API أو حالة عامة. فصلهم بيخلي الـ Component خفيف وقابل لإعادة الاستخدام والـ Service قابل للاختبار والمشاركة بين صفحات.",
  tip="مثال: LessonService بيجلب البيانات وLessonsPage بيعرضها."),
 dict(topic="angular", level="Junior", q="يعني إيه Data Binding وأنواعه؟",
  a="ربط بيانات الـ Component بالواجهة: Interpolation لعرض قيمة، Property Binding لتمرير قيمة لخاصية عنصر، Event Binding لسماع حدث زي click، وTwo-Way Binding للربط في الاتجاهين وغالبًا مع الفورمات. فهم الاتجاه بيمنع أخطاء كتير في تحديث الواجهة.",
  tip="اذكر مثال لكل نوع بسرعة."),
 dict(topic="angular", level="Junior", q="إيه فايدة track في @for؟",
  a="بتدي كل عنصر هوية ثابتة بمفتاح زي Id، فـ Angular يعيد استخدام عناصر DOM اللي متغيرتش بدل ما يدمر ويبني القائمة كلها عند أي تحديث. من غيرها الأداء بيقع والقوائم الكبيرة ممكن تجمد الصفحة خصوصًا مع إعادة بناء Arrays كل دورة.",
  tip="اربطها بتجربة قائمة كبيرة بطيئة وحلها."),
 dict(topic="angular", level="Mid", q="Signals مقابل RxJS: تستخدم كل واحد إمتى؟",
  a="Signals للحالة المحلية والقيم المشتقة بـ computed، بسيطة ومتزامنة وAngular بيحدث المتأثر بس. RxJS للتدفقات الزمنية: HTTP وأحداث وبحث بـ debounce وswitchMap وWebSocket. الخلط الصح: HTTP بـ Observable والنتيجة تخزن في Signal للعرض.",
  tip="اذكر switchMap في البحث كمثال RxJS لا يعوضه Signal."),
 dict(topic="angular", level="Mid", q="إزاي تدير التوكن وتجديد الجلسة في Angular بأمان؟",
  a="Access Token قصير في الذاكرة، Refresh في HttpOnly Cookie، وInterceptor يضيف الهيدر ويتعامل مع 401 بتجديد مرة واحدة وإعادة الطلب الأصلي، والطلبات المتوازية تستنى نفس التجديد. مفيش توكن طويل في localStorage، والـ Guard للتجربة والحماية الحقيقية في الباك.",
  tip="اذكر سباق التجديدات المتوازية وحله."),
 dict(topic="angular", level="Senior", q="تطبيق Angular بقى بطيء، خطتك للتحسين؟",
  a="أقيس الأول: حجم الـ Bundle وLazy Loading للمسارات، ثم Change Detection وOnPush وSignals وتقليل إعادة البناء، track للقوائم، صور مضغوطة وVirtual Scroll للقوائم الطويلة، وتقليل طلبات الشبكة بالكاش والـ Pagination. كل تحسين بقياس قبل وبعد بأدوات المتصفح وLighthouse.",
  tip="رتب حسب الأثر واذكر قياسات حقيقية."),
 dict(topic="angular", level="Senior", q="إزاي تنظم مشروع Angular كبير لفريق؟",
  a="تقسيم حسب Features لا حسب أنواع ملفات، كل Feature بمساراتها وخدماتها كسولة التحميل، Shared للمكونات المشتركة فعلًا، Core للخدمات العالمية والInterceptors، قواعد تسمية وLint ومراجعة كود، وحدود واضحة تمنع اعتماد دائري بين الأقسام.",
  tip="اذكر إن التنظيم بيخدم التغيير الآمن لا الشكل."),
 # Ionic
 dict(topic="ionic", level="Junior", q="إيه الفرق بين Ionic وCapacitor؟",
  a="Ionic مكتبة واجهات ومكونات موبايل بتقنيات الويب، وCapacitor هو الجسر الأصلي اللي بيغلف تطبيق الويب في تطبيق موبايل ويدي وصول لخصائص الجهاز عبر Plugins زي الكاميرا والتخزين والإشعارات.",
  tip="مثال Plugin واحد بيوضح دور Capacitor."),
 dict(topic="ionic", level="Junior", q="خطوات بناء APK من مشروع Ionic؟",
  a="تثبيت الحزم، ng build لبناء الويب، npx cap sync android لنقل الويب والمزامنة، ثم البناء من Android Studio أو Gradle. للتجربة APK وللنشر على Google Play بنبني AAB موقّع. نسيان cap sync أشهر سبب لعدم ظهور التعديلات.",
  tip="اذكر الفرق بين APK وAAB."),
 dict(topic="ionic", level="Mid", q="ليه بيانات الصفحة مش بتتحدث لما ترجع لها في Ionic؟",
  a="لأن Ionic بيحتفظ بالصفحات في Stack فـ ngOnInit بيشتغل مرة واحدة. تحديث البيانات مكانه ionViewWillEnter اللي بيشتغل كل ظهور. وتمرر Id في المسار وتجلب البيانات في الصفحة بدل تمرير كائنات في الذاكرة.",
  tip="دي غلطة واقعية، احكيها كتجربة."),
 dict(topic="ionic", level="Mid", q="إزاي تخزن توكن الجلسة بأمان على الموبايل؟",
  a="في Secure Storage المدعوم بـ Android Keystore وiOS Keychain، مش localStorage. والأسرار الحقيقية في الباك إند أصلًا لأن أي حاجة في التطبيق قابلة للاستخراج. مع HTTPS فقط وإعدادات Capacitor بلا cleartext.",
  tip="اربطها بتقارير اختبار اختراق حقيقية."),
 dict(topic="ionic", level="Senior", q="تطبيق Ionic بيفتح على شاشة سودا، هتشخص إزاي؟",
  a="أعيد الإنتاج في المتصفح وأقرأ أخطاء الكونسول أولًا بدل التخمين. أشهر الأسباب: Getter في Template بيبني Arrays كل دورة فيجمد الصفحة، وأيقونات غير مسجلة بـ addIcons ترجع 404. الحل computed أو Property مخزنة مع track وتسجيل الأيقونات، ورسالة خطأ ظاهرة في index.html، واختبار البناء النهائي قبل التسليم.",
  tip="أظهر منهج تشخيص لا قائمة تخمينات."),
 dict(topic="ionic", level="Senior", q="إمتى تختار Ionic وإمتى Native أو Flutter؟",
  a="Ionic ممتاز لما الفريق يعرف Angular والتطبيق أعمال أو محتوى أو شات وسرعة التطوير مهمة. Native أو Flutter أفضل لرسوميات ثقيلة وأداء قصوى وخصائص جهاز عميقة. القرار حسب الفريق وطبيعة التطبيق وميزانية الصيانة، لا حسب الحماس.",
  tip="اذكر تكلفة الصيانة طويلة المدى."),
 # SQL
 dict(topic="sql", level="Junior", q="الفرق بين INNER JOIN وLEFT JOIN؟",
  a="INNER بيجيب المتطابق في الجدولين بس، LEFT بيجيب كل صفوف الجدول الشمال حتى بلا مقابل ويملى أعمدة اليمين NULL. مثال: كل المسارات بعدد دروسها حتى لو مسار فاضي يبقى LEFT JOIN مع COUNT لعمود الدرس.",
  tip="مثال عملي واحد يكفي."),
 dict(topic="sql", level="Junior", q="الفرق بين WHERE وHAVING؟",
  a="WHERE بيفلتر الصفوف قبل التجميع ويستخدم الفهارس، HAVING بيفلتر المجموعات بعد GROUP BY على نتائج تجميع زي COUNT أكبر من قيمة. فلترة عمود عادي مكانها WHERE دايمًا لأداء أفضل.",
  tip="اذكر ترتيب التنفيذ المنطقي للاستعلام."),
 dict(topic="sql", level="Junior", q="يعني إيه Primary Key وForeign Key؟",
  a="الـ Primary Key معرف فريد لكل صف ومبيتكررش ومش NULL، والـ Foreign Key بيربط صف بصف في جدول تاني وبيمنع علاقات يتيمة زي درس بمسار غير موجود. القيود في الداتابيز خط دفاع أخير عن سلامة البيانات.",
  tip="اربطها بعلاقة Tracks وLessons."),
 dict(topic="sql", level="Mid", q="إمتى تضيف Index وإيه تكلفته؟",
  a="لأعمدة بتتفلتر وترتب وتربط كتير في استعلامات متكررة بطيئة، بعد تأكيد من Execution Plan وLogical Reads. التكلفة مساحة وبطء كتابة لأن كل إدخال وتحديث بيحدث الفهارس. فهرس مركب بترتيب أعمدة مدروس وINCLUDE لأعمدة القراءة ممكن يخدم استعلام كامل.",
  tip="اذكر قياس قبل وبعد لا إضافة عمياء."),
 dict(topic="sql", level="Mid", q="إزاي تمنع SQL Injection؟",
  a="بـ Parameters دايمًا: القيمة منفصلة عن جملة SQL فمتتفسرش ككود. EF Core LINQ بيعمل ده تلقائيًا، والخطر في بناء SQL بلصق نصوص أو FromSqlRaw غير مُعامَل. مع حساب داتابيز أقل صلاحيات كطبقة إضافية.",
  tip="اذكر إن التنقية اليدوية مش حل."),
 dict(topic="sql", level="Senior", q="Query كانت سريعة وبقت بطيئة مع نمو البيانات، خطتك؟",
  a="أراجع الخطة الفعلية والـ Logical Reads، أدور على Scans على جداول كبيرة وفرق تقدير الصفوف، أراجع الفهارس والإحصائيات، وأقلل الأعمدة والصفوف المرجعة وPagination، وأفكر في كاش أو إعادة تصميم لو النمط تغير. كل تغيير بقياس ومتابعة بعد النشر.",
  tip="اذكر Parameter Sniffing كاحتمال متقدم."),
 dict(topic="sql", level="Senior", q="إزاي تتعامل مع تحديثات متزامنة وDeadlocks؟",
  a="Transactions قصيرة وترتيب وصول ثابت للموارد يقلل Deadlocks، وإعادة محاولة عند حدوثه. لمنع Lost Update أستخدم Optimistic Concurrency بـ RowVersion وأرجع 409 عند التعارض. وأختار مستوى عزل يناسب الحالة بدل الأقوى دايمًا لأنه بيكلف أداء.",
  tip="فرّق بين منع التعارض وكشفه."),
 # AI
 dict(topic="ai", level="Junior", q="إزاي تستخدم AI في شغلك اليومي كمطور؟",
  a="للشرح والتخطيط قبل التنفيذ، توليد كود نمطي وTests، مراجعة كود واكتشاف ثغرات، وتلخيص توثيق. بشرط فهم واختبار أي مخرجات، وعدم وضع أسرار أو بيانات عملاء في أدوات خارجية.",
  tip="اذكر مثال مهمة وفرت وقتًا فعلًا."),
 dict(topic="ai", level="Junior", q="إيه مكونات Prompt قوي لطلب كود؟",
  a="سياق المشروع ونسخه، المطلوب بدقة، قيود زي بلا مكتبات إضافية ومعالجة أخطاء، شكل المخرجات، ومثال على نمط المشروع. وطلب خطة قبل الكود في المهام الكبيرة وانتقاد الحل وحالات الحافة.",
  tip="اعرض قالبًا مختصرًا من ذاكرتك."),
 dict(topic="ai", level="Mid", q="إزاي تدمج AI API في تطبيق بأمان وتحكم في التكلفة؟",
  a="المفتاح في الباك إند فقط والفرونت ينادي Endpoint عندي، مع Authentication وRate Limit لكل مستخدم وسقف إنفاق ومراقبة Tokens وTimeout وFallback. Streaming للردود الطويلة، وتحقق من شكل المخرجات لأن النموذج ممكن يهلوس.",
  tip="اذكر إن حدود الاستخدام جزء من التصميم لا إضافة لاحقة."),
 dict(topic="ai", level="Mid", q="يعني إيه RAG وإمتى تحتاجه؟",
  a="استرجاع أجزاء ذات صلة من بياناتك عبر Embeddings وبحث دلالي ثم إجابة النموذج منها مع مصادر. تحتاجه لما الإجابة لازم تبقى من مستنداتك المحدثة، مع تقييد الاسترجاع بصلاحيات المستخدم. بديله Fine-Tuning أغلى وأبطأ تحديثًا وغالبًا غير لازم للإجابة من بيانات.",
  tip="فرّق بين معرفة النموذج وبياناتك الخاصة."),
 dict(topic="ai", level="Senior", q="إزاي تقيم جودة ميزة AI قبل إطلاقها؟",
  a="مجموعة أسئلة اختبار ممثلة بإجابات مرجعية، قياس دقة واتساق وزمن وتكلفة، اختبار حالات حافة ومدخلات خبيثة Prompt Injection، ومراقبة بعد الإطلاق وملاحظات مستخدمين. وحدود واضحة: لا قرارات مالية أو أمنية بمخرجات غير متحقق منها.",
  tip="اذكر Prompt Injection كخطر أمني حقيقي."),
 dict(topic="ai", level="Senior", q="مخاطر Agents اللي بتنفذ أفعال وإزاي تحدها؟",
  a="ممكن تنفذ فعل غلط بثقة أو تتعرض لحقن تعليمات من محتوى خارجي. الحدود: أدوات أقل صلاحيات، موافقة بشرية قبل أفعال لا رجعة فيها، سجل خطوات كامل، حد أقصى للخطوات والتكلفة، وبيئة اختبار قبل الإنتاج.",
  tip="ابدأ بأفعال قابلة للتراجع فقط."),
 # Security
 dict(topic="security", level="Junior", q="الفرق بين Authentication وAuthorization؟",
  a="الأولى تثبت مين انت بتسجيل الدخول، والتانية تحدد مسموح لك بإيه حسب دورك وملكيتك للسجل. مستخدم مسجل مش معناه يقدر يعمل كل حاجة، وكل Endpoint حساس لازم يفحص الاتنين في الباك.",
  tip="مثال Admin مقابل Student."),
 dict(topic="security", level="Junior", q="إزاي تخزن كلمات السر؟",
  a="بـ Hash بطيء مخصص زي BCrypt أو Argon2 مع ملح تلقائي لكل كلمة سر، أبدًا نص صريح أو MD5 وSHA256 لوحدهم لأنهم سريعين وقابلين للتخمين الجماعي. وعند تسريب الداتابيز كلمات السر متبقاش جاهزة للاستخدام.",
  tip="اذكر إن التشفير القابل للفك غلط هنا."),
 dict(topic="security", level="Mid", q="صمم جلسة آمنة بـ JWT وRefresh Token.",
  a="Access قصير 15 دقيقة في ذاكرة الفرونت، Refresh طويل دوّار في HttpOnly Secure Cookie ويتخزن Hashه في الداتابيز، كل تجديد يلغي القديم وإعادة استخدام ملغي تلغي كل الجلسات. تسجيل الخروج وتغيير كلمة السر يبطلان الـ Refresh، وRate Limit على الدخول.",
  tip="اذكر كشف سرقة التوكن بالـ Rotation."),
 dict(topic="security", level="Mid", q="يعني إيه IDOR وإزاي تمنعه؟",
  a="إن مستخدم يوصل لسجل غيره بتغيير Id في الطلب لأن الباك مفحصش الملكية. المنع: UserId من التوكن لا من الطلب، وفحص صلاحية وملكية كل سجل في الباك، واختبار بطلب سجل مستخدم آخر وتوقع رفض.",
  tip="دي من أشهر بنود تقارير اختبار الاختراق."),
 dict(topic="security", level="Senior", q="راجع أمان تطبيق قبل إطلاقه، هتبدأ بإيه؟",
  a="بخريطة سطح الهجوم: Endpoints وصلاحياتها وملكية السجلات، الأسرار وتدويرها، المدخلات والحقن، الجلسات والتوكنات، Rate Limiting، الهيدرز وCORS، صلاحيات الداتابيز والنسخ الاحتياطي، وتحديث المكتبات. أرتب بالإخطر والأسهل استغلالًا وأصلح وأعيد الاختبار.",
  tip="اذكر OWASP كإطار لا كقائمة حفظ."),
 dict(topic="security", level="Senior", q="حصل تسريب قاعدة بيانات، خطوات الاستجابة؟",
  a="احتواء فوري: إيقاف مصدر التسريب وإبطال الجلسات وتدوير كل الأسرار والمفاتيح، تقييم ما تسرب ونطاقه، إصلاح الثغرة الجذرية، إخطار المتأثرين والجهات حسب الالتزامات، ومراجعة لوجات وخطوات منع تكرار. كلمات السر بـ BCrypt والتوكنات Hash بتقلل الضرر من البداية.",
  tip="رتب: احتواء، تقييم، إصلاح، إخطار، تعلم."),
]
