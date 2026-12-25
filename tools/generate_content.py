# -*- coding: utf-8 -*-
"""Generate content.json + C# seed + TS fallback from content_data.py."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_data import TRACKS, LESSONS, QUESTIONS, AI_TOOLS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_details():
    """شرح مفصّل لكل نقطة + مقارنات + دروس وأسئلة إضافية من tools/details/*.json"""
    details_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "details")
    sections, extra_lessons, questions = {}, [], []
    for name in sorted(os.listdir(details_dir)):
        if not name.endswith(".json"):
            continue
        data = json.load(open(os.path.join(details_dir, name), encoding="utf-8"))
        if name.startswith("new-lessons-"):
            extra_lessons += data["lessons"]
            sections.update(data["details"])
        elif name.startswith("questions-"):
            questions += data
        elif name.startswith("extras-"):
            pass  # قاموس وكويزات ومسارات تعلم: تُولّد منفصلة في extras-data.ts
        else:
            sections.update(data)
    return sections, extra_lessons, questions


# تقسيم كل مسار لمواضيع/أقسام تعليمية مرتبة، ومستوى كل درس
GROUP_ORDER = {
    "foundations": ["البداية من الصفر"],
    "dotnet": ["أساسيات C#", "OOP بالتفصيل", "أساسيات .NET والويب",
               "Entity Framework والأداء", "المعمارية والبنية التحتية", "التشغيل والـ Compile"],
    "angular": ["أساسيات الويب وAngular", "المفاهيم الأساسية", "RxJS", "Forms وHTTP"],
    "ionic": ["أساسيات Ionic", "التنقل والأداء", "التخزين والأمان والإشعارات"],
    "sql": ["أساسيات قواعد البيانات", "الاستعلامات والعلاقات", "التصميم والأداء", "أمان قواعد البيانات"],
    "ai": ["أساسيات الذكاء الاصطناعي", "الأدوات والاستخدام اليومي", "دمج AI في التطبيقات"],
    "architecture": ["أساسيات كتابة الكود", "Design Patterns وDDD",
                     "أنواع المعمارية وهيكلة الكود", "الاختبارات"],
    "security": ["أساسيات السيكيورتي", "الهوية والتوكنات والصلاحيات", "حماية التطبيق"],
    "algorithms": ["هياكل البيانات", "الخوارزميات", "تصميم الأنظمة"],
    "devops": ["الحاويات", "الأتمتة", "النشر", "التشغيل"],
    "projects": ["مشاريع المستوى الأول", "مشاريع المستوى المتوسط", "مشاريع المستوى المتقدم"],
}
LESSON_GROUP = {
    "dotnet-roadmap": "أساسيات .NET والويب", "oop-solid": "OOP بالتفصيل",
    "clean-architecture": "المعمارية والبنية التحتية", "di-lifetimes": "المعمارية والبنية التحتية",
    "async-linq": "Entity Framework والأداء", "ef-core": "Entity Framework والأداء",
    "memory-cache": "Entity Framework والأداء", "middleware-errors": "المعمارية والبنية التحتية",
    "how-code-compiles-runs": "التشغيل والـ Compile", "runtime-types": "التشغيل والـ Compile",
    "angular-roadmap": "المفاهيم الأساسية", "components-signals": "المفاهيم الأساسية",
    "routing-guards": "المفاهيم الأساسية", "http-interceptors": "Forms وHTTP",
    "reactive-forms": "Forms وHTTP", "rxjs-essentials": "RxJS",
    "ionic-roadmap": "أساسيات Ionic", "ionic-navigation": "التنقل والأداء",
    "ionic-storage-security": "التخزين والأمان والإشعارات",
    "ionic-performance": "التنقل والأداء", "ionic-push-native": "التخزين والأمان والإشعارات",
    "sql-roadmap": "الاستعلامات والعلاقات", "joins-groupby": "الاستعلامات والعلاقات",
    "schema-design": "التصميم والأداء", "indexes-plans": "التصميم والأداء",
    "transactions-locking": "التصميم والأداء", "sql-security": "أمان قواعد البيانات",
    "ai-tools-map": "الأدوات والاستخدام اليومي", "prompt-engineering": "الأدوات والاستخدام اليومي",
    "ai-in-editor": "الأدوات والاستخدام اليومي", "ai-api-integration": "دمج AI في التطبيقات",
    "ai-rag-agents": "دمج AI في التطبيقات",
    "jwt-roles": "الهوية والتوكنات والصلاحيات", "refresh-token-rotation": "الهوية والتوكنات والصلاحيات",
    "owasp-top": "حماية التطبيق", "frontend-security": "حماية التطبيق",
    "security-checklist": "حماية التطبيق",
    "design-patterns-creational-structural": "Design Patterns وDDD",
    "design-patterns-behavioral": "Design Patterns وDDD", "domain-driven-design": "Design Patterns وDDD",
    "architecture-styles": "أنواع المعمارية وهيكلة الكود", "code-organization": "أنواع المعمارية وهيكلة الكود",
    "testing-types-pyramid": "الاختبارات", "unit-testing-mock": "الاختبارات",
    "integration-e2e-testing": "الاختبارات",
}
TRACK_OVERRIDE = {"how-code-compiles-runs": "dotnet", "runtime-types": "dotnet"}
LEVEL_MAP = {"مبتدئ": "Junior", "متوسط": "Mid", "متقدم": "Senior"}
LEVEL_OVERRIDE = {
    "architecture-styles": "Lead", "domain-driven-design": "Lead",
    "solid-detailed": "Mid", "oop-interface-abstract-composition": "Mid",
    "csharp-generics-nullable-exceptions": "Mid",
    "design-patterns-creational-structural": "Senior", "design-patterns-behavioral": "Senior",
    "integration-e2e-testing": "Senior",
}


def lesson_group(l):
    return l.get("group") or LESSON_GROUP.get(l["slug"], "عام")


def lesson_level(l):
    if l["slug"] in LEVEL_OVERRIDE:
        return LEVEL_OVERRIDE[l["slug"]]
    if l["track"] == "foundations":
        return "Fresh"
    return LEVEL_MAP.get(l["level"], l["level"])


PREREQUISITES = {
    "variables-data-types": ["what-is-programming"],
    "conditions-loops": ["variables-data-types"],
    "functions-methods": ["conditions-loops"],
    "arrays-collections-basics": ["functions-methods"],
    "how-web-works": ["what-is-programming"],
    "git-github-basics": ["what-is-programming"],
    "csharp-basics-syntax": ["functions-methods"],
    "csharp-collections-strings": ["csharp-basics-syntax", "arrays-collections-basics"],
    "oop-why": ["csharp-basics-syntax"],
    "oop-encapsulation-abstraction": ["oop-why"],
    "oop-inheritance-polymorphism": ["oop-encapsulation-abstraction"],
    "oop-interface-abstract-composition": ["oop-inheritance-polymorphism"],
    "solid-detailed": ["oop-interface-abstract-composition"],
    "dotnet-what-is": ["csharp-basics-syntax", "how-web-works"],
    "aspnet-core-basics": ["dotnet-what-is"],
    "dependency-injection-basics": ["aspnet-core-basics", "oop-interface-abstract-composition"],
    "ef-core-basics": ["aspnet-core-basics", "database-what-is"],
    "ef-core": ["ef-core-basics"],
    "async-linq": ["csharp-collections-strings"],
    "clean-architecture": ["solid-detailed", "dependency-injection-basics"],
    "memory-cache": ["aspnet-core-basics"],
    "redis-distributed-cache": ["memory-cache"],
    "signalr-realtime": ["aspnet-core-basics", "jwt-roles"],
    "background-jobs": ["aspnet-core-basics", "async-linq"],
    "html-css-basics": ["how-web-works"],
    "javascript-basics": ["html-css-basics", "variables-data-types"],
    "typescript-basics": ["javascript-basics"],
    "angular-concepts-basics": ["typescript-basics"],
    "rxjs-observable-subscribe": ["angular-concepts-basics"],
    "ionic-basics-from-zero": ["angular-concepts-basics"],
    "sql-select-basics": ["database-what-is"],
    "sql-crud-basics": ["sql-select-basics"],
    "joins-groupby": ["sql-select-basics"],
    "indexes-plans": ["joins-groupby", "schema-design"],
    "nosql-mongodb": ["database-what-is", "schema-design"],
    "jwt-roles": ["security-basics-from-zero", "aspnet-core-basics"],
    "refresh-token-rotation": ["jwt-roles"],
    "docker-basics": ["git-github-basics", "aspnet-core-basics"],
    "cicd-github-actions": ["docker-basics", "git-github-basics"],
    "deployment-hosting-ssl": ["docker-basics", "how-web-works"],
    "data-structures-essentials": ["arrays-collections-basics"],
    "big-o-complexity": ["data-structures-essentials"],
    "problem-solving-patterns": ["big-o-complexity"],
    "system-design-basics": ["memory-cache", "indexes-plans"],
    "system-design-examples": ["system-design-basics"],
    "project-todo-api": ["aspnet-core-basics", "ef-core-basics"],
    "project-store-fullstack": ["project-todo-api", "angular-concepts-basics", "jwt-roles"],
    "project-chat-realtime": ["project-store-fullstack", "signalr-realtime"],
    "unit-testing-mock": ["testing-types-pyramid", "dependency-injection-basics"],
    "integration-e2e-testing": ["unit-testing-mock"],
}


def normalize_comparison(cmp):
    if not cmp:
        return None
    return {"title": cmp.get("title", ""),
            "headers": cmp.get("headers") or cmp.get("columns") or [],
            "rows": cmp.get("rows", [])}


def bundle():
    sections, extra_lessons, questions = load_details()
    lessons = []
    counters = {}
    all_lessons = LESSONS + extra_lessons
    for l in all_lessons:
        l["track"] = TRACK_OVERRIDE.get(l["slug"], l["track"])
    track_rank = {t["slug"]: i for i, t in enumerate(TRACKS)}
    priority = {slug: i for i, slug in enumerate([
        "what-is-programming", "variables-data-types", "conditions-loops", "functions-methods",
        "arrays-collections-basics", "debugging-thinking", "how-web-works", "git-github-basics",
        "csharp-basics-syntax", "csharp-collections-strings", "csharp-generics-nullable-exceptions",
        "oop-why", "oop-encapsulation-abstraction", "oop-inheritance-polymorphism",
        "oop-interface-abstract-composition", "solid-detailed", "oop-solid",
        "dotnet-what-is", "aspnet-core-basics", "dependency-injection-basics", "ef-core-basics",
        "config-environments-basics", "dotnet-roadmap",
        "html-css-basics", "javascript-basics", "typescript-basics", "angular-concepts-basics",
        "ionic-basics-from-zero", "database-what-is", "sql-select-basics", "sql-crud-basics",
        "security-basics-from-zero", "ai-basics-from-zero", "clean-code-basics",
    ])}
    def sort_key(l):
        groups = GROUP_ORDER.get(l["track"], [])
        group = lesson_group(l)
        return (track_rank.get(l["track"], 99),
                groups.index(group) if group in groups else 99,
                priority.get(l["slug"], 500))
    all_lessons.sort(key=sort_key)  # ترتيب تعليمي: مسار ثم قسم، ثابت داخل القسم
    for l in all_lessons:
        counters[l["track"]] = counters.get(l["track"], 0) + 1
        lessons.append({
            "id": len(lessons) + 1,
            "trackSlug": l["track"], "slug": l["slug"], "title": l["title"],
            "group": lesson_group(l),
            "level": lesson_level(l), "minutes": l["minutes"], "summary": l["summary"],
            "body": l["body"] if isinstance(l["body"], list) else [x for x in l["body"].split("\n\n") if x.strip()],
            "keyPoints": l["points"] if isinstance(l["points"], list) else [l["points"]],
            "codeTitle": l["code_title"], "code": l["code"],
            "exercise": l["exercise"], "tags": l["tags"],
            "sections": sections.get(l["slug"], {}).get("sections", []),
            "comparison": normalize_comparison(sections.get(l["slug"], {}).get("comparison")),
            "prerequisites": PREREQUISITES.get(l["slug"], []),
            "sortOrder": counters[l["track"]],
        })
    return {
        "tracks": [dict(t, sortOrder=i + 1) for i, t in enumerate(TRACKS)],
        "lessons": lessons,
        "questions": [dict(id=i + 1, sortOrder=i + 1, topic=q["topic"], level=q["level"],
                           question=q["q"], answer=q["a"], detail=q.get("detail", ""),
                           example=q.get("example", ""), followUps=q.get("followups", []),
                           tip=q["tip"])
                      for i, q in enumerate(questions or QUESTIONS)],
        "aiTools": [dict(id=i + 1, sortOrder=i + 1, name=t["name"], category=t["category"],
                         bestFor=t["best_for"], howToUse=t["how"],
                         promptExample=t["prompt"], caution=t["caution"])
                    for i, t in enumerate(AI_TOOLS)],
    }


def cs(s):
    return json.dumps(s, ensure_ascii=False)


def csharp_seed(b):
    out = []
    out.append("// <auto-generated> من tools/content_data.py — عدّل المحتوى هناك ثم شغّل tools/generate_content.py")
    out.append("using DevAcademy.Domain.Entities;")
    out.append("")
    out.append("namespace DevAcademy.Infrastructure.Persistence.Seed;")
    out.append("")
    out.append("public static class ContentSeed")
    out.append("{")
    out.append("    public static IReadOnlyList<Track> Tracks => new List<Track>")
    out.append("    {")
    for t in b["tracks"]:
        out.append("        new() { Slug = %s, Name = %s, Icon = %s, Color = %s, Tagline = %s, Description = %s, SortOrder = %d },"
                   % (cs(t["slug"]), cs(t["name"]), cs(t["icon"]), cs(t["color"]),
                      cs(t["tagline"]), cs(t["description"]), t["sortOrder"]))
    out.append("    };")
    out.append("")
    out.append("    public static IReadOnlyList<Lesson> Lessons => new List<Lesson>")
    out.append("    {")
    for l in b["lessons"]:
        out.append("        new() { TrackSlug = %s, Slug = %s, Title = %s, Level = %s, LessonGroup = %s, Minutes = %d,"
                   % (cs(l["trackSlug"]), cs(l["slug"]), cs(l["title"]), cs(l["level"]), cs(l["group"]), l["minutes"]))
        out.append("            Summary = %s," % cs(l["summary"]))
        out.append("            Body = %s," % cs("\n\n".join(l["body"])))
        out.append("            KeyPoints = %s," % cs("\n".join(l["keyPoints"])))
        out.append("            CodeTitle = %s, Code = %s," % (cs(l["codeTitle"]), cs(l["code"])))
        out.append("            Exercise = %s, Tags = %s, SortOrder = %d, IsPublished = true,"
                   % (cs(l["exercise"]), cs(",".join(l["tags"])), l["sortOrder"]))
        out.append("            SectionsJson = %s," % cs(json.dumps(l["sections"], ensure_ascii=False)))
        out.append("            ComparisonJson = %s }," % cs(json.dumps(l["comparison"], ensure_ascii=False)))
    out.append("    };")
    out.append("")
    out.append("    public static IReadOnlyList<InterviewQuestion> Questions => new List<InterviewQuestion>")
    out.append("    {")
    for q in b["questions"]:
        out.append("        new() { Topic = %s, Level = %s, Question = %s, Answer = %s, Detail = %s,"
                   % (cs(q["topic"]), cs(q["level"]), cs(q["question"]), cs(q["answer"]), cs(q["detail"])))
        out.append("            Example = %s, FollowUpsJson = %s, Tip = %s, SortOrder = %d },"
                   % (cs(q["example"]), cs(json.dumps(q["followUps"], ensure_ascii=False)), cs(q["tip"]), q["sortOrder"]))
    out.append("    };")
    out.append("")
    out.append("    public static IReadOnlyList<AiTool> AiTools => new List<AiTool>")
    out.append("    {")
    for t in b["aiTools"]:
        out.append("        new() { Name = %s, Category = %s, BestFor = %s, HowToUse = %s, PromptExample = %s, Caution = %s, SortOrder = %d },"
                   % (cs(t["name"]), cs(t["category"]), cs(t["bestFor"]), cs(t["howToUse"]),
                      cs(t["promptExample"]), cs(t["caution"]), t["sortOrder"]))
    out.append("    };")
    out.append("}")
    return "\n".join(out) + "\n"


def main():
    b = bundle()
    # sanity checks
    slugs = [l["slug"] for l in b["lessons"]]
    assert len(slugs) == len(set(slugs)), "duplicate lesson slug"
    track_slugs = {t["slug"] for t in b["tracks"]}
    assert all(l["trackSlug"] in track_slugs for l in b["lessons"])
    assert all(q["topic"] in track_slugs or q["topic"] == "management" for q in b["questions"])
    assert all(l["sections"] for l in b["lessons"]), "lesson without detailed sections"
    assert all(len(l["sections"]) >= 4 for l in b["lessons"])

    with open(os.path.join(ROOT, "content", "content.json"), "w", encoding="utf-8") as f:
        json.dump(b, f, ensure_ascii=False, indent=2)

    seed_dir = os.path.join(ROOT, "backend", "src", "DevAcademy.Infrastructure", "Persistence", "Seed")
    os.makedirs(seed_dir, exist_ok=True)
    with open(os.path.join(seed_dir, "ContentSeed.cs"), "w", encoding="utf-8") as f:
        f.write(csharp_seed(b))

    ts = ("// <auto-generated> من tools/content_data.py — نسخة احتياطية تعمل لو الباك إند مش شغال\n"
          "import { ContentBundle } from './models';\n\n"
          "export const FALLBACK_CONTENT: ContentBundle = "
          + json.dumps(b, ensure_ascii=False, indent=2) + ";\n")
    with open(os.path.join(ROOT, "frontend", "src", "app", "core", "content-fallback.ts"),
              "w", encoding="utf-8") as f:
        f.write(ts)

    extras_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "details", "extras-glossary-quizzes-paths.json")
    if os.path.exists(extras_path):
        extras = json.load(open(extras_path, encoding="utf-8"))
        lesson_slugs = set(slugs)
        for path in extras.get("paths", []):
            path["lessons"] = [s for s in path["lessons"] if s in lesson_slugs]
        extras["quizzes"] = {k: v for k, v in extras.get("quizzes", {}).items()
                             if k in lesson_slugs}
        ts = ("// <auto-generated> قاموس وكويزات ومسارات تعلم من tools/details/extras-*.json\n"
              "import { GlossaryTerm, LearningPath, QuizQuestion } from './models';\n\n"
              "export const GLOSSARY: GlossaryTerm[] = "
              + json.dumps(extras.get("glossary", []), ensure_ascii=False, indent=2) + ";\n\n"
              "export const QUIZZES: Record<string, QuizQuestion[]> = "
              + json.dumps(extras.get("quizzes", {}), ensure_ascii=False, indent=2) + ";\n\n"
              "export const LEARNING_PATHS: LearningPath[] = "
              + json.dumps(extras.get("paths", []), ensure_ascii=False, indent=2) + ";\n\n"
              "export const PREREQUISITES: Record<string, string[]> = "
              + json.dumps(PREREQUISITES, ensure_ascii=False, indent=2) + ";\n")
        with open(os.path.join(ROOT, "frontend", "src", "app", "core", "extras-data.ts"),
                  "w", encoding="utf-8") as f:
            f.write(ts)
        print("extras: glossary", len(extras.get("glossary", [])),
              "| quizzes", len(extras.get("quizzes", {})),
              "| paths", [(p["slug"], len(p["lessons"])) for p in extras.get("paths", [])])

    from collections import Counter
    print("tracks:", len(b["tracks"]),
          "| lessons:", len(b["lessons"]), dict(Counter(l["trackSlug"] for l in b["lessons"])),
          "| questions:", len(b["questions"]), dict(Counter(q["topic"] + "/" + q["level"] for q in b["questions"])),
          "| aiTools:", len(b["aiTools"]))


if __name__ == "__main__":
    main()
