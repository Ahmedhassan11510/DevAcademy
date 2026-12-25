import { Component, computed, inject, OnInit, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { ApiService } from '../core/api.service';
import { LessonListItem, Stats, Track } from '../core/models';
import { ProgressService } from '../core/progress.service';
import { LessonCardComponent } from '../shared/lesson-card';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [RouterLink, FormsModule, LessonCardComponent],
  template: `
    <section class="hero">
      <h1>اتعلم <span class="grad">.NET وAngular وIonic وSQL وAI</span><br>في مكان واحد، بأمثلة عملية</h1>
      <p>دروس عربية مركزة بشرح ذكي وكود حقيقي وتمرين بعد كل درس، قسم كامل لأدوات الذكاء الاصطناعي،
         سيكيورتي من التوكن للأدوار، وأسئلة انترفيو مرتبة حسب مستوى خبرتك.</p>
      <form class="searchbar" (ngSubmit)="search()">
        <input [(ngModel)]="term" name="term" placeholder="ابحث عن درس: JWT، Signals، Indexes، RAG...">
        <button class="btn" type="submit">🔍 بحث</button>
      </form>

      @if (stats(); as s) {
        <div class="stats">
          <div class="stat"><b>{{ s.tracks }}</b><span>مسارات</span></div>
          <div class="stat"><b>{{ s.lessons }}</b><span>درس عملي</span></div>
          <div class="stat"><b>{{ s.questions }}</b><span>سؤال انترفيو</span></div>
          <div class="stat"><b>{{ s.aiTools }}</b><span>أداة AI</span></div>
          <div class="stat"><b>{{ s.totalMinutes }}</b><span>دقيقة شرح</span></div>
        </div>
      }

      @if (totalLessons() > 0) {
        <div style="max-width:640px;margin:26px auto 0;text-align:start">
          <div class="meta" style="justify-content:space-between">
            <span>تقدمك: {{ completedCount() }} من {{ totalLessons() }} درس</span>
            <span>{{ progressPercent() }}%</span>
          </div>
          <div class="progress-wrap"><div class="progress-bar" [style.width.%]="progressPercent()"></div></div>
        </div>
      }
    </section>

    <h2 class="section-title">🧭 المسارات التعليمية</h2>
    <p class="section-sub">اختار مسار وامشِ فيه بالترتيب، كل درس بيبني على اللي قبله وبيخلص بتمرين عملي.</p>
    <div class="grid">
      @for (track of tracks(); track track.slug) {
        <a class="card" [routerLink]="['/track', track.slug]" style="display:block">
          <div class="track-icon" [style.background]="track.color">{{ track.icon }}</div>
          <h3>{{ track.name }}</h3>
          <p><b style="color:var(--text)">{{ track.tagline }}</b></p>
          <p>{{ track.description }}</p>
          <span class="chip">{{ track.lessonCount ?? 0 }} درس</span>
        </a>
      }
    </div>

    <h2 class="section-title">⭐ ابدأ من هنا</h2>
    <p class="section-sub">أهم درس تأسيسي من كل مسار.</p>
    <div class="grid">
      @for (lesson of featured(); track lesson.id) {
        <app-lesson-card [lesson]="lesson" />
      }
    </div>

    <div class="grid" style="margin-top:44px">
      <a class="card" routerLink="/paths" style="display:block">
        <div class="track-icon" style="background:#0891b2">🧭</div>
        <h3>مسارات تعلم حسب هدفك</h3>
        <p>Backend أو Full-Stack أو Mobile أو تحضير انترفيو: ترتيب دروس جاهز عبر المسارات مع نسبة تقدمك.</p>
        <span class="chip green">ابدأ بخطة واضحة</span>
      </a>
      <a class="card" routerLink="/track/projects" style="display:block">
        <div class="track-icon" style="background:#65a30d">🏗</div>
        <h3>مشاريع تطبيقية كاملة</h3>
        <p>من To-Do API لمتجر Full-Stack لشات Real-time بـ SignalR، خطوة بخطوة من الصفر للنهاية.</p>
        <span class="chip green">حوّل الفهم لخبرة</span>
      </a>
      <a class="card" routerLink="/glossary" style="display:block">
        <div class="track-icon" style="background:#7c3aed">📚</div>
        <h3>قاموس المصطلحات</h3>
        <p>أي مصطلح تقني يقابلك مشروح ببساطة: يعني إيه وليه مهم، مع رابط لدرسه.</p>
        <span class="chip">افهم أي كلمة</span>
      </a>
      <a class="card" routerLink="/interview" style="display:block">
        <div class="track-icon" style="background:#f59e0b">🎯</div>
        <h3>أسئلة الانترفيو حسب خبرتك</h3>
        <p>من Fresh لمدير المشروع، بإجابات نموذجية وشرح مفصّل ومثال وأسئلة متابعة.</p>
        <span class="chip amber">استعد للمقابلة</span>
      </a>
      <a class="card" routerLink="/ai-tools" style="display:block">
        <div class="track-icon" style="background:#0ea5a4">✦</div>
        <h3>أدوات الذكاء الاصطناعي</h3>
        <p>أهم الأدوات للمطور، إمتى تستخدم كل واحدة، ومثال Prompt جاهز لكل أداة.</p>
        <span class="chip green">ضاعف إنتاجيتك</span>
      </a>
      <a class="card" routerLink="/security" style="display:block">
        <div class="track-icon" style="background:#b3263a">⬣</div>
        <h3>سيكيورتي عالي للباك والفرونت</h3>
        <p>JWT وRefresh Token Rotation والأدوار وحماية من أشهر الثغرات، زي ما هو مطبق في المنصة دي نفسها.</p>
        <span class="chip red">احمِ تطبيقك</span>
      </a>
    </div>
  `,
})
export class HomePage implements OnInit {
  private api = inject(ApiService);
  private router = inject(Router);
  private progress = inject(ProgressService);

  tracks = signal<Track[]>([]);
  stats = signal<Stats | null>(null);
  featured = signal<LessonListItem[]>([]);
  term = '';

  totalLessons = computed(() => this.stats()?.lessons ?? 0);
  completedCount = computed(() => this.progress.completed().size);
  progressPercent = computed(() =>
    this.totalLessons() ? Math.round((this.completedCount() / this.totalLessons()) * 100) : 0);

  ngOnInit(): void {
    this.api.getTracks().subscribe(t => this.tracks.set(t));
    this.api.getStats().subscribe(s => this.stats.set(s));
    this.api.getLessons().subscribe(lessons => {
      // أول درس من كل مسار (قائمة مخزنة مرة واحدة، لا Getter يبني Arrays كل دورة)
      const seen = new Set<string>();
      this.featured.set(lessons.filter(l => {
        if (seen.has(l.trackSlug)) return false;
        seen.add(l.trackSlug);
        return true;
      }));
    });
  }

  search(): void {
    if (this.term.trim().length >= 2)
      this.router.navigate(['/search'], { queryParams: { q: this.term.trim() } });
  }
}
