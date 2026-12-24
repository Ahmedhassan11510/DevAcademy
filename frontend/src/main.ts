import { bootstrapApplication } from '@angular/platform-browser';
import { AppComponent } from './app/app.component';
import { appConfig } from './app/app.config';

bootstrapApplication(AppComponent, appConfig).catch(err => {
  const el = document.getElementById('boot-error');
  if (el) el.textContent = 'حدث خطأ أثناء التحميل: ' + (err?.message ?? err);
  console.error(err);
});
