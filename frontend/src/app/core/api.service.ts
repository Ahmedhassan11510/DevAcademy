import { HttpClient } from '@angular/common/http';
import { inject, Injectable, signal } from '@angular/core';
import { catchError, map, Observable, of, timeout } from 'rxjs';
import { environment } from '../../environments/environment';
import { FALLBACK_CONTENT } from './content-fallback';
import { AiTool, InterviewQuestion, Lesson, LessonListItem, Stats, Track } from './models';

/**
 * يجلب المحتوى من الباك إند (.NET API).
 * لو الباك إند مش شغال، يرجع لمحتوى احتياطي مدمج فالموقع يفضل شغال للعرض والتعلم.
 */
@Injectable({ providedIn: 'root' })
export class ApiService {
  private http = inject(HttpClient);
  private base = environment.apiUrl;

  /** هل آخر طلب وصل للباك إند فعلًا؟ يظهر في الواجهة كمؤشر حالة. */
  apiOnline = signal<boolean | null>(null);

  private get<T>(path: string, fallback: () => T): Observable<T> {
    return this.http.get<T>(`${this.base}${path}`).pipe(
      timeout(4000),
      map(data => { this.apiOnline.set(true); return data; }),
      catchError(() => { this.apiOnline.set(false); return of(fallback()); }),
    );
  }

  getTracks(): Observable<Track[]> {
    return this.get('/tracks', () =>
      FALLBACK_CONTENT.tracks.map(t => ({
        ...t,
        lessonCount: FALLBACK_CONTENT.lessons.filter(l => l.trackSlug === t.slug).length,
      })));
  }

  getLessons(track?: string): Observable<LessonListItem[]> {
    const query = track ? `?track=${encodeURIComponent(track)}` : '';
    return this.get(`/lessons${query}`, () =>
      FALLBACK_CONTENT.lessons
        .filter(l => !track || l.trackSlug === track)
        .map(({ body, keyPoints, codeTitle, code, exercise, ...item }) => item));
  }

  getLesson(slug: string): Observable<Lesson | null> {
    return this.get<Lesson | null>(`/lessons/${encodeURIComponent(slug)}`, () =>
      FALLBACK_CONTENT.lessons.find(l => l.slug === slug) ?? null);
  }

  searchLessons(term: string): Observable<LessonListItem[]> {
    return this.get(`/lessons/search?q=${encodeURIComponent(term)}`, () => {
      const t = term.trim().toLowerCase();
      return FALLBACK_CONTENT.lessons
        .filter(l => l.title.toLowerCase().includes(t)
          || l.summary.toLowerCase().includes(t)
          || l.tags.some(tag => tag.toLowerCase().includes(t)))
        .map(({ body, keyPoints, codeTitle, code, exercise, ...item }) => item);
    });
  }

  getQuestions(topic?: string, level?: string): Observable<InterviewQuestion[]> {
    const params = new URLSearchParams();
    if (topic) params.set('topic', topic);
    if (level) params.set('level', level);
    const query = params.toString() ? `?${params}` : '';
    return this.get(`/interview${query}`, () =>
      FALLBACK_CONTENT.questions.filter(q =>
        (!topic || q.topic === topic) && (!level || q.level === level)));
  }

  getAiTools(): Observable<AiTool[]> {
    return this.get('/ai-tools', () => FALLBACK_CONTENT.aiTools);
  }

  getStats(): Observable<Stats> {
    return this.get('/stats', () => ({
      tracks: FALLBACK_CONTENT.tracks.length,
      lessons: FALLBACK_CONTENT.lessons.length,
      questions: FALLBACK_CONTENT.questions.length,
      aiTools: FALLBACK_CONTENT.aiTools.length,
      totalMinutes: FALLBACK_CONTENT.lessons.reduce((sum, l) => sum + l.minutes, 0),
    }));
  }
}
