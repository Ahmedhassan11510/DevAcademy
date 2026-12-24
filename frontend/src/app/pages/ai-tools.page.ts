import { Component, inject, OnInit, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { ApiService } from '../core/api.service';
import { AiTool } from '../core/models';
import { LessonCardComponent } from '../shared/lesson-card';
import { LessonListItem } from '../core/models';

@Component({
  selector: 'app-ai-tools',
  standalone: true,
  imports: [RouterLink, LessonCardComponent],
  template: `
    <section style="padding:38px 0 6px">
      <h1>✦ أدوات الذكاء الاصطناعي للمطور</h1>
      <p class="section-sub">كل أداة لمهمتها: الأهمية، طريقة الاستخدام، مثال Prompt جاهز، وتحذير عملي.
        القاعدة الذهبية: AI مسرّع للي فاهم، ومضلّل للي بينسخ من غير فهم واختبار.</p>
    </section>

    <div class="grid wide">
      @for (tool of tools(); track tool.id) {
        <div class="card">
          <div class="meta"><span class="chip green">{{ tool.category }}</span></div>
          <h3>{{ tool.name }}</h3>
          <p><b style="color:var(--text)">الأفضل في:</b> {{ tool.bestFor }}</p>
          <p><b style="color:var(--text)">إزاي تستخدمها:</b> {{ tool.howToUse }}</p>
          <div class="codeblock" style="margin:12px 0">
            <div class="codeblock-head">
              <span>مثال Prompt</span>
              <button class="btn small ghost" (click)="copy(tool)">{{ copiedId() === tool.id ? '✔ اتنسخ' : 'نسخ' }}</button>
            </div>
            <pre style="direction:rtl;text-align:start;font-family:inherit">{{ tool.promptExample }}</pre>
          </div>
          <p style="color:var(--warn);margin:0">⚠ {{ tool.caution }}</p>
        </div>
      }
    </div>

    <h2 class="section-title">📚 دروس مسار AI</h2>
    <p class="section-sub">من اختيار الأداة وكتابة Prompt قوي لحد دمج AI API وRAG وAgents بأمان.</p>
    <div class="grid">
      @for (lesson of lessons(); track lesson.id) {
        <app-lesson-card [lesson]="lesson" />
      }
    </div>
  `,
})
export class AiToolsPage implements OnInit {
  private api = inject(ApiService);
  tools = signal<AiTool[]>([]);
  lessons = signal<LessonListItem[]>([]);
  copiedId = signal<number | null>(null);

  ngOnInit(): void {
    this.api.getAiTools().subscribe(t => this.tools.set(t));
    this.api.getLessons('ai').subscribe(l => this.lessons.set(l));
  }

  copy(tool: AiTool): void {
    navigator.clipboard?.writeText(tool.promptExample).then(() => this.copiedId.set(tool.id));
  }
}
