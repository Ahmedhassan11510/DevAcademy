import { Component, inject, OnInit, signal } from '@angular/core';
import { ApiService } from '../core/api.service';
import { LessonListItem } from '../core/models';
import { LessonCardComponent } from '../shared/lesson-card';

@Component({
  selector: 'app-security',
  standalone: true,
  imports: [LessonCardComponent],
  template: `
    <section style="padding:38px 0 6px">
      <h1>⬣ سيكيورتي عالي: باك إند وفرونت إند</h1>
      <p class="section-sub">نفس النمط المطبق في المنصة دي: Access Token قصير في ذاكرة الفرونت،
        Refresh Token دوّار في HttpOnly Cookie، أدوار وPolicies في الباك، وفحص ملكية على كل سجل.</p>
    </section>

    <h2 class="section-title">🔐 دورة الجلسة الآمنة</h2>
    <div class="flow">
      <div class="step"><b>1) تسجيل الدخول</b><p>الباك يتحقق من كلمة السر بـ BCrypt ويرجع Access Token عمره 15 دقيقة + Refresh في HttpOnly Cookie.</p></div>
      <div class="step"><b>2) كل طلب</b><p>الفرونت يلزق التوكن بـ Interceptor، والباك يتحقق من التوقيع والدور والملكية على كل Endpoint.</p></div>
      <div class="step"><b>3) انتهاء الـ Access</b><p>الفرونت ينادي /auth/refresh، الباك يلغي القديم ويصدر جديدين (Rotation) من غير إزعاج المستخدم.</p></div>
      <div class="step"><b>4) كشف السرقة</b><p>إعادة استخدام Refresh ملغي تلغي كل جلسات المستخدم فورًا وتجبره على دخول جديد.</p></div>
    </div>

    <h2 class="section-title">✅ Checklist قبل أي Deploy</h2>
    <div class="grid">
      <div class="card"><h3>الباك إند</h3><p>Authorize وفحص ملكية على كل Endpoint حساس، Parameters ضد Injection، Validation في الباك، Rate Limit على الدخول، رسائل خطأ عامة، وأسرار بره الكود.</p></div>
      <div class="card"><h3>الفرونت إند</h3><p>لا أسرار في الكود، لا توكن طويل في localStorage، لا حقن HTML غير موثوق، Guard للتجربة فقط والحماية الحقيقية في الباك.</p></div>
      <div class="card"><h3>الداتابيز والنشر</h3><p>حساب أقل صلاحيات، Unique Constraints، نسخ احتياطي مجرّب الاستعادة، HTTPS وSecurity Headers وCORS مقيد، وSwagger مقفول في Production.</p></div>
    </div>

    <h2 class="section-title">📚 دروس مسار السيكيورتي</h2>
    <div class="grid">
      @for (lesson of lessons(); track lesson.id) {
        <app-lesson-card [lesson]="lesson" />
      }
    </div>
  `,
})
export class SecurityPage implements OnInit {
  private api = inject(ApiService);
  lessons = signal<LessonListItem[]>([]);

  ngOnInit(): void {
    this.api.getLessons('security').subscribe(l => this.lessons.set(l));
  }
}
