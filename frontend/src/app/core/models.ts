export interface Track {
  slug: string; name: string; icon: string; color: string;
  tagline: string; description: string; sortOrder: number; lessonCount?: number;
}

export interface LessonListItem {
  id: number; trackSlug: string; slug: string; title: string; level: string;
  group: string; minutes: number; summary: string; tags: string[]; sortOrder: number;
}

export interface LessonSection {
  title: string; explanation: string; example: string; mistake: string;
}

export interface Comparison {
  title: string; headers: string[]; rows: string[][];
}

export interface Lesson extends LessonListItem {
  body: string[]; keyPoints: string[]; codeTitle: string; code: string; exercise: string;
  sections?: LessonSection[]; comparison?: Comparison | null;
  prerequisites?: string[];
}

export interface InterviewQuestion {
  id: number; topic: string; level: string; question: string; answer: string; tip: string;
  detail?: string; example?: string; followUps?: string[];
  sortOrder?: number;
}

export interface AiTool {
  id: number; name: string; category: string; bestFor: string;
  howToUse: string; promptExample: string; caution: string; sortOrder?: number;
}

export interface Stats {
  tracks: number; lessons: number; questions: number; aiTools: number; totalMinutes: number;
}

export interface User { id: number; name: string; email: string; role: string; }

export interface AuthResponse {
  user: User; accessToken: string; accessTokenExpiresAtUtc: string;
}

/** شكل المحتوى الاحتياطي المدمج (نفس شكل ردود الـ API تقريبًا). */
export interface ContentBundle {
  tracks: Track[];
  lessons: Lesson[];
  questions: InterviewQuestion[];
  aiTools: AiTool[];
}

/** مستويات التعلم الموحدة في المنصة كلها، من بداية الطريق للقيادة. */
export const LEVELS = [
  { value: 'Fresh', label: 'Fresh — بداية الطريق' },
  { value: 'Junior', label: 'Junior — مبتدئ' },
  { value: 'Mid', label: 'Mid — متوسط' },
  { value: 'Senior', label: 'Senior — متقدم' },
  { value: 'Lead', label: 'Lead — قيادي' },
];
export const levelLabel = (level: string) =>
  LEVELS.find(l => l.value === level)?.label ?? level;

export interface GlossaryTerm {
  term: string; arabic: string; definition: string; related: string;
}
export interface QuizQuestion {
  q: string; options: string[]; answer: number; explain: string;
}
export interface LearningPath {
  slug: string; title: string; goal: string; level: string;
  description: string; lessons: string[];
}
