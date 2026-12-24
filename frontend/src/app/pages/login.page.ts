import { Component, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { AuthService } from '../core/auth.service';
import { ProgressService } from '../core/progress.service';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [ReactiveFormsModule, RouterLink],
  template: `
    <div class="card auth-card">
      <h1>تسجيل الدخول</h1>
      <form [formGroup]="form" (ngSubmit)="submit()">
        <label>البريد الإلكتروني</label>
        <input type="email" formControlName="email" autocomplete="email" placeholder="you@example.com">
        @if (form.controls.email.touched && form.controls.email.invalid) {
          <div class="field-error">اكتب بريدًا إلكترونيًا صحيحًا</div>
        }
        <label>كلمة السر</label>
        <input type="password" formControlName="password" autocomplete="current-password" placeholder="••••••••">
        @if (form.controls.password.touched && form.controls.password.invalid) {
          <div class="field-error">كلمة السر مطلوبة</div>
        }
        @if (error()) { <div class="form-error">{{ error() }}</div> }
        <button class="btn" style="width:100%;margin-top:20px" [disabled]="busy()">
          {{ busy() ? 'جاري الدخول...' : 'دخول' }}
        </button>
      </form>
      <p class="hint">ليس لديك حساب؟ <a routerLink="/register" style="color:var(--accent-2)">أنشئ حسابًا</a></p>
      <p class="hint">حساب أدمن تجريبي (وضع التطوير):<br>
        <code>admin&#64;devacademy.local</code> / <code>Admin&#64;12345</code></p>
    </div>
  `,
})
export class LoginPage {
  private fb = inject(FormBuilder);
  private auth = inject(AuthService);
  private progress = inject(ProgressService);
  private router = inject(Router);

  form = this.fb.nonNullable.group({
    email: ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required]],
  });
  busy = signal(false);
  error = signal('');

  submit(): void {
    if (this.form.invalid) { this.form.markAllAsTouched(); return; }
    this.busy.set(true);
    this.error.set('');
    const { email, password } = this.form.getRawValue();
    this.auth.login(email, password).subscribe({
      next: () => {
        this.progress.syncFromServer();
        this.router.navigate(['/']);
      },
      error: err => {
        this.busy.set(false);
        this.error.set(err?.error?.title
          ?? 'تعذر تسجيل الدخول. تأكد إن الباك إند شغال على http://localhost:5080');
      },
    });
  }
}
