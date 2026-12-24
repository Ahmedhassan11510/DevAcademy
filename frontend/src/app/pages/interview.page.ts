import { Component, computed, inject, OnInit, signal } from '@angular/core';
import { ApiService } from '../core/api.service';
import { InterviewQuestion, Track } from '../core/models';

@Component({
  selector: 'app-interview',
  standalone: true,
  template: `
    <section style="padding:38px 0 6px">
      <h1>🎯 أسئلة الانترفيو حسب مستوى الخبرة</h1>
      <p class="section-sub">من Fresh لمدير المشروع: اختار الموضوع ومستواك، وفكر في إجابتك قبل ما تفتح الإجابة النموذجية والشرح المفصّل.</p>
    </section>

    <div class="filters">
      <button class="filter-btn" [class.active]="topic() === ''" (click)="topic.set('')">كل المواضيع</button>
      @for (t of tracks(); track t.slug) {
        <button class="filter-btn" [class.active]="topic() === t.slug" (click)="topic.set(t.slug)">{{ t.name }}</button>
      }
      <button class="filter-btn" [class.active]="topic() === 'management'" (click)="topic.set('management')">القيادة وإدارة المشاريع</button>
    </div>
    <div class="filters" style="margin-top:0">
      @for (level of levels; track level.value) {
        <button class="filter-btn" [class.active]="selectedLevel() === level.value"
                (click)="selectedLevel.set(level.value)">{{ level.label }}</button>
      }
    </div>

    <p class="section-sub">{{ filtered().length }} سؤال</p>

    @for (q of filtered(); track q.id) {
      <div class="card qa">
        <button class="q" (click)="toggle(q.id)">
          <span>{{ q.question }}</span>
          <span class="chip" [class.green]="q.level === 'Fresh' || q.level === 'Junior'"
                [class.amber]="q.level === 'Mid'"
                [class.red]="q.level === 'Senior' || q.level === 'Tech Lead' || q.level === 'Project Manager'">{{ q.level }}</span>
        </button>
        @if (openId() === q.id) {
          <div class="answer">
            <p style="margin-top:0"><strong>الإجابة النموذجية:</strong> {{ q.answer }}</p>
            @if (q.detail) { <p><strong>الشرح المفصّل:</strong> {{ q.detail }}</p> }
            @if (q.example) {
              <div class="example-box"><strong>مثال عملي:</strong><pre>{{ q.example }}</pre></div>
            }
            @if (q.followUps?.length) {
              <p style="margin-bottom:4px"><strong>أسئلة متابعة محتملة:</strong></p>
              <ul style="margin-top:0">
                @for (f of q.followUps; track $index) { <li>{{ f }}</li> }
              </ul>
            }
            <p class="tip">💡 نصيحة عرض: {{ q.tip }}</p>
          </div>
        }
      </div>
    } @empty {
      <div class="empty">لا توجد أسئلة بهذا الاختيار.</div>
    }
  `,
})
export class InterviewPage implements OnInit {
  private api = inject(ApiService);
  tracks = signal<Track[]>([]);
  questions = signal<InterviewQuestion[]>([]);
  topic = signal('');
  levels = [
    { value: '', label: 'كل المستويات' },
    { value: 'Fresh', label: 'Fresh (بداية الطريق)' },
    { value: 'Junior', label: 'Junior (0-2 سنة)' },
    { value: 'Mid', label: 'Mid (2-5 سنوات)' },
    { value: 'Senior', label: 'Senior (+5 سنوات)' },
    { value: 'Tech Lead', label: 'Tech Lead' },
    { value: 'Project Manager', label: 'Project Manager' },
  ];
  selectedLevel = signal('');
  openId = signal<number | null>(null);

  filtered = computed(() => this.questions().filter(q =>
    (!this.topic() || q.topic === this.topic())
    && (!this.selectedLevel() || q.level === this.selectedLevel())));

  ngOnInit(): void {
    this.api.getTracks().subscribe(t => this.tracks.set(t));
    this.api.getQuestions().subscribe(q => this.questions.set(q));
  }

  toggle(id: number): void {
    this.openId.update(current => (current === id ? null : id));
  }
}
