import { Component, computed, inject, Input, OnChanges, signal } from '@angular/core';
import { ApiService } from '../core/api.service';
import { LessonListItem, Track } from '../core/models';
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
      @for (level of levels; track level) {
        <button class="filter-btn" [class.active]="selectedLevel() === level"
                (click)="selectedLevel.set(level)">{{ level }}</button>
      }
    </div>

    @if (filtered().length) {
      <div class="grid">
        @for (lesson of filtered(); track lesson.id) {
          <app-lesson-card [lesson]="lesson" />
        }
      </div>
    } @else {
      <div class="empty">لا توجد دروس في هذا المستوى بعد.</div>
    }
  `,
})
export class TrackPage implements OnChanges {
  @Input() slug = '';

  private api = inject(ApiService);
  track = signal<Track | null>(null);
  lessons = signal<LessonListItem[]>([]);
  levels = ['الكل', 'مبتدئ', 'متوسط', 'متقدم'];
  selectedLevel = signal('الكل');

  // computed: يتحسب بس لما الدروس أو الفلتر يتغيروا (لا Getter يبني Array كل دورة فحص)
  filtered = computed(() => {
    const level = this.selectedLevel();
    return level === 'الكل'
      ? this.lessons()
      : this.lessons().filter(l => l.level === level);
  });

  ngOnChanges(): void {
    this.selectedLevel.set('الكل');
    this.api.getTracks().subscribe(tracks =>
      this.track.set(tracks.find(t => t.slug === this.slug) ?? null));
    this.api.getLessons(this.slug).subscribe(lessons => this.lessons.set(lessons));
  }
}
