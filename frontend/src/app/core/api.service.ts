import { HttpClient } from '@angular/common/http';
import { inject, Injectable, signal } from '@angular/core';
import { catchError, from, map, Observable, timeout } from 'rxjs';
import { environment } from '../../environments/environment';
import { AiTool, ContentBundle, InterviewQuestion, Lesson, LessonListItem, Stats, Track } from './models';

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

  // المحتوى الاحتياطي كبير (مرجع كامل) فيتحمل كـ Chunk منفصل عند الحاجة فقط،
  // بدل ما يضخم الـ Bundle الأولي اللي كل زائر بيحمله
  private fallbackBundle?: Promise<ContentBundle>;
  private loadFallback(): Promise<ContentBundle> {
    this.fallbackBundle ??= import('./content-fallback').then(m => m.FALLBACK_CONTENT);
    return this.fallbackBundle;
  }

  private get<T>(path: string, fallback: (content: ContentBundle) => T): Observable<T> {
    return this.http.get<T>(`${this.base}${path}`).pipe(
      timeout(4000),
      map(data => { this.apiOnline.set(true); return data; }),
      catchError(() => {
        this.apiOnline.set(false);
        return from(this.loadFallback()).pipe(map(fallback));
      }),
    );
  }

  getTracks(): Observable<Track[]> {
    return this.get('/tracks', content =>
      content.tracks.map(t => ({
        ...t,
        lessonCount: content.lessons.filter(l => l.trackSlug === t.slug).length,
      })));
  }

  getLessons(track?: string): Observable<LessonListItem[]> {
    const query = track ? `?track=${encodeURIComponent(track)}` : '';
    return this.get(`/lessons${query}`, content =>
      content.lessons
        .filter(l => !track || l.trackSlug === track)
        .map(({ body, keyPoints, codeTitle, code, exercise, sections, comparison, prerequisites, ...item }) => item));
  }

  getLesson(slug: string): Observable<Lesson | null> {
    return this.get<Lesson | null>(`/lessons/${encodeURIComponent(slug)}`, content =>
      content.lessons.find(l => l.slug === slug) ?? null);
  }

  searchLessons(term: string): Observable<LessonListItem[]> {
    return this.get(`/lessons/search?q=${encodeURIComponent(term)}`, content => {
      const t = term.trim().toLowerCase();
      const rank = (l: Lesson) =>
        l.title.toLowerCase().includes(t) ? 0
        : l.summary.toLowerCase().includes(t)
          || l.tags.some(tag => tag.toLowerCase().includes(t)) ? 1
        : l.keyPoints.some(k => k.toLowerCase().includes(t))
          || l.body.some(b => b.toLowerCase().includes(t))
          || (l.sections ?? []).some(sec =>
              sec.title.toLowerCase().includes(t)
              || sec.explanation.toLowerCase().includes(t)) ? 2
        : -1;
      return content.lessons
        .map(l => ({ l, r: rank(l) }))
        .filter(x => x.r >= 0)
        .sort((a, b) => a.r - b.r)
        .slice(0, 30)
        .map(({ l }) => {
          const { body, keyPoints, codeTitle, code, exercise, sections, comparison, prerequisites, ...item } = l;
          return item;
        });
    });
  }

  getQuestions(topic?: string, level?: string): Observable<InterviewQuestion[]> {
    const params = new URLSearchParams();
    if (topic) params.set('topic', topic);
    if (level) params.set('level', level);
    const query = params.toString() ? `?${params}` : '';
    return this.get(`/interview${query}`, content =>
      content.questions.filter(q =>
        (!topic || q.topic === topic) && (!level || q.level === level)));
  }

  getAiTools(): Observable<AiTool[]> {
    return this.get('/ai-tools', content => content.aiTools);
  }

  getStats(): Observable<Stats> {
    return this.get('/stats', content => ({
      tracks: content.tracks.length,
      lessons: content.lessons.length,
      questions: content.questions.length,
      aiTools: content.aiTools.length,
      totalMinutes: content.lessons.reduce((sum, l) => sum + l.minutes, 0),
    }));
  }
}
