import { HttpClient } from '@angular/common/http';
import { inject, Injectable, signal } from '@angular/core';
import { catchError, of } from 'rxjs';
import { environment } from '../../environments/environment';
import { AuthService } from './auth.service';

const STORAGE_KEY = 'devacademy.completedLessons';

/**
 * تقدم التعلم: محلي دائمًا، ويتزامن مع الباك إند عند تسجيل الدخول
 * (UserId من التوكن في الباك، فلا وصول لتقدم مستخدم آخر).
 */
@Injectable({ providedIn: 'root' })
export class ProgressService {
  private http = inject(HttpClient);
  private auth = inject(AuthService);
  private base = environment.apiUrl;

  completed = signal<ReadonlySet<number>>(this.loadLocal());

  isCompleted(lessonId: number): boolean {
    return this.completed().has(lessonId);
  }

  toggle(lessonId: number): void {
    const next = new Set(this.completed());
    const done = !next.has(lessonId);
    if (done) next.add(lessonId); else next.delete(lessonId);
    this.completed.set(next);
    localStorage.setItem(STORAGE_KEY, JSON.stringify([...next]));

    if (this.auth.isLoggedIn()) {
      const call = done
        ? this.http.post(`${this.base}/progress/${lessonId}`, {})
        : this.http.delete(`${this.base}/progress/${lessonId}`);
      call.pipe(catchError(() => of(null))).subscribe();
    }
  }

  /** بعد تسجيل الدخول: ادمج تقدم السيرفر مع المحلي. */
  syncFromServer(): void {
    if (!this.auth.isLoggedIn()) return;
    this.http.get<number[]>(`${this.base}/progress`).pipe(
      catchError(() => of([] as number[])),
    ).subscribe(ids => {
      const merged = new Set([...this.completed(), ...ids]);
      this.completed.set(merged);
      localStorage.setItem(STORAGE_KEY, JSON.stringify([...merged]));
    });
  }

  private loadLocal(): ReadonlySet<number> {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      return new Set(raw ? (JSON.parse(raw) as number[]) : []);
    } catch {
      return new Set();
    }
  }
}
