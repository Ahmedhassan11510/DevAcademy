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

    <div class="filters" style="margin-top:0">
      <button class="filter-btn" [class.active]="mode() === 'list'" (click)="mode.set('list')">📋 قائمة الأسئلة</button>
      <button class="filter-btn" [class.active]="mode() === 'flash'" (click)="startFlash()">🃏 فلاش كاردز</button>
    </div>

    <p class="section-sub">{{ filtered().length }} سؤال</p>

    @if (mode() === 'flash') {
      @if (currentCard(); as q) {
        <div class="card" style="text-align:center;padding:36px 24px;min-height:240px">
          <div class="meta" style="justify-content:center">
            <span class="chip">{{ q.level }}</span>
            <span>بطاقة {{ cardIndex() + 1 }} من {{ filtered().length }}</span>
            <span class="chip green">عارفها: {{ known().size }}</span>
          </div>
          <h2 style="line-height:1.7">{{ q.question }}</h2>
          @if (flipped()) {
            <p style="text-align:right"><strong>الإجابة:</strong> {{ q.answer }}</p>
            @if (q.detail) { <p style="text-align:right">{{ q.detail }}</p> }
            <p class="tip" style="text-align:right">💡 {{ q.tip }}</p>
          } @else {
            <p class="section-sub">فكر في إجابتك بصوت عالي الأول، وبعدين اقلب البطاقة</p>
          }
        </div>
        <div class="filters" style="justify-content:center;margin-top:14px">
          <button class="btn ghost" (click)="moveCard(-1)">→ اللي قبلها</button>
          <button class="btn" (click)="toggleFlip()">{{ flipped() ? 'اخفي الإجابة' : 'اقلب البطاقة' }}</button>
          <button class="btn ghost" (click)="markKnown()">✅ عارفها</button>
          <button class="btn ghost" (click)="moveCard(1)">اللي بعدها ←</button>
          <button class="btn ghost" (click)="shuffle()">🔀 خلط</button>
        </div>
      } @else {
        <div class="empty">لا توجد أسئلة بهذا الاختيار.</div>
      }
    } @else {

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
  mode = signal<'list' | 'flash'>('list');
  cardIndex = signal(0);
  flipped = signal(false);
  known = signal<ReadonlySet<number>>(new Set());
  private shuffled = signal<InterviewQuestion[] | null>(null);

  currentCard = computed(() => {
    const list = this.shuffled() ?? this.filtered();
    return list.length ? list[Math.min(this.cardIndex(), list.length - 1)] : null;
  });

  startFlash(): void {
    this.mode.set('flash');
    this.cardIndex.set(0);
    this.flipped.set(false);
    this.shuffled.set(null);
  }

  toggleFlip(): void { this.flipped.update(f => !f); }

  moveCard(step: number): void {
    const total = (this.shuffled() ?? this.filtered()).length;
    if (!total) return;
    this.cardIndex.set((this.cardIndex() + step + total) % total);
    this.flipped.set(false);
  }

  markKnown(): void {
    const q = this.currentCard();
    if (q) this.known.update(k => new Set([...k, q.id]));
    this.moveCard(1);
  }

  shuffle(): void {
    const list = [...this.filtered()];
    for (let i = list.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [list[i], list[j]] = [list[j], list[i]];
    }
    this.shuffled.set(list);
    this.cardIndex.set(0);
    this.flipped.set(false);
  }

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
