"""
Динамічний workflow для виробництва уроків курсу через run_workflow.

Запускається через інструмент run_workflow з Args:
{
    "batches": [
        ["modules/00-intro/00.01-course-map.md", ...],
        ["modules/01-foundations/01.03-history.md", ...]
    ]
}

Для кожного уроку:
1. Researcher + Author: верифікує факти через search_web, пише research/NN.MM-slug.md,
   пише глибокий урок у modules/NN-slug/NN.MM-slug.md, перевіряє через tools/check_lesson.py.
2. Reviewer (окремий агент зі свіжим контекстом): перевіряє факти через search_web,
   глибину, структуру, мову, запускає check_lesson.py і дає вердикт APPROVE / REVISE.
3. Якщо REVISE — Author виправляє зауваження (1 ітерація), Reviewer підтверджує.
4. При APPROVE скрипт фіксує статус <!-- status: done -->.
"""
import re
from pathlib import Path

ROOT = Path("/home/volodymyr/PycharmProjects/rag-course")
STATUS_RE = re.compile(r"<!--\s*status:\s*\w+\s*-->")

DRAFT_SCHEMA = {
    "type": "object",
    "properties": {
        "lesson_path": {"type": "string"},
        "research_path": {"type": "string"},
        "words": {"type": "integer"},
        "check_passed": {"type": "boolean"},
        "new_terms": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "uk": {"type": "string"},
                    "en": {"type": "string"},
                    "definition": {"type": "string"},
                },
                "required": ["uk", "en", "definition"],
            },
        },
        "new_sources": {"type": "array", "items": {"type": "string"}},
        "notes": {"type": "string"},
    },
    "required": ["lesson_path", "research_path", "words", "check_passed", "new_terms", "new_sources"],
}

REVIEW_SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["APPROVE", "REVISE"]},
        "check_passed": {"type": "boolean"},
        "critical_issues": {"type": "array", "items": {"type": "string"}},
        "important_improvements": {"type": "array", "items": {"type": "string"}},
        "summary": {"type": "string"},
    },
    "required": ["verdict", "check_passed", "critical_issues", "important_improvements", "summary"],
}


def set_lesson_status(lesson_rel: str, new_status: str) -> None:
    p = ROOT / lesson_rel
    text = p.read_text(encoding="utf-8")
    if STATUS_RE.search(text):
        text = STATUS_RE.sub(f"<!-- status: {new_status} -->", text, count=1)
    else:
        text = f"<!-- status: {new_status} -->\n" + text
    p.write_text(text, encoding="utf-8")


async def process_lesson(lesson_rel: str) -> dict:
    lesson_path = ROOT / lesson_rel
    slug_name = lesson_path.name  # e.g. 01.01-llm-recap.md
    lesson_id = slug_name.split("-")[0]  # e.g. 01.01
    research_rel = f"research/{slug_name}"
    research_path = ROOT / research_rel
    is_intro = "00-intro" in lesson_rel
    word_target = "3 500–5 500 слів" if is_intro else "6 500–10 000 слів"

    author = agent(
        prompt=(
            f"Ти — Researcher і Author україномовного теоретичного курсу з RAG (корінь: {ROOT}). "
            f"Твоє завдання — максимально глибоко опрацювати і написати ЛИШЕ ОДИН урок: `{lesson_rel}` "
            f"та його research-нотатки `{research_rel}`.\n"
            f"НЕ редагуй інші файли (glossary.md, bibliography.md, SYLLABUS.md, інші уроки) і НЕ запускай scaffold.py."
        ),
        role=f"Author {lesson_id}",
        workspace="inherit",
    )

    reviewer = agent(
        prompt=(
            f"Ти — незалежний суворий Reviewer курсу з RAG (корінь: {ROOT}). "
            f"Перевіряєш урок `{lesson_rel}` і нотатки `{research_rel}`. "
            f"НІЧОГО не редагуй у файлах — поверни лише об'єктивний структурований звіт."
        ),
        role=f"Reviewer {lesson_id}",
        workspace="inherit",
    )

    try:
        draft_prompt = f"""Виконай повний цикл Research + Writing для уроку `{lesson_rel}`.

### Крок 1. Прочитай стандарти та контекст
Прочитай файли:
- `{ROOT}/AGENTS.md`
- `{ROOT}/agents/researcher.md`
- `{ROOT}/agents/author.md`
- `{ROOT}/STYLE_GUIDE.md`
- `{ROOT}/templates/LESSON_TEMPLATE.md`
- `{ROOT}/SYLLABUS.md` (щоб знати межі сусідніх уроків і точні відносні шляхи для перехресних посилань)
- `{ROOT}/appendices/glossary.md`
- `{ROOT}/appendices/bibliography.md`
- Заготовку уроку: `{lesson_path}`

### Крок 2. Research (верифікація фактів і свіжість 2025–2026)
- Проведи 4–8 цілеспрямованих веб-пошуків (`search_web`) по ключових статтях, цифрах, бенчмарках і розвитку теми у 2025–2026 роках.
- Запиши структуровані нотатки у `{research_path}` за форматом з `agents/researcher.md` (мінімум 8 джерел, мінімум 4 першоджерела, верифіковані факти `[F1]..[Fn]` з джерелами та умовами експериментів).
- Жодних вигаданих цифр, авторів чи дат!

### Крок 3. Написання уроку (максимальна глибина)
- Повністю заміни `{lesson_path}` глибоким текстом за `templates/LESSON_TEMPLATE.md` і `STYLE_GUIDE.md`.
- Обов'язковий цільовий обсяг: **{word_target}** (жодної «води» — кожен абзац дає механізм, причину, наслідок, розрахунок або приклад).
- Обов'язкові елементи:
  - Перший рядок: `<!-- status: draft -->`
  - Шапка з `Актуально на: 2026-12`, пререквізитами (перевірені відносні шляхи!) та часом читання.
  - Мінімум 2–3 валідні Mermaid-діаграми (вузли з дужками/спецсимволами обов'язково в лапках!).
  - Мінімум 2–3 змістовні порівняльні таблиці.
  - Детальний покроковий **Розібраний приклад** (числовий розрахунок, трасування реального запиту або кейс відмови → рішення).
  - Явні trade-off'и, ≥ 8 кращих практик (із поясненням *чому*), ≥ 6 антипатернів (із поясненням *чому* та *як виправити*).
  - Розділ «Критична оцінка» та «Глибоке занурення» (математика/алгоритмічні деталі).
  - Мінімум 8 питань для самоперевірки різних рівнів із розгорнутими відповідями у `<details><summary>Відповідь</summary>...</details>`.
  - Мінімум 6–10 верифікованих джерел у розділі `## Джерела` з посиланнями `[1]`, `[2]` у тексті.
  - Пиши файл у 2–3 прийоми (`write_file(Overwrite=True)` для першої частини, потім `write_file(Append=True)` для продовження), щоб не обрізати текст.

### Крок 4. Автоматична перевірка
- Запусти `python3 {ROOT}/tools/check_lesson.py {lesson_path}` через `run_command`.
- Якщо є будь-які `FAIL` (мало слів, биті посилання, замало діаграм/таблиць/відповідей/джерел) — ДОПИШИ/ВИПРАВ і повтори перевірку до `PASS`.

Поверни результат через `finish` зі списком нових термінів (для глосарію) і нових джерел (для бібліографії).
"""
        draft_res = await author(draft_prompt, DRAFT_SCHEMA)
        log(f"[{lesson_id}] Draft ready: {draft_res['words']} words, check_passed={draft_res['check_passed']}")

        review_prompt = f"""Проведи сувору незалежну рецензію уроку `{lesson_rel}`.

1. Прочитай `{ROOT}/AGENTS.md`, `{ROOT}/agents/reviewer.md`, `{ROOT}/STYLE_GUIDE.md`, `{ROOT}/SYLLABUS.md`.
2. Прочитай `{lesson_path}` повністю (якщо файл довгий — читай частинами через `StartLine`/`EndLine`) та `{research_path}`.
3. Запусти `python3 {ROOT}/tools/check_lesson.py {lesson_path}` через `run_command`.
4. Вибірково перевір мінімум 5 ключових фактичних тверджень (цифри, дати, авторів, результати статей) через `search_web`.
5. Оціни глибину, точність, повноту щодо плану, відсутність дублювання сусідніх уроків, якість розібраного прикладу, діаграм, відповідей на питання та літературну українську мову.
6. Винеси вердикт:
   - `APPROVE` — лише якщо `check_lesson.py` дав `PASS` і немає критичних помилок (фактичних, логічних, структурних чи прогалин глибини).
   - `REVISE` — якщо є критичні зауваження; перелічи їх конкретно з вказівкою розділу і як виправити.

Поверни результат через `finish`.
"""
        review_res = await reviewer(review_prompt, REVIEW_SCHEMA)
        log(f"[{lesson_id}] Review 1: {review_res['verdict']} (critical={len(review_res['critical_issues'])})")

        if review_res["verdict"] != "APPROVE":
            revise_prompt = f"""Reviewer повернув вердикт REVISE для `{lesson_rel}`.

### Критичні зауваження (ОБОВ'ЯЗКОВО виправити всі):
{chr(10).join(f"- {x}" for x in review_res['critical_issues']) or "- (немає)"}

### Важливі покращення (врахуй за можливості):
{chr(10).join(f"- {x}" for x in review_res['important_improvements']) or "- (немає)"}

### Підсумок рецензента:
{review_res['summary']}

1. Якщо є фактичні зауваження — перевір через `search_web` та онови також `{research_path}`.
2. Внеси всі необхідні правки в `{lesson_path}` (`edit_file` / `write_file`).
3. Запусти `python3 {ROOT}/tools/check_lesson.py {lesson_path}` і переконайся в `PASS`.
4. Поверни оновлений результат через `finish`.
"""
            draft_res = await author(revise_prompt, DRAFT_SCHEMA)
            log(f"[{lesson_id}] Revised: {draft_res['words']} words, check_passed={draft_res['check_passed']}")

            recheck_prompt = f"""Author вніс правки в `{lesson_rel}` за твоїми зауваженнями.
1. Перечитай змінені розділи `{lesson_path}` та запусти `python3 {ROOT}/tools/check_lesson.py {lesson_path}`.
2. Переконайся, що всі критичні зауваження усунуто і не з'явилося нових помилок.
3. Винеси фінальний вердикт `APPROVE` або `REVISE` через `finish`.
"""
            review_res = await reviewer(recheck_prompt, REVIEW_SCHEMA)
            log(f"[{lesson_id}] Review 2: {review_res['verdict']} (critical={len(review_res['critical_issues'])})")

        if review_res["verdict"] == "APPROVE" and review_res["check_passed"]:
            set_lesson_status(lesson_rel, "done")
            final_status = "done"
        else:
            set_lesson_status(lesson_rel, "review")
            final_status = "review"

        return {
            "lesson": lesson_rel,
            "status": final_status,
            "words": draft_res["words"],
            "verdict": review_res["verdict"],
            "critical_issues": review_res["critical_issues"],
            "new_terms": draft_res["new_terms"],
            "new_sources": draft_res["new_sources"],
        }
    except Exception as exc:
        log(f"[{lesson_id}] ERROR: {exc}")
        return {
            "lesson": lesson_rel,
            "status": "error",
            "error": str(exc),
            "words": 0,
            "verdict": "ERROR",
            "critical_issues": [str(exc)],
            "new_terms": [],
            "new_sources": [],
        }
    finally:
        del author
        del reviewer


batches = args.get("batches", [])
all_results = []
for b_idx, batch in enumerate(batches, 1):
    phase(f"Batch {b_idx} ({len(batch)} lessons)")
    log(f"Starting batch {b_idx}: {batch}")
    res = await parallel(batch, process_lesson)
    all_results.extend(res)
    for r in res:
        log(f"  -> {r['lesson']}: status={r['status']} words={r['words']} verdict={r['verdict']}")

phase("Summary")
done_cnt = sum(1 for r in all_results if r["status"] == "done")
log(f"Finished {done_cnt}/{len(all_results)} lessons as DONE.")
import json
print(json.dumps(all_results, ensure_ascii=False, indent=2))
