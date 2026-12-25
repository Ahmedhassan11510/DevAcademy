import { Component, computed, inject, Input, OnChanges, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { ApiService } from '../core/api.service';
import { Lesson, LessonListItem, levelLabel } from '../core/models';
import { PREREQUISITES, QUIZZES } from '../core/extras-data';
import { QuizQuestion } from '../core/models';
import { ProgressService } from '../core/progress.service';

@Component({
  selector: 'app-lesson',
  standalone: true,
  imports: [RouterLink],
  template: `
    @if (lesson(); as l) {
      <article style="padding:38px 0 0;max-width:880px;margin:0 auto">
        <div class="meta">
          <a [routerLink]="['/track', l.trackSlug]" class="chip">← مسار {{ trackName() }}</a>
          <span class="chip">{{ levelLabel(l.level) }}</span>
          @if (l.group) { <span class="chip green">📂 {{ l.group }}</span> }
          <span>⏱ {{ l.minutes }} دقيقة</span>
          @for (tag of l.tags; track tag) { <span class="chip green">{{ tag }}</span> }
        </div>
        <h1 style="font-size:36px;line-height:1.4">{{ l.title }}</h1>
        <p style="color:var(--muted);font-size:19px">{{ l.summary }}</p>

        @if (prereqLessons().length) {
          <div class="points" style="margin-bottom:18px">
            <h3>🧱 قبل الدرس ده، يفضل تكون قريت</h3>
            <div class="meta">
              @for (pre of prereqLessons(); track pre.slug) {
                <a class="chip green" [routerLink]="['/lesson', pre.slug]">
                  {{ progress.isCompleted(pre.id) ? '✅' : '⬜' }} {{ pre.title }}
                </a>
              }
            </div>
          </div>
        }

        <div class="lesson-body">
          @for (paragraph of l.body; track $index) {
            <p>{{ paragraph }}</p>
          }
        </div>

        <div class="points">
          <h3>📌 أهم النقاط</h3>
          <ul>
            @for (point of l.keyPoints; track $index) { <li>{{ point }}</li> }
          </ul>
        </div>

        @if (l.sections?.length) {
          <h2 style="margin-top:36px">📖 شرح كل نقطة بالتفصيل</h2>
          @for (section of l.sections; track $index) {
            <div class="detail-section">
              <h3>{{ $index + 1 }}. {{ section.title }}</h3>
              <p>{{ section.explanation }}</p>
              @if (section.example) {
                <div class="example-box">
                  <strong>مثال عملي:</strong>
                  <pre>{{ section.example }}</pre>
                </div>
              }
              @if (section.mistake) {
                <p class="mistake">⚠️ غلطة شائعة: {{ section.mistake }}</p>
              }
            </div>
          }
        }

        @if (l.comparison; as cmp) {
          <h2 style="margin-top:36px">⚖️ {{ cmp.title }}</h2>
          <div class="table-wrap">
            <table class="compare">
              <thead>
                <tr>@for (h of cmp.headers; track $index) { <th>{{ h }}</th> }</tr>
              </thead>
              <tbody>
                @for (row of cmp.rows; track $index) {
                  <tr>@for (cell of row; track $index) { <td>{{ cell }}</td> }</tr>
                }
              </tbody>
            </table>
          </div>
        }

        <div class="codeblock">
          <div class="codeblock-head">
            <span>💻 {{ l.codeTitle }}</span>
            <button class="btn small ghost" (click)="copyCode()">{{ copied() ? '✔ اتنسخ' : 'نسخ الكود' }}</button>
          </div>
          <pre>{{ l.code }}</pre>
        </div>

        <div class="exercise">
          <h3>🛠 تطبيق عملي</h3>
          <p style="margin:0">{{ l.exercise }}</p>
        </div>

        @if (quiz().length) {
          <h2 style="margin-top:36px">✍️ اختبر نفسك</h2>
          @for (q of quiz(); let qi = $index; track qi) {
            <div class="card qa" style="margin-bottom:12px">
              <p style="margin-top:0"><strong>{{ qi + 1 }}. {{ q.q }}</strong></p>
              <div style="display:grid;gap:8px">
                @for (option of q.options; let oi = $index; track oi) {
                  <button class="filter-btn" style="text-align:right"
                          [style.border-color]="answerStyle(qi, oi, q)"
                          (click)="answer(qi, oi)">{{ option }}</button>
                }
              </div>
              @if (answers()[qi] !== undefined) {
                <p class="tip" style="margin-bottom:0">
                  {{ answers()[qi] === q.answer ? '✅ صح!' : '❌ مش دي.' }} {{ q.explain }}
                </p>
              }
            </div>
          }
          @if (quizDone()) {
            <p class="section-sub" style="text-align:center">
              نتيجتك: {{ quizScore() }} من {{ quiz().length }}
              {{ quizScore() === quiz().length ? '🎉 ممتاز، علّم الدرس كمكتمل' : '— راجع الشرح وحاول تاني' }}
            </p>
          }
        }

        <div style="text-align:center;margin:30px 0">
          <button class="btn" [class.ghost]="progress.isCompleted(l.id)" (click)="progress.toggle(l.id)">
            {{ progress.isCompleted(l.id) ? '✔ أنهيت هذا الدرس (اضغط للإلغاء)' : 'علّم الدرس كمكتمل' }}
          </button>
        </div>

        @if (related().length) {
          <h2 style="margin-top:36px">🔗 دروس مرتبطة في نفس الموضوع</h2>
          <div class="grid">
            @for (r of related(); track r.id) {
              <a class="card" [routerLink]="['/lesson', r.slug]" style="display:block">
                <div class="meta"><span class="chip">{{ levelLabel(r.level) }}</span><span>⏱ {{ r.minutes }} دقيقة</span></div>
                <h3>{{ r.title }}</h3>
                <p>{{ r.summary }}</p>
              </a>
            }
          </div>
        }

        <nav class="lesson-nav">
          @if (prev(); as p) {
            <a class="btn ghost" [routerLink]="['/lesson', p.slug]">→ السابق: {{ p.title }}</a>
          } @else { <span></span> }
          @if (next(); as n) {
            <a class="btn" [routerLink]="['/lesson', n.slug]">التالي: {{ n.title }} ←</a>
          }
        </nav>
      </article>
    } @else if (notFound()) {
      <div class="empty">الدرس غير موجود. <a routerLink="/" style="color:var(--accent-2)">ارجع للرئيسية</a></div>
    } @else {
      <div class="empty">جاري تحميل الدرس...</div>
    }
  `,
})
export class LessonPage implements OnChanges {
  @Input() slug = '';

  private api = inject(ApiService);
  progress = inject(ProgressService);

  lesson = signal<Lesson | null>(null);
  notFound = signal(false);
  copied = signal(false);
  private siblings = signal<LessonListItem[]>([]);
  private allLessons = signal<LessonListItem[]>([]);
  answers = signal<Record<number, number>>({});

  quiz = computed<QuizQuestion[]>(() => QUIZZES[this.lesson()?.slug ?? ''] ?? []);
  quizDone = computed(() =>
    this.quiz().length > 0 && Object.keys(this.answers()).length === this.quiz().length);
  quizScore = computed(() =>
    this.quiz().filter((q, i) => this.answers()[i] === q.answer).length);
  prereqLessons = computed(() => {
    const slugs = PREREQUISITES[this.lesson()?.slug ?? ''] ?? [];
    const bySlug = new Map(this.allLessons().map(l => [l.slug, l]));
    return slugs.map(slug => bySlug.get(slug)).filter((l): l is LessonListItem => !!l);
  });

  answer(qi: number, oi: number): void {
    this.answers.update(a => ({ ...a, [qi]: oi }));
  }

  answerStyle(qi: number, oi: number, q: QuizQuestion): string {
    const chosen = this.answers()[qi];
    if (chosen === undefined) return '';
    if (oi === q.answer) return 'var(--green, #16a34a)';
    return oi === chosen ? 'var(--red, #dc2626)' : '';
  }
  trackName = signal('');

  private index = computed(() =>
    this.siblings().findIndex(l => l.slug === this.lesson()?.slug));
  prev = computed(() => {
    const i = this.index();
    return i > 0 ? this.siblings()[i - 1] : null;
  });
  related = computed(() => {
    const current = this.lesson();
    if (!current) return [];
    return this.siblings()
      .filter(l => l.group === current.group && l.slug !== current.slug)
      .slice(0, 4);
  });
  levelLabel = levelLabel;
  next = computed(() => {
    const i = this.index();
    return i >= 0 && i < this.siblings().length - 1 ? this.siblings()[i + 1] : null;
  });

  ngOnChanges(): void {
    this.lesson.set(null);
    this.notFound.set(false);
    this.copied.set(false);
    this.answers.set({});
    this.api.getLesson(this.slug).subscribe(lesson => {
      if (!lesson) { this.notFound.set(true); return; }
      this.lesson.set(lesson);
      this.api.getLessons(lesson.trackSlug).subscribe(list => this.siblings.set(list));
      this.api.getLessons().subscribe(list => this.allLessons.set(list));
      this.api.getTracks().subscribe(tracks =>
        this.trackName.set(tracks.find(t => t.slug === lesson.trackSlug)?.name ?? lesson.trackSlug));
    });
  }

  copyCode(): void {
    const code = this.lesson()?.code;
    if (!code) return;
    navigator.clipboard?.writeText(code).then(() => this.copied.set(true));
  }
}
