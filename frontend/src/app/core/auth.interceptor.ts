import { HttpErrorResponse, HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { catchError, switchMap, throwError } from 'rxjs';
import { AuthService } from './auth.service';

/**
 * يلزق الـ Access Token في كل طلب، وعند 401 يجدد الجلسة مرة واحدة
 * ويعيد الطلب الأصلي بالتوكن الجديد من غير ما المستخدم يحس.
 */
export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(AuthService);
  const token = auth.accessToken();
  const isAuthCall = req.url.includes('/auth/');

  const authed = token && !isAuthCall
    ? req.clone({ setHeaders: { Authorization: `Bearer ${token}` } })
    : req;

  return next(authed).pipe(
    catchError((err: HttpErrorResponse) => {
      if (err.status === 401 && !isAuthCall && token) {
        return auth.refresh().pipe(
          switchMap(ok => {
            if (!ok) return throwError(() => err);
            return next(req.clone({
              setHeaders: { Authorization: `Bearer ${auth.accessToken()}` },
            }));
          }),
        );
      }
      return throwError(() => err);
    }),
  );
};
