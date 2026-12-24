import { HttpClient } from '@angular/common/http';
import { Component, inject, OnInit, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { environment } from '../../environments/environment';
import { ApiService } from '../core/api.service';
import { LessonListItem, Track } from '../core/models';

/**
 * لوحة أدمن: إضافة وحذف دروس عبر API محمية بـ Policy AdminOnly في الباك.
 * الـ Guard هنا للتجربة فقط، ولو طالب نادى الـ API مباشرة هياخد 403.
 */
@Component({
  selector: 'app-admin',
  standalone: true,
  imports: [ReactiveFormsModule],
  template: `
    <section style="padding:38px 0 6px">
      <h1>🛠 لوحة الأدمن</h1>
      <p class="section-sub">إضافة درس جديد أو حذف درس. أي تعديل يبطل كاش الباك إند فورًا فيظهر المحتوى الجديد مباشرة.</p>
    </section>

    @if (message()) { <div class="form-ok">{{ message() }}</div> }
    @if (error()) { <div class="form-error">{{ error() }}</div> }

    <div class="card">
      <h3 style="margin-top:0">➕ درس جديد</h3>
      <form [formGroup]="form" (ngSubmit)="create()">
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:0 16px">
          <div>
            <label>المسار</label>
            <select formControlName="trackSlug">
              @for (t of tracks(); track t.slug) { <option [value]="t.slug">{{ t.name }}</option> }
            </select>
          </div>
          <div>
            <label>المستوى</label>
            <select formControlName="level">
              <option>مبتدئ</option><option>متوسط</option><option>متقدم</option>
            </select>
          </div>
          <div>
            <label>المدة (دقيقة)</label>
            <input type="number" formControlName="minutes" min="1" max="600">
          </div>
          <div>
            <label>الترتيب</label>
            <input type="number" formControlName="sortOrder" min="1">
          </div>
        </div>
        <label>عنوان الدرس</label>
        <input formControlName="title" placeholder="عنوان واضح ومحدد">
        <label>Slug (رابط الدرس، إنجليزي بلا مسافات)</label>
        <input formControlName="slug" placeholder="my-new-lesson" style="direction:ltr;text-align:left">
        <label>ملخص</label>
        <textarea formControlName="summary" rows="2"></textarea>
        <label>الشرح (افصل الفقرات بسطر فارغ)</label>
        <textarea formControlName="body" rows="6"></textarea>
        <label>أهم النقاط (نقطة في كل سطر)</label>
        <textarea formControlName="keyPoints" rows="4"></textarea>
        <label>عنوان المثال العملي</label>
        <input formControlName="codeTitle">
        <label>الكود</label>
        <textarea formControlName="code" rows="6" style="direction:ltr;text-align:left;font-family:Consolas,monospace"></textarea>
        <label>تمرين عملي</label>
        <textarea formControlName="exercise" rows="2"></textarea>
        <label>وسوم (مفصولة بفاصلة)</label>
        <input formControlName="tags" placeholder="jwt, security">
        <button class="btn" style="margin-top:18px" [disabled]="busy()">
          {{ busy() ? 'جاري الحفظ...' : 'نشر الدرس' }}
        </button>
      </form>
    </div>

    <h2 class="section-title">الدروس الحالية ({{ lessons().length }})</h2>
    <div class="card" style="overflow-x:auto">
      <table class="admin">
        <thead><tr><th>الدرس</th><th>المسار</th><th>المستوى</th><th></th></tr></thead>
        <tbody>
          @for (lesson of lessons(); track lesson.id) {
            <tr>
              <td>{{ lesson.title }}</td>
              <td>{{ lesson.trackSlug }}</td>
              <td>{{ lesson.level }}</td>
              <td><button class="btn small danger" (click)="remove(lesson)">حذف</button></td>
            </tr>
          }
        </tbody>
      </table>
    </div>
  `,
})
export class AdminPage implements OnInit {
  private fb = inject(FormBuilder);
  private http = inject(HttpClient);
  private api = inject(ApiService);
  private base = environment.apiUrl;

  tracks = signal<Track[]>([]);
  lessons = signal<LessonListItem[]>([]);
  busy = signal(false);
  message = signal('');
  error = signal('');

  form = this.fb.nonNullable.group({
    trackSlug: ['dotnet', Validators.required],
    level: ['مبتدئ', Validators.required],
    minutes: [10, [Validators.required, Validators.min(1), Validators.max(600)]],
    sortOrder: [99, Validators.required],
    title: ['', [Validators.required, Validators.maxLength(200)]],
    slug: ['', [Validators.required, Validators.pattern(/^[a-z0-9-]+$/)]],
    summary: [''],
    body: [''],
    keyPoints: [''],
    codeTitle: ['مثال عملي'],
    code: [''],
    exercise: [''],
    tags: [''],
  });

  ngOnInit(): void {
    this.api.getTracks().subscribe(t => this.tracks.set(t));
    this.reload();
  }

  create(): void {
    if (this.form.invalid) { this.form.markAllAsTouched(); return; }
    this.busy.set(true);
    this.message.set(''); this.error.set('');
    const payload = { ...this.form.getRawValue(), isPublished: true };
    this.http.post(`${this.base}/admin/lessons`, payload).subscribe({
      next: () => {
        this.busy.set(false);
        this.message.set('تم نشر الدرس بنجاح ✔');
        this.form.reset({ trackSlug: 'dotnet', level: 'مبتدئ', minutes: 10, sortOrder: 99, codeTitle: 'مثال عملي' });
        this.reload();
      },
      error: err => {
        this.busy.set(false);
        this.error.set(err?.error?.title ?? 'فشل الحفظ. تأكد إنك مسجل كأدمن والباك إند شغال.');
      },
    });
  }

  remove(lesson: LessonListItem): void {
    if (!confirm(`حذف درس "${lesson.title}" نهائيًا؟`)) return;
    this.http.delete(`${this.base}/admin/lessons/${lesson.id}`).subscribe({
      next: () => { this.message.set('تم حذف الدرس ✔'); this.reload(); },
      error: err => this.error.set(err?.error?.title ?? 'فشل الحذف.'),
    });
  }

  private reload(): void {
    this.api.getLessons().subscribe(l => this.lessons.set(l));
  }
}
