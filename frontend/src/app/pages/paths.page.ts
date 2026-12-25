import { Component, computed, inject, OnInit, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { ApiService } from '../core/api.service';
import { LEARNING_PATHS } from '../core/extras-data';
import { LessonListItem, levelLabel } from '../core/models';
import { ProgressService } from '../core/progress.service';

/** مسارات تعلم جاهزة حسب الهدف: ترتيب دروس عبر المسارات مع نسبة تقدم. */
@Component({
  selector: 'app-paths',
  standalone: true,
  imports: [RouterLink],
  template: `
    <section style="padding:38px 0 6px">
      <h1>🧭 مسارات التعلم حسب هدفك</h1>
      <p class="section-sub">مش عارف تبدأ منين أو ترتب الدروس إزاي؟ اختار هدفك وامشِ على الترتيب ده درس درس، وتقدمك بيتحسب تلقائيًا.</p>
    </section>

    <div class="filters">
      @for (path of paths; track path.slug) {
        <button class="filter-btn" [class.active]="selected() === path.slug"
                (click)="selected.set(path.slug)">{{ path.title }}</button>
      }
    </div>

    @if (current(); as path) {
      <div class="card" style="margin-bottom:18px">
        <div class="meta"><span class="chip green">{{ path.goal }}</span><span class="chip">{{ path.level }}</span></div>
        <h2 style="margin:8px 0">{{ path.title }}</h2>
        <p>{{ path.description }}</p>
        <div class="progress-wrap" style="margin-top:12px">
          <div class="progress-bar" [style.width.%]="percent()"></div>
        </div>
        <p class="section-sub" style="margin-top:8px">
          أنجزت {{ doneCount() }} من {{ pathLessons().length }} درس ({{ percent() }}٪)
          @if (nextLesson(); as n) {
            — <a [routerLink]="['/lesson', n.slug]" style="color:var(--accent-2)">كمّل من: {{ n.title }}</a>
          } @else if (pathLessons().length) { — 🎉 خلصت المسار كله }
        </p>
      </div>

      @for (lesson of pathLessons(); track lesson.slug) {
        <a class="card" [routerLink]="['/lesson', lesson.slug]"
           style="display:flex;gap:14px;align-items:center;margin-bottom:10px">
          <span style="font-size:22px">{{ progress.isCompleted(lesson.id) ? '✅' : '⬜' }}</span>
          <span style="flex:1">
            <strong>{{ $index + 1 }}. {{ lesson.title }}</strong>
            <span class="meta" style="display:block;margin-top:4px">
              <span class="chip">{{ levelLabel(lesson.level) }}</span>
              <span>⏱ {{ lesson.minutes }} دقيقة</span>
            </span>
          </span>
        </a>
      }
    }
  `,
})
export class PathsPage implements OnInit {
  private api = inject(ApiService);
  progress = inject(ProgressService);
  paths = LEARNING_PATHS;
  selected = signal(LEARNING_PATHS[0]?.slug ?? '');
  private allLessons = signal<LessonListItem[]>([]);
  levelLabel = levelLabel;

  current = computed(() => this.paths.find(p => p.slug === this.selected()) ?? null);
  pathLessons = computed(() => {
    const bySlug = new Map(this.allLessons().map(l => [l.slug, l]));
    return (this.current()?.lessons ?? [])
      .map(slug => bySlug.get(slug))
      .filter((l): l is LessonListItem => !!l);
  });
  doneCount = computed(() =>
    this.pathLessons().filter(l => this.progress.isCompleted(l.id)).length);
  percent = computed(() => {
    const total = this.pathLessons().length;
    return total ? Math.round((this.doneCount() / total) * 100) : 0;
  });
  nextLesson = computed(() =>
    this.pathLessons().find(l => !this.progress.isCompleted(l.id)) ?? null);

  ngOnInit(): void {
    this.api.getLessons().subscribe(list => this.allLessons.set(list));
  }
}
