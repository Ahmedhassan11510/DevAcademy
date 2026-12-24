import { Component, inject, Input, OnChanges, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { ApiService } from '../core/api.service';
import { LessonListItem } from '../core/models';
import { LessonCardComponent } from '../shared/lesson-card';

@Component({
  selector: 'app-search',
  standalone: true,
  imports: [FormsModule, LessonCardComponent],
  template: `
    <section style="padding:38px 0 6px">
      <h1>🔍 البحث في الدروس</h1>
      <form class="searchbar" style="margin:0" (ngSubmit)="go()">
        <input [(ngModel)]="term" name="term" placeholder="اكتب كلمة: JWT، كاش، JOIN، Signals...">
        <button class="btn" type="submit">بحث</button>
      </form>
    </section>

    @if (searched()) {
      <p class="section-sub" style="margin-top:22px">
        {{ results().length }} نتيجة عن "{{ q }}"
      </p>
      @if (results().length) {
        <div class="grid">
          @for (lesson of results(); track lesson.id) {
            <app-lesson-card [lesson]="lesson" />
          }
        </div>
      } @else {
        <div class="empty">لا توجد نتائج. جرّب كلمة أبسط أو مصطلحًا إنجليزيًا.</div>
      }
    }
  `,
})
export class SearchPage implements OnChanges {
  @Input() q = '';

  private api = inject(ApiService);
  private router = inject(Router);
  results = signal<LessonListItem[]>([]);
  searched = signal(false);
  term = '';

  ngOnChanges(): void {
    this.term = this.q;
    if (this.q.trim().length >= 2) {
      this.api.searchLessons(this.q.trim()).subscribe(r => {
        this.results.set(r);
        this.searched.set(true);
      });
    }
  }

  go(): void {
    if (this.term.trim().length >= 2)
      this.router.navigate(['/search'], { queryParams: { q: this.term.trim() } });
  }
}
