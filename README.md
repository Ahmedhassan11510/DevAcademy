# 🎓 DevAcademy — منصة المطور الشاملة

ويب سايت تعليمي عربي (RTL) بيشرح **.NET وAngular وIonic وSQL Server والذكاء الاصطناعي والسيكيورتي**،
بأمثلة عملية وتمرين بعد كل درس، وقسم لأدوات AI، وأسئلة انترفيو مرتبة حسب مستوى الخبرة (Junior / Mid / Senior).

- **الفرونت إند:** Angular 17 (Standalone Components + Signals + RxJS + Reactive Forms + Interceptors + Guards + Lazy Loading)
- **الباك إند:** .NET 8 Web API بـ **Clean Architecture** (Domain / Application / Infrastructure / API)
- **الداتابيز:** EF Core 8 + SQL Server (مع Migration جاهزة) — أو InMemory للتجربة السريعة بلا SQL Server
- **المفاهيم المطبقة فعليًا في الكود:** SOLID، OOP، Dependency Injection وLifetimes، Repository + Unit of Work،
  MemoryCache بنمط Cache-Aside مع إبطال عند التعديل، JWT + Refresh Token Rotation + Roles/Policies،
  Rate Limiting، Security Headers، Global Error Handling بـ ProblemDetails، Swagger، Health Checks

## المحتوى

| القسم | العدد |
|---|---|
| مسارات تعليمية | 11 (الأساسيات من الصفر، .NET، Angular، Ionic، SQL، AI، المعمارية والاختبارات، Security، الخوارزميات وتصميم الأنظمة، النشر والـ DevOps، مشاريع تطبيقية كاملة) — كل مسار متقسم مواضيع/أقسام مرتبة تعليميًا |
| دروس عملية | 95 درسًا بمستويات Fresh ← Junior ← Mid ← Senior ← Lead (شرح من الأساسيات + شرح مفصّل لكل نقطة: يعني إيه وليه وإمتى + مثال + غلطة شائعة + جدول مقارنات + كود + تمرين) |
| أسئلة انترفيو | 186 سؤالًا من Fresh لمدير المشروع (إجابة نموذجية + شرح مفصّل + مثال + أسئلة متابعة) |
| أدوات AI | 10 أدوات (الأهمية + طريقة الاستخدام + مثال Prompt + تحذير) |
| مسارات تعلم حسب الهدف | 4 (Backend / Full-Stack / Mobile / تحضير انترفيو) بترتيب دروس عبر المسارات ونسبة تقدم |
| قاموس مصطلحات | 60 مصطلحًا مشروحًا ببساطة مع رابط لدرسه |
| كويزات وفلاش كاردز | اختبر نفسك بعد 36 درسًا أساسيًا، وفلاش كاردز لأسئلة الانترفيو |
| بحث عميق ومتطلبات | البحث يفتش في نص الدرس وشرحه المفصّل، وكل درس متقدم يوضح الدروس اللي قبله |

المحتوى مصدره `tools/content_data.py` (الدروس الأساسية) + `tools/details/*.json` (الشرح المفصّل لكل نقطة والمقارنات والدروس والأسئلة الإضافية)، ومنه يتولد Seed الباك إند والمحتوى الاحتياطي للفرونت و`content/content.json`. عند تحديث المحتوى، الباك إند بيزامن الداتابيز الموجودة عند الإقلاع من غير حذف تقدم المستخدمين:

```bash
python3 tools/generate_content.py
```

> الفرونت يعمل حتى لو الباك إند مش شغال، بمحتوى احتياطي مدمج. تسجيل الدخول والأدمن والتقدم المتزامن يحتاجون الباك إند.

## التشغيل

### 1) الباك إند

المتطلبات: .NET 8 SDK + SQL Server (أو استخدم InMemory للتجربة).

```bash
cd backend/src/DevAcademy.API
dotnet run
# API:     http://localhost:5080
# Swagger: http://localhost:5080/swagger
# Health:  http://localhost:5080/health
```

قبل أول تشغيل ضع سر JWT وحساب أدمن في `appsettings.Development.json` (غير موجودة في الريبو عمدًا حتى لا تتسرب أسرار)، أو عبر Environment Variables:

```bash
# مثال تطوير محلي فقط — لا تستخدم هذه القيم في Production
Jwt__Key="dev-only-secret-change-me-in-production-0123456789abcdef"
Seed__AdminEmail="admin@devacademy.local"
Seed__AdminPassword="Admin@12345"
```

عند أول تشغيل: يتم إنشاء الداتابيز (Migration)، وزرع المحتوى كاملًا، وإنشاء حساب الأدمن من الإعدادات إن وُجدت.

سلسلة الاتصال الافتراضية في `appsettings.json` (عدّلها حسب SQL Server عندك):

```
Server=localhost;Database=DevAcademyDb;Trusted_Connection=True;TrustServerCertificate=True
```

**تجربة سريعة بلا SQL Server** (بيانات مؤقتة تضيع عند الإيقاف):

```bash
# Windows PowerShell
$env:Database__Provider="InMemory"; dotnet run
# Linux/macOS
Database__Provider=InMemory dotnet run
```

**Migration جديدة بعد تعديل الـ Model:**

```bash
dotnet tool install --global dotnet-ef --version 8.0.8
dotnet ef migrations add اسم_التعديل --project ../DevAcademy.Infrastructure --startup-project .
```

يوجد أيضًا سكربت SQL جاهز في `docs/DevAcademyDb-create.sql`.

### 2) الفرونت إند

المتطلبات: Node.js 18+

```bash
cd frontend
npm install
npm start
# http://localhost:4200
```

عنوان الـ API في `frontend/src/environments/environment.ts`.

## المعمارية

```
backend/src/
├── DevAcademy.Domain/          Entities وقواعد أساسية — صفر Packages خارجية
├── DevAcademy.Application/     Services + Interfaces (عقود) + DTOs
├── DevAcademy.Infrastructure/  EF Core + Repositories + JWT + BCrypt + MemoryCache + Seed
└── DevAcademy.API/             Controllers رفيعة + Middleware + Program.cs

frontend/src/app/
├── core/     ApiService (مع محتوى احتياطي) + AuthService + Interceptor + ProgressService
├── pages/    Home / Track / Lesson / Interview / AiTools / Security / Search / Login / Register / Admin
└── shared/   مكونات مشتركة
```

قاعدة الاعتماد: كل طبقة تعتمد على اللي جواها فقط. تبديل SQL Server أو MemoryCache بـ Redis
يتم في Infrastructure من غير لمس منطق الشغل.

## أهم الـ Endpoints

| الطريقة | المسار | الوصف | الصلاحية |
|---|---|---|---|
| GET | `/api/tracks` | المسارات بعدد دروسها | عام |
| GET | `/api/lessons?track=dotnet&level=متوسط` | قائمة الدروس | عام |
| GET | `/api/lessons/{slug}` | تفاصيل درس | عام |
| GET | `/api/lessons/search?q=JWT` | بحث | عام |
| GET | `/api/interview?topic=sql&level=Senior` | أسئلة انترفيو | عام |
| GET | `/api/ai-tools` | أدوات AI | عام |
| GET | `/api/stats` | إحصائيات المنصة | عام |
| POST | `/api/auth/register` · `/login` · `/refresh` · `/logout` | الجلسة | عام + Rate Limit |
| GET | `/api/auth/me` | المستخدم الحالي | مسجل |
| GET/POST/DELETE | `/api/progress[/{lessonId}]` | تقدم التعلم | مسجل |
| POST/PUT/DELETE | `/api/admin/lessons[/{id}]` | إدارة الدروس | **Admin فقط** |

## السيكيورتي المطبقة

- **Access Token** JWT عمره 15 دقيقة في ذاكرة الفرونت فقط (لا localStorage)
- **Refresh Token** دوّار (Rotation) في **HttpOnly Cookie**، ويُخزن Hashه في الداتابيز؛ إعادة استخدام توكن ملغي تلغي كل جلسات المستخدم
- كلمات السر بـ **BCrypt**، والدور يحدده الباك إند دائمًا (التسجيل لا يقبل Role من العميل)
- **Policies** (`AdminOnly`) وفحص ملكية على كل سجل (منع IDOR) — الـ Guard في الفرونت للتجربة فقط
- Rate Limiting على الدخول، Security Headers، CORS مقيد بنطاقات الفرونت مع Credentials
- أخطاء ProblemDetails بلا تفاصيل داخلية، وLogging بلا أسرار
- استعلامات EF Core مُعامَلة (ضد SQL Injection)، وDTOs بالحقول المطلوبة فقط

## قبل النشر (Production)

1. ضع `Jwt:Key` قويًا (32+ حرفًا) وبيانات الأدمن في Secrets / Environment Variables، واحذف قيم التطوير
2. فعّل HTTPS، وقيّد `Cors:Origins` بنطاق الفرونت الحقيقي
3. Swagger يعمل في Development فقط تلقائيًا — اتركه كذلك
4. حساب داتابيز بأقل صلاحيات، ونسخ احتياطي مجرّب الاستعادة
5. أكثر من سيرفر؟ استبدل MemoryCache بـ Redis (العقد `ICacheService` جاهز)
6. غيّر كلمة سر الأدمن التجريبي أو احذف الحساب

## تعديل المحتوى

عدّل `tools/content_data.py` ثم شغّل `python3 tools/generate_content.py` — يتحدث Seed الباك إند
والمحتوى الاحتياطي للفرونت معًا. ملحوظة: الـ Seed يزرع عند أول تشغيل على داتابيز فارغة فقط؛
لإعادة الزرع احذف الداتابيز أو عدّل المحتوى من لوحة الأدمن.

## النشر (Publish)

### الفرونت على GitHub Pages (تلقائي)
ملف `.github/workflows/deploy-pages.yml` بيبني الفرونت وينشره على GitHub Pages مع كل Push على برانش المنصة.
فعّله مرة واحدة من الريبو: **Settings ← Pages ← Source: GitHub Actions**، والموقع هيبقى على:
`https://ahmedhassan11510.github.io/DevAcademy/`

> GitHub Pages استضافة ملفات ثابتة فقط، فالباك إند (.NET + SQL Server) ما بيشتغلش عليها.
> من غير باك، الموقع المنشور بيشتغل بالمحتوى الاحتياطي المدمج: تعلم وقراءة وكويزات وقاموس ومسارات،
> من غير تسجيل دخول أو لوحة أدمن أو مزامنة تقدم.

### الباك إند على استضافة حاويات
`backend/Dockerfile` جاهز لـ Render أو Railway أو Fly.io أو أي VPS. متغيرات البيئة المطلوبة:
`Jwt__Key`، و`ConnectionStrings__DefaultConnection` (SQL Server)، و`Cors__Origins__0=https://ahmedhassan11510.github.io`،
و`Seed__AdminEmail` / `Seed__AdminPassword` لإنشاء الأدمن أول مرة.
بعد النشر حط عنوان الباك في متغير الريبو `API_URL` (Settings ← Secrets and variables ← Actions ← Variables)
بقيمة زي `https://devacademy-api.onrender.com/api`، وشغّل الـ Workflow تاني عشان الفرونت يكلم الباك الحقيقي.

### الكل مرة واحدة بـ Docker Compose (محلي أو VPS)
```bash
cp .env.example .env   # واملأ الأسرار
docker compose up -d --build
```
الفرونت على `http://localhost:4200` والباك وSwagger على `http://localhost:5080/swagger`، مع SQL Server في حاوية وبياناته في Volume ثابت.
