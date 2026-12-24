import { HttpClient } from '@angular/common/http';
import { computed, inject, Injectable, signal } from '@angular/core';
import { catchError, map, Observable, of, shareReplay, tap } from 'rxjs';
import { environment } from '../../environments/environment';
import { AuthResponse, User } from './models';

/**
 * جلسة آمنة: Access Token قصير في الذاكرة فقط (لا localStorage)،
 * وRefresh Token في HttpOnly Cookie يديرها الباك إند مع Rotation.
 */
@Injectable({ providedIn: 'root' })
export class AuthService {
  private http = inject(HttpClient);
  private base = environment.apiUrl;

  accessToken = signal<string | null>(null);
  user = signal<User | null>(null);
  isLoggedIn = computed(() => this.user() !== null);
  isAdmin = computed(() => this.user()?.role === 'Admin');

  private refreshInFlight: Observable<boolean> | null = null;
  private restoreOnce: Observable<boolean> | null = null;

  /**
   * استعادة الجلسة عند إقلاع التطبيق مرة واحدة فقط.
   * الـ Guards تنتظرها حتى لا تُحوّل الأدمن لصفحة الدخول قبل وصول رد الكوكي.
   */
  restoreSession(): Observable<boolean> {
    if (this.isLoggedIn()) return of(true);
    this.restoreOnce ??= this.refresh().pipe(shareReplay(1));
    return this.restoreOnce;
  }

  register(name: string, email: string, password: string): Observable<AuthResponse> {
    return this.http
      .post<AuthResponse>(`${this.base}/auth/register`, { name, email, password }, { withCredentials: true })
      .pipe(tap(res => this.applySession(res)));
  }

  login(email: string, password: string): Observable<AuthResponse> {
    return this.http
      .post<AuthResponse>(`${this.base}/auth/login`, { email, password }, { withCredentials: true })
      .pipe(tap(res => this.applySession(res)));
  }

  logout(): Observable<unknown> {
    return this.http.post(`${this.base}/auth/logout`, {}, { withCredentials: true }).pipe(
      catchError(() => of(null)),
      tap(() => this.clearSession()),
    );
  }

  /**
   * تجديد الجلسة من الكوكي. طلبات متوازية كثيرة تستنى نفس عملية التجديد
   * بدل سباق تجديدات يبطل بعضه (shareReplay).
   */
  refresh(): Observable<boolean> {
    if (!this.refreshInFlight) {
      this.refreshInFlight = this.http
        .post<AuthResponse>(`${this.base}/auth/refresh`, {}, { withCredentials: true })
        .pipe(
          tap(res => this.applySession(res)),
          map(() => true),
          catchError(() => { this.clearSession(); return of(false); }),
          shareReplay(1),
        );
      this.refreshInFlight.subscribe({ complete: () => (this.refreshInFlight = null) });
    }
    return this.refreshInFlight;
  }

  private applySession(res: AuthResponse): void {
    this.accessToken.set(res.accessToken);
    this.user.set(res.user);
  }

  private clearSession(): void {
    this.accessToken.set(null);
    this.user.set(null);
  }
}
