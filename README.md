# RAG: Повний теоретичний курс

**Retrieval-Augmented Generation від фундаменту до агентних систем — кращі практики та сучасні підходи (стан на грудень 2026).**

| | |
|---|---|
| 📚 Обсяг | 8 частин · 24 модулі · 132 уроки |
| 🎯 Формат | Теоретичний курс: концепції, архітектури, trade-off'и, кращі практики |
| 🗺️ Програма | [SYLLABUS.md](SYLLABUS.md) |
| 🔍 Аналіз тем | [TOPICS_ANALYSIS.md](TOPICS_ANALYSIS.md) |
| 🛠️ План створення | [COURSE_PLAN.md](COURSE_PLAN.md) |

---

## Структура курсу

| Частина | Модулі |
|---------|--------|
| **I. Фундамент** | [00 Вступ](modules/00-intro/README.md) · [01 LLM і місце RAG](modules/01-foundations/README.md) · [02 Інформаційний пошук](modules/02-information-retrieval/README.md) |
| **II. Дані та індексація** | [03 Збір і парсинг](modules/03-ingestion-parsing/README.md) · [04 Chunking](modules/04-chunking/README.md) · [05 Ембединги](modules/05-embeddings/README.md) · [06 Векторні індекси й БД](modules/06-vector-indexes-databases/README.md) |
| **III. Пошук і ранжування** | [07 Стратегії пошуку](modules/07-retrieval-strategies/README.md) · [08 Трансформація запитів](modules/08-query-understanding/README.md) · [09 Reranking і стиснення](modules/09-reranking-compression/README.md) |
| **IV. Генерація** | [10 Контекст-інжиніринг](modules/10-context-engineering-generation/README.md) · [11 Достовірність](modules/11-faithfulness-hallucinations/README.md) |
| **V. Просунуті архітектури** | [12 Патерни](modules/12-advanced-patterns/README.md) · [13 GraphRAG](modules/13-graphrag/README.md) · [14 Агентний RAG](modules/14-agentic-rag/README.md) · [15 Мультимодальний](modules/15-multimodal-rag/README.md) · [16 Спеціалізований](modules/16-specialized-rag/README.md) |
| **VI. Оцінювання й оптимізація** | [17 Оцінювання](modules/17-evaluation/README.md) · [18 Оптимізація](modules/18-optimization-training/README.md) |
| **VII. Продакшн** | [19 Системний дизайн](modules/19-system-design/README.md) · [20 Безпека](modules/20-security-governance/README.md) · [21 LLMOps](modules/21-observability-llmops/README.md) |
| **VIII. Фронтир і підсумок** | [22 Фронтир](modules/22-frontier/README.md) · [23 Кейси](modules/23-capstone-case-studies/README.md) |

## Граф залежностей модулів

```mermaid
flowchart TD
    M01["01 Фундамент"] --> M02["02 IR"]
    M01 --> M03["03 Парсинг"]
    M03 --> M04["04 Chunking"]
    M02 --> M05["05 Ембединги"]
    M04 --> M05
    M05 --> M06["06 Індекси й БД"]
    M02 --> M07["07 Стратегії пошуку"]
    M06 --> M07
    M07 --> M08["08 Запити"]
    M07 --> M09["09 Reranking"]
    M09 --> M10["10 Контекст і генерація"]
    M10 --> M11["11 Достовірність"]
    M02 --> M17["17 Оцінювання"]
    M11 --> M17
    M11 --> M12["12 Патерни"]
    M12 --> M13["13 GraphRAG"]
    M12 --> M14["14 Агентний RAG"]
    M05 --> M15["15 Мультимодальний"]
    M08 --> M16["16 Спеціалізований"]
    M17 --> M18["18 Оптимізація"]
    M10 --> M19["19 Системний дизайн"]
    M19 --> M20["20 Безпека"]
    M19 --> M21["21 LLMOps"]
    M17 --> M21
    M14 --> M22["22 Фронтир"]
    M13 --> M23["23 Кейси"]
    M14 --> M23
    M20 --> M23
    M21 --> M23
```

## Траєкторії навчання

| Траєкторія | Для кого | Модулі |
|------------|----------|--------|
| 🎯 **Core** | Усі — мінімально необхідне | 00, 01, 02, 04, 05, 07, 09, 10, 11, 17 |
| ⚙️ **Production Engineer** | Хто будує й підтримує RAG | Core + 03, 06, 08, 18, 19, 20, 21 |
| 🏛️ **Architect** | Хто проєктує платформи та обирає підходи | Core + 06, 12, 13, 14, 15, 19, 20, 23 |
| 🔬 **Researcher** | Хто стежить за фронтиром | Core + 05 (повністю), 12, 13, 14, 18, 22 |

## Легенда

- Зрілість підходу: 🟢 **Stable** — перевірена практика · 🟡 **Emerging** — активно впроваджується · 🔴 **Experimental** — дослідницький фронтир
- Статус уроку: ⬜ planned · 🔎 research · ✍️ draft · 👀 review · ✅ done

## Структура репозиторію

```
rag-course/
├── README.md              ← ви тут
├── SYLLABUS.md            ← повна програма зі статусами (генерується)
├── TOPICS_ANALYSIS.md     ← аналіз і обґрунтування тем
├── COURSE_PLAN.md         ← план створення курсу
├── STYLE_GUIDE.md         ← правила написання
├── AGENTS.md              ← головна інструкція для AI-агентів
├── agents/                ← рольові інструкції (researcher, author, reviewer, editor)
├── research/              ← верифіковані research-нотатки по уроках
├── templates/
│   └── LESSON_TEMPLATE.md ← шаблон уроку
├── appendices/
│   ├── glossary.md        ← глосарій
│   └── bibliography.md    ← ключові джерела
├── modules/
│   └── NN-slug/
│       ├── README.md      ← огляд модуля (генерується)
│       └── NN.MM-slug.md  ← уроки
└── tools/
    ├── syllabus.py        ← єдине джерело правди про структуру
    ├── scaffold.py        ← генератор структури та SYLLABUS
    └── check_lesson.py    ← автоматична перевірка метрик і посилань уроку
```

## Робота зі структурою

```bash
# змінили tools/syllabus.py або статуси уроків → оновити структуру і прогрес
python3 tools/scaffold.py
```

Генератор не перезаписує вже написані уроки — лише створює відсутні заготовки та оновлює README модулів і `SYLLABUS.md`.
