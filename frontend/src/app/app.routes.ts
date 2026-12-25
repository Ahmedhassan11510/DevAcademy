import { inject } from '@angular/core';
import { CanActivateFn, Router, Routes } from '@angular/router';
import { map } from 'rxjs';
import { AuthService } from './core/auth.service';

// Guard لتجربة الاستخدام فقط، الحماية الحقيقية في الباك إند بـ [Authorize(Policy="AdminOnly")]
// ينتظر استعادة الجلسة من الكوكي حتى لا يطرد الأدمن عند تحديث صفحة /admin مباشرة
export const adminGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  if (auth.isAdmin()) return true;
  return auth.restoreSession().pipe(
    map(() => (auth.isAdmin() ? true : router.createUrlTree(['/login']))),
  );
};

export const routes: Routes = [
  { path: '', loadComponent: () => import('./pages/home.page').then(m => m.HomePage) },
  { path: 'track/:slug', loadComponent: () => import('./pages/track.page').then(m => m.TrackPage) },
  { path: 'lesson/:slug', loadComponent: () => import('./pages/lesson.page').then(m => m.LessonPage) },
  { path: 'paths', loadComponent: () => import('./pages/paths.page').then(m => m.PathsPage) },
  { path: 'glossary', loadComponent: () => import('./pages/glossary.page').then(m => m.GlossaryPage) },
  { path: 'interview', loadComponent: () => import('./pages/interview.page').then(m => m.InterviewPage) },
  { path: 'ai-tools', loadComponent: () => import('./pages/ai-tools.page').then(m => m.AiToolsPage) },
  { path: 'security', loadComponent: () => import('./pages/security.page').then(m => m.SecurityPage) },
  { path: 'search', loadComponent: () => import('./pages/search.page').then(m => m.SearchPage) },
  { path: 'login', loadComponent: () => import('./pages/login.page').then(m => m.LoginPage) },
  { path: 'register', loadComponent: () => import('./pages/register.page').then(m => m.RegisterPage) },
  { path: 'admin', canActivate: [adminGuard], loadComponent: () => import('./pages/admin.page').then(m => m.AdminPage) },
  { path: '**', redirectTo: '' },
];
