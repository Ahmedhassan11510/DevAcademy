import { Component, inject, OnInit } from '@angular/core';
import { Router, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { ApiService } from './core/api.service';
import { AuthService } from './core/auth.service';
import { ProgressService } from './core/progress.service';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, RouterLink, RouterLinkActive],
  template: `
    <header class="topbar">
      <div class="container topbar-inner">
        <a class="logo" routerLink="/">🎓 <b>DevAcademy</b></a>
        <nav class="nav">
          <a routerLink="/" routerLinkActive="active" [routerLinkActiveOptions]="{ exact: true }">الرئيسية</a>
          <a routerLink="/track/foundations" routerLinkActive="active">الأساسيات</a>
          <a routerLink="/track/dotnet" routerLinkActive="active">.NET</a>
          <a routerLink="/track/angular" routerLinkActive="active">Angular</a>
          <a routerLink="/track/ionic" routerLinkActive="active">Ionic</a>
          <a routerLink="/track/sql" routerLinkActive="active">SQL</a>
          <a routerLink="/track/architecture" routerLinkActive="active">المعمارية</a>
          <a routerLink="/ai-tools" routerLinkActive="active">أدوات AI</a>
          <a routerLink="/security" routerLinkActive="active">السيكيورتي</a>
          <a routerLink="/paths" routerLinkActive="active">مسارات التعلم</a>
          <a routerLink="/track/projects" routerLinkActive="active">المشاريع</a>
          <a routerLink="/track/devops" routerLinkActive="active">النشر</a>
          <a routerLink="/glossary" routerLinkActive="active">القاموس</a>
          <a routerLink="/interview" routerLinkActive="active">أسئلة الانترفيو</a>
          @if (auth.isAdmin()) {
            <a routerLink="/admin" routerLinkActive="active">الأدمن</a>
          }
          @if (auth.isLoggedIn()) {
            <span class="chip green">👋 {{ auth.user()?.name }} ({{ auth.user()?.role }})</span>
            <button class="btn small ghost" (click)="logout()">خروج</button>
          } @else {
            <a routerLink="/login" routerLinkActive="active">دخول</a>
            <a class="btn small" routerLink="/register">حساب جديد</a>
          }
        </nav>
      </div>
    </header>

    <main class="container">
      <router-outlet />
    </main>

    <footer class="footer">
      <div class="container">
        <p>DevAcademy — منصة تعليمية مبنية بـ Angular في الفرونت و.NET 8 Clean Architecture + EF Core + SQL Server في الباك</p>
        <p>
          حالة الباك إند:
          @if (api.apiOnline() === true) { <span class="done-badge">متصل ✔</span> }
          @else if (api.apiOnline() === false) { <span style="color:var(--warn)">غير متصل — يعمل المحتوى الاحتياطي المدمج</span> }
          @else { جاري الفحص... }
        </p>
      </div>
    </footer>
  `,
})
export class AppComponent implements OnInit {
  auth = inject(AuthService);
  api = inject(ApiService);
  private progress = inject(ProgressService);
  private router = inject(Router);

  ngOnInit(): void {
    // استعادة الجلسة من HttpOnly Cookie إن وُجدت
    this.auth.restoreSession().subscribe(ok => {
      if (ok) this.progress.syncFromServer();
    });
  }

  logout(): void {
    this.auth.logout().subscribe(() => this.router.navigate(['/']));
  }
}
