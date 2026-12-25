import { Component, inject, Input } from '@angular/core';
import { RouterLink } from '@angular/router';
import { LessonListItem, levelLabel } from '../core/models';
import { ProgressService } from '../core/progress.service';

@Component({
  selector: 'app-lesson-card',
  standalone: true,
  imports: [RouterLink],
  template: `
    <a class="card" [routerLink]="['/lesson', lesson.slug]" style="display:block">
      <div class="meta">
        <span class="chip">{{ levelLabel(lesson.level) }}</span>
        <span>⏱ {{ lesson.minutes }} دقيقة</span>
        @if (progress.isCompleted(lesson.id)) {
          <span class="done-badge">✔ مكتمل</span>
        }
      </div>
      <h3>{{ lesson.title }}</h3>
      <p>{{ lesson.summary }}</p>
      <div class="meta">
        @for (tag of lesson.tags; track tag) {
          <span class="chip green">{{ tag }}</span>
        }
      </div>
    </a>
  `,
})
export class LessonCardComponent {
  @Input({ required: true }) lesson!: LessonListItem;
  progress = inject(ProgressService);
  levelLabel = levelLabel;
}
