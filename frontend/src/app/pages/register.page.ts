import { Component, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { AuthService } from '../core/auth.service';

@Component({
  selector: 'app-register',
  standalone: true,
  imports: [ReactiveFormsModule, RouterLink],
  template: `
    <div class="card auth-card">
      <h1>حساب جديد</h1>
      <form [formGroup]="form" (ngSubmit)="submit()">
        <label>الاسم</label>
        <input formControlName="name" autocomplete="name" placeholder="اسمك">
        @if (form.controls.name.touched && form.controls.name.invalid) {
          <div class="field-error">الاسم 3 أحرف على الأقل</div>
        }
        <label>البريد الإلكتروني</label>
        <input type="email" formControlName="email" autocomplete="email" placeholder="you@example.com">
        @if (form.controls.email.touched && form.controls.email.invalid) {
          <div class="field-error">اكتب بريدًا إلكترونيًا صحيحًا</div>
        }
        <label>كلمة السر</label>
        <input type="password" formControlName="password" autocomplete="new-password"
               placeholder="8 أحرف على الأقل، حروف وأرقام">
        @if (form.controls.password.touched && form.controls.password.invalid) {
          <div class="field-error">8 أحرف على الأقل وتحتوي حروفًا وأرقامًا</div>
        }
        @if (error()) { <div class="form-error">{{ error() }}</div> }
        <button class="btn" style="width:100%;margin-top:20px" [disabled]="busy()">
          {{ busy() ? 'جاري إنشاء الحساب...' : 'إنشاء حساب' }}
        </button>
      </form>
      <p class="hint">لديك حساب؟ <a routerLink="/login" style="color:var(--accent-2)">سجل دخولك</a></p>
      <p class="hint">الدور الافتراضي Student ويحدده الباك إند، لا يمكن طلبه من الفرونت.</p>
    </div>
  `,
})
export class RegisterPage {
  private fb = inject(FormBuilder);
  private auth = inject(AuthService);
  private router = inject(Router);

  form = this.fb.nonNullable.group({
    name: ['', [Validators.required, Validators.minLength(3)]],
    email: ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required, Validators.minLength(8),
                    Validators.pattern(/^(?=.*[A-Za-z])(?=.*\d).+$/)]],
  });
  busy = signal(false);
  error = signal('');

  submit(): void {
    if (this.form.invalid) { this.form.markAllAsTouched(); return; }
    this.busy.set(true);
    this.error.set('');
    const { name, email, password } = this.form.getRawValue();
    this.auth.register(name, email, password).subscribe({
      next: () => this.router.navigate(['/']),
      error: err => {
        this.busy.set(false);
        this.error.set(err?.error?.title
          ?? 'تعذر إنشاء الحساب. تأكد إن الباك إند شغال على http://localhost:5080');
      },
    });
  }
}
