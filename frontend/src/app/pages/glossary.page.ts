import { Component, computed, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { GLOSSARY } from '../core/extras-data';

/** قاموس مصطلحات: أي كلمة تقنية تقابلك مشروحة ببساطة مع درسها. */
@Component({
  selector: 'app-glossary',
  standalone: true,
  imports: [FormsModule, RouterLink],
  template: `
    <section style="padding:38px 0 6px">
      <h1>📚 قاموس المصطلحات</h1>
      <p class="section-sub">أي مصطلح تقني يقابلك في الشرح أو الشغل، هتلاقيه هنا مشروح ببساطة: يعني إيه وليه مهم.</p>
    </section>

    <div class="searchbar">
      <input type="search" placeholder="ابحث عن مصطلح... مثال: JWT أو كاش"
             [ngModel]="term()" (ngModelChange)="term.set($event)" />
    </div>

    <p class="section-sub">{{ filtered().length }} مصطلح</p>
    <div class="grid">
      @for (g of filtered(); track g.term) {
        <div class="card">
          <h3 style="margin-bottom:2px">{{ g.term }}</h3>
          <div class="meta"><span class="chip green">{{ g.arabic }}</span></div>
          <p>{{ g.definition }}</p>
          @if (g.related) {
            <a [routerLink]="['/lesson', g.related]" style="color:var(--accent-2)">اقرأ الدرس المرتبط ←</a>
          }
        </div>
      } @empty {
        <div class="empty">لا يوجد مصطلح بهذا الاسم، جرّب كلمة تانية.</div>
      }
    </div>
  `,
})
export class GlossaryPage {
  term = signal('');
  filtered = computed(() => {
    const t = this.term().trim().toLowerCase();
    if (!t) return GLOSSARY;
    return GLOSSARY.filter(g =>
      g.term.toLowerCase().includes(t)
      || g.arabic.includes(t)
      || g.definition.includes(t));
  });
}
