import { Component, computed, inject, Input, OnChanges, signal } from '@angular/core';
import { ApiService } from '../core/api.service';
import { LessonListItem, LEVELS, Track } from '../core/models';
import { LessonCardComponent } from '../shared/lesson-card';

@Component({
  selector: 'app-track',
  standalone: true,
  imports: [LessonCardComponent],
  template: `
    @if (track(); as t) {
      <section style="padding:38px 0 6px">
        <div class="track-icon" [style.background]="t.color">{{ t.icon }}</div>
        <h1 style="margin:14px 0 6px">{{ t.name }}</h1>
        <p style="color:var(--muted);font-size:18px;max-width:820px">{{ t.description }}</p>
      </section>
    }

    <div class="filters">
      <button class="filter-btn" [class.active]="selectedLevel() === 'الكل'"
              (click)="selectedLevel.set('الكل')">كل المستويات</button>
      @for (level of levels; track level.value) {
        <button class="filter-btn" [class.active]="selectedLevel() === level.value"
                (click)="selectedLevel.set(level.value)">{{ level.label }}</button>
      }
    </div>

    @for (group of grouped(); track group.name) {
      <section style="margin-top:34px">
        <h2 style="margin-bottom:4px">📂 {{ group.name }}</h2>
        <p class="section-sub">{{ group.lessons.length }} درس بالترتيب التعليمي</p>
        <div class="grid">
          @for (lesson of group.lessons; track lesson.id) {
            <app-lesson-card [lesson]="lesson" />
          }
        </div>
      </section>
    } @empty {
      <div class="empty">لا توجد دروس في هذا المستوى بعد.</div>
    }
  `,
})
export class TrackPage implements OnChanges {
  @Input() slug = '';

  private api = inject(ApiService);
  track = signal<Track | null>(null);
  lessons = signal<LessonListItem[]>([]);
  levels = LEVELS;
  selectedLevel = signal('الكل');

  // computed: يتحسب بس لما الدروس أو الفلتر يتغيروا (لا Getter يبني Array كل دورة فحص)
  filtered = computed(() => {
    const level = this.selectedLevel();
    return level === 'الكل'
      ? this.lessons()
      : this.lessons().filter(l => l.level === level);
  });

  // الدروس مجمعة تحت أقسام/مواضيع المسار بالترتيب التعليمي
  grouped = computed(() => {
    const groups: { name: string; lessons: LessonListItem[] }[] = [];
    for (const lesson of this.filtered()) {
      const name = lesson.group || 'عام';
      let group = groups.find(g => g.name === name);
      if (!group) { group = { name, lessons: [] }; groups.push(group); }
      group.lessons.push(lesson);
    }
    return groups;
  });

  ngOnChanges(): void {
    this.selectedLevel.set('الكل');
    this.api.getTracks().subscribe(tracks =>
      this.track.set(tracks.find(t => t.slug === this.slug) ?? null));
    this.api.getLessons(this.slug).subscribe(lessons => this.lessons.set(lessons));
  }
}
