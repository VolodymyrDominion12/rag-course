# Бриф модуля 16 — Спеціалізований RAG: структуровані дані, код, домени, мови, час

> Для Author'ів уроків 16.01–16.05. Станом на 2026-12. Оркестратор/Editor: цей бриф + точкові витяги з глобальних документів; повні SYLLABUS/глосарій перечитувати не потрібно.
> **Головне правило модуля (урок із минулого модуля):** кожен урок має СВОЮ вісь і не переказує сусідів. Осі: 16.01 = тип даних (реляційне/напівструктуроване), 16.02 = представлення артефакту (код), 16.03 = клас вимог (високі ставки), 16.04 = мова, 16.05 = час. Один і той самий кейс (напр. юридична база) у кожному уроці розглядається лише зі своєї осі.

## 1. Межі модуля

**Розкриваємо:**
- Як індексувати й питати дані, що мають форму, але не є прозою: реляційні таблиці, напівструктуровані JSON/CSV/логи, документи зі змішаним текстом+таблицями; семантичний шар як продукт.
- Code RAG: одиниці індексації коду (AST, функція, файл), граф символів/викликів, гібрид lexical-vs-dense-vs-LSP, агентна навігація репозиторієм.
- Доменний RAG як клас вимог: precision критичний, цитата = доказ, аудит і регуляторика, доменна термінологія й онтології, доменні бенчмарки права/медицини/фінансів.
- Багатомовність: крос-мовний пошук, вибір «переклад запиту vs мультимовні ембединги», морфологічно багаті мови, окремо — українська (лематизація для BM25, токенізація, власні eval-набори).
- Темпоральність у конвеєрі: as-of запити, версії фактів без графа, свіжість індексу, TTL/інвалідація, recency-ранжування, дрейф відповідей у часі.

**НЕ розкриваємо (коротко згадати + посилання):**
- Конвеєр Text-to-SQL/Cypher (schema linking, генерація, валідація, виконання, безпека запиту) — це вже детально розписано в [08.06 Структуровані запити](../08-query-understanding/08.06-structured-queries.md); механіку фільтрів за метаданими, self-querying, «час як фільтр» — у [07.02 Фільтрація за метаданими](../07-retrieval-strategies/07.02-metadata-filtering.md); маршрутизацію між індексами — у [07.03 Маршрутизація](../07-retrieval-strategies/07.03-routing.md). У 16.01 беремо лише те, чого там немає: **що саме індексувати зі структури** (схема/каталог/семантичний шар/денормалізовані рядки) і як комбінувати табличний і текстовий канали в одному корпусі.
- Бі-temporalний граф знань, інвалідація ребра, `valid_at`/`invalid_at`, Graphiti/Zep як графова архітектура, пам'ять агента — [13.06 Темпоральні графи знань](../13-graphrag/13.06-temporal-kg.md) і [14.06 Пам'ять агентів](../14-agentic-rag/14.06-agent-memory.md). У 16.05 — темпоральність у **звичайному документному/векторно-реляційному** конвеєрі (без побудови графа); 13.06 згадуємо одним абзацом як «графове рішення тієї ж проблеми».
- Побудова графів знань і Text2Cypher — [13.01–13.05](../13-graphrag/README.md); в 16.01/16.03 граф лише як альтернатива для ієрархій/прецедентів.
- Парсинг PDF/HTML/JSON у текст, VLM-парсинг, quality of extraction — [03.02](../03-ingestion-parsing/03.02-pdf-parsing.md), [03.04 Таблиці та фігури](../03-ingestion-parsing/03.04-tables-figures.md), [03.05 HTML/Markdown/код](../03-ingestion-parsing/03.05-other-formats.md), метадані/збагачення — [03.07](../03-ingestion-parsing/03.07-metadata-enrichment.md). Межа: модуль 03 = «витягнути й підготувати», модуль 16 = «як потім шукати й питати».
- Стратегії chunking (structure-aware, ієрархії) — [04.03](../04-chunking/04.03-structure-aware.md), [04.06](../04-chunking/04.06-hierarchical.md); в 16.02 AST-chunking подається як специфічна для коду варіація, а не повтор загальної теорії.
- Теорію ембедингів, msl/multilingual моделі як клас, fine-tuning ретривера — [05.01](../05-embeddings/05.01-embedding-theory.md), [05.02](../05-embeddings/05.02-modern-models.md), [05.06](../05-embeddings/05.06-embedding-finetuning.md), методика вибору — [05.07](../05-embeddings/05.07-embedding-selection.md); в 16.04 — лише мовно-специфічні наслідки.
- Гібридний пошук і RRF як алгоритми злиття — [07.01](../07-retrieval-strategies/07.01-hybrid-search.md); reranking — [09.01](../09-reranking-compression/09.01-cross-encoders.md); стиснення контексту — [09.04](../09-reranking-compression/09.04-context-compression.md).
- Цитування й атрибуцію як механізм — [10.04](../10-context-engineering-generation/10.04-citations.md); відмову при конфлікті — [10.05](../10-context-engineering-generation/10.05-abstention-conflicts.md); конфлікти знань — [11.02](../11-faithfulness-hallucinations/11.02-knowledge-conflicts.md). В 16.03 обговорюються «доменні вимоги до цитати», а не саме цитування.
- Guardrails, PII, приватність, регулятори як такі — [20.05 Приватність і регуляції](../20-security-governance/20.05-privacy-compliance.md), [20.06 Guardrails](../20-security-governance/20.06-guardrails.md), ACL — [20.04](../20-security-governance/20.04-access-control.md). В 16.03 — лише де домен змінює архітектуру retrieval.
- Оцінювання загалом — [17.01–17.07](../17-evaluation/README.md), датасети — [17.04](../17-evaluation/17.04-datasets.md), бенчмарки — [17.06](../17-evaluation/17.06-eval-tools-benchmarks.md); метрики IR — [02.04](../02-information-retrieval/02.04-ir-metrics.md).
- Життєвий цикл індексу / оновлення — [19.02 Індекс-lifecycle](../19-system-design/19.02-index-lifecycle.md); в 16.05 — логіка коректності «as-of», а не операційний пайплайн реіндексації.
- Мультимодальні графіки/таблиці-як-зображення — [15.03](../15-multimodal-rag/15.03-charts-tables-mm.md); в 16.01 — таблиці-як-дані.

## 2. План уроків

### 16.01 RAG над структурованими і напівструктурованими даними 🟡
Ключові тези:
1. Три класи: суто реляційні (SQL-джерело істини), напівструктуровані (JSON/CSV/логи/e-mail треди), гібридні документи (проза + таблиці). Для кожного — своя одиниця індексації.
2. Різниця «пошук у таблиці» vs «пошук про таблицю»: рядок-як-документ працює лише за малої кардинальності; агрегації й joins недоступні будь-якому similarity-каналу (детерміновано — в 08.06).
3. Семантичний шар / метрика-шар як Retrieval-об'єкт: визначення метрик, join-шляхів, гранулярності індексуються і повертаються в контекст; LLM обирає metric_id, а не пише агрегат (кількісні прирости — перевірити Author за джерелами #2, #3).
4. Enterprise-реальність схеми: величезні сховища (тисячі колонок) ламають schema-linking → потрібен retrieval над каталогом; BIRD-Ent/Spider-Ent показують різке падіння EX проти академічних наборів (цифри 39,1% / 60,5% — перевірити Author за першоджерелом #1).
5. Напівструктуровані дані: плоский chunk руйнує вкладеність; стратегії — skeleton/summary+payload, шляхові префікси (`$.orders[].items[].sku`), захист структурних блоків від розрізання (#14).
6. Гібрид тексту й таблиць в одному корпусі: спільний rank-fusion vs окремі канали + роутинг; єдиний контракт відповіді (число з бази + проза з документа).
7. CSV/Excel-специфіка: типи, одиниці, дати, порожні комірки, «широкі» таблиці → вертикальна візуалізація; оцінка через execution-exactness, не через подібність тексту.
8. Антипатерн-ядра: денормалізація всього в індекс (вибух реіндексації, див. 19.02), відповідь «з head-5 рядків», відсутність фолбека коли SQL не згенеровано.
**Межа:** генерація й валідація SQL-конвеєра → 08.06; фільтри метаданих/self-query → 07.02; таблиці-як-зображення → 15.03; темпоральні версії → 16.05; доменні вимоги → 16.03.

### 16.02 Code RAG 🟡
Ключові тези:
1. Код — окремий клас даних: ідентифікатори, угоджувальна (exact-match) природа запитів, структура важливіша за прозу; «унікальні імена й call graph і є контентом».
2. Одиниці індексації: файл vs функція/клас vs AST-вузол vs слайд-вікно; емпірика показує, що naive text-chunking нижчий за structure-aware (BLAgent, path-augmented AST-chunking — деталі перевірити Author #5).
3. Критика dense-переваги: Repo-Premium (Xue et al., 2026-11) показує, що частина «переваги dense над BM25» — артефакт оцінювання (чанкування на користь dense, тестові файли як gold, старі запити); LLM-розширення ідентифікаторами (generate-then-grep) допомагає BM25 більше, ніж dense (#4). Подати як головну дискусію уроку.
4. Додаткові виміри: граф символів/викликів (LSIF/SCIP-подібні), LSP-навігація, grep/ripgrep як «ретривер»; три способи дістати код і коли що виграє.
5. Гібридна формула: lexical-first для ідентифікаторів + dense для «описів навмання» + структурний/графовий шар для on-demand-розгортки; fuse, не обирати одне (#4, #15).
6. Код-специфічні embedding-моделі (voyage-code-3, code-embeddings тощо): заявлені прирости проти генералістів — тільки з першоджерела вендора, позначити як маркетинг-метрику (перевірити Author #15).
7. Repository-level задачі: completion vs bug localization vs Q&A vs patch generation — різні retrieval-профілі; agent-navigated repos (grep/read/AST tool-calls) як конкурент статичного індексу; межа з 14.02.
8. Cross-file dependencies, generated code, vendored deps, tests-as-noise; актуальність індексу щодо git-гілок і diff-стримів.
9. Оцінка: retrieval nDCG/Recall@k на пулі PR-запитів + end-to-end pass@k/SWE-bench-подібні; застереження про leaderboard-змішування.
**Межа:** теорію агентів не повторювати ([14.01](../14-agentic-rag/14.01-agents-basics.md), [14.02](../14-agentic-rag/14.02-agentic-search.md)); загальний chunking → 04.03; парсинг коду в 03.05; StructuralCoder-подібні роботи — лише як приклад, без копії їхнього related work. Кейс «асистент по кодовій базі» — у 23.04, тут — принципи.

### 16.03 Доменний RAG: право, медицина, фінанси 🟡
Ключові тези:
1. Доменний RAG = не «інший корпус», а **інший клас вимог**: помилка дорого коштує, цитата обов'язкова, відмова краща за вигадку, рішення має бути аудitable.
2. Юридичний: ієрархія норм (закон → стаття → пункт → роз'яснення), прецедентна вага, «семантично схожий текст ≠ чинна норма»; hierarchy-sensitive retrieval (TreeBench-861 — структуру і числа перевірити Author #10); LegalBench-RAG як еталон protocol single-shot retrieval (характеристики корпуса перевірити Author #6).
3. Медичний: гайдлайни vs narrative-literature дають різну точність (мульти-джерельний бенчмарк ~20k QA: structured guidelines > narrative > systematic reviews — цифри перевірити Author #7); traceable evidence ≠ клінічно правильна відповідь (#8); дозові/одиничні помилки, протипоказання.
4. Фінансовий: числа з фінзвітності, period alignment, FinanceBench-подібні задачі; вимога «digit-perfect» цитати й юрисдикційної межі.
5. Доменна термінологія: словники/онтології (ICD-10, MeSH, метрики GAAP/IFRS-подібні — конкретні назви перевірити Author) як query-expansion і як контрольований словник значень для фільтрів (мостить до 07.02).
6. Навчання проти RAG у домені: коли достатньо domain-finetuned embedder (→ [05.06](../05-embeddings/05.06-embedding-finetuning.md)), коли потрібна гібридна архітектура з верифікацією тверджень (#9).
7. Специфіка dynamic RAG у доменах: доменна щільність термінології ламає універсальні ентропійні тригери активного пошуку (Legal-TREND спостереження — перевірити Author #11); подати як контрприклад «FLARE скрізь краще».
8. Compliance-шар: GDPR/HIPAA-подібні вимоги, retention, ACL на рівні документа — одним абзацом + посилання на 20.04/20.05; 16.03 не переказує модуль 20.
9. Критична позиція: доменні SOTA-цифри часто вендорські; вимога незалежного відтворення.
**Межа:** сам механізм цитування → 10.04; abstention/conflict → 10.05, 11.02; guardrails/регулятори → 20.05/20.06; structuring-дані одного домену (фінтаблиці) → 16.01; темпоральна чинність норми (дата набрання/втрати чинності) → 16.05, тут — лише постановка.

### 16.04 Багатомовний і крос-мовний RAG, українська мова 🟡
Ключові тези:
1. Чотири архітектури multilingual RAG: (a) мультимовні ембединги в одному просторі, (b) query translation → англомовний індекс, (c) document translation → монолінвний індекс, (d) окремомовні індекси + роутинг; trade-off'и латентності/cost/якості.
2. Емпірика QT vs CLE: на низькоресурсних мовах переклад запиту часто стабільніший за крос-мовні ембединги; дослідження на Sinhala/Tamil e-government (500 QA-пар, Recall@k; конкретні числа перевірити Author #12) + Indic-дослідження monolingual/multilingual/pivot-сетингів (#13). Обидва — як доказ, що вибір залежить від мови, а не від «модель новіша».
3. Морфологія: флективна мова породжує десятки словоформ одного поняття → BM25 без лематизації втрачає recall; лематизація/стемінг, словники, lemmatizer-помилки як шум; для української — 7 відмінків, вільний порядок слів (українськомовне дослідження RAG з морфологічною нормалізацією — перевірити Author #13a).
4. Токенізація: багатомовні tokenizer'и та their cost for Cyrillic-heavy мови (більше токенів → дорожче/коротше вікно), OOV-ефекти, чому «emoji-tokenizer»-проблема реальна для uk.
5. Практичні стеки для української: candidate multilingual embedders (bge-m3, multilingual-e5, новіші 2026-modелі) + власний eval; ключова теза: **публічні лідерборди не передбачають якість на українській**, потрібен локальний golden set (RTEB/MTEB-uk subset, UNLP-style evaluation — деталі перевірити Author #16).
6. Крос-мовний retrieval у продакшні: mixed-language corpora, code-switching, діалог українською над англомовною документацією; генерація мовою користувача vs мовою джерела.
7. Метадані мови як першокласний фільтр (мова-doc, мова-query) — місток до 07.02; detection мови як точка відмови.
8. Український RAG як громадянська інфраструктура: відкриті накази/законодавство, держпортфелі, own datasets; посилання на реальні українські проєкти без перебільшень (перевірити Author #17).
**Межа:** теорію multilingual-ембедингів і contrastive-навчання не виводити повторно (05.01/05.02); fine-tuning ембединів → 05.06 (тільки згадка); ASR/аудіо-мови → 15.04; доменні словники медіцини/права → 16.03 (тут — мова, не домен).

### 16.05 Темпоральний RAG і свіжість знань 🟡
Ключові тези:
1. Клас питань, де «релевантність» визначається часом: «яка ставка зараз», «що було правдою у X», «коли змінилося», «що застаріло»; розрізнення *as-of* запиту vs *recency*-pref запиту.
2. Чотири таймстемпи одного факту (valid/expired/created/indexed) і чому `created_at` в метаданих — недостатньо; межа з 13.06: тут реалізація без графа (версіонування документів, effective-date колонки, supersession-лінки).
3. Свіжість як сигнал ранжування: half-life prior / recency boost, параметрочутливість, коли буст шкодить (класичне TIR — огляд «TIR and TQA in the Age of LLMs» #18); rule: обов'язковість часу → фільтр, бажаність → буст (мостить до 07.02).
4. FreScO-подібна оцінка reranker'ів у динамічному часі: статичні бенчмарки не ловлять вибір між temporally different pieces of evidence (деталі та автора перевірити Author #18).
5. Lifecycle faithfulness: цитата може бути підтримуючою й водночас застарілою/скасованою; VERA-LIFE-EVAL (8 500 питань, 41 203 versioned evidence pieces — перевірити Author #17) як інструмент вимірювання.
6. Інкрементальна індексація й узгодженість: clock-skew, partial updates, «understood-at» час, чому point-in-time read можливий лише з append-only шаром (операційний бік — 19.02).
7. Time-aware memory layer патерни: four-phase pipeline, date-bounded queries (Dynamic Epistemic Decay — результати подати обережно, независимого відтворення немає; перевірити Author за Zenodo-записом https://zenodo.org/records/19027156).
8. Темпоральна валідність у структурованих даних: SCD Type 2, bi-temporal tables, effective_from/to як join-умова — місток до 16.01 (там — як індексувати, тут — як питати).
9. Типові відмови: «найновіший перемагає» ламає історичні питання; future-dated факти; м'які дедлайни («до березня»).
**Межа:** графова бі-temporal модель, Graphiti/Zep, інвалідація ребер, пам'ять агента → 13.06 і 14.06 (обов'язково явне розмежувальне речення в уроці); TTL/реіндексація як Ops → 19.02; фільтр-механіка → 07.02; конфлікт параметричного знання LLM проти отриманого → [11.02](../11-faithfulness-hallucinations/11.02-knowledge-conflicts.md).

## 3. Спільні джерела (15)

| # | Джерело | URL | Що брати |
|---|---------|-----|----------|
| 1 | *Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge* (EMNLP 2026 Findings) | https://aclanthology.org/2026.findings-emnlp.1971/ | BIRD-Ent/Spider-Ent, DRAG dual-retrieval, >4 000 колонок на запит, EX 39,1% / 60,5% (16.01) |
| 2 | *Evaluating the Impact of a Semantic Layer on LLM-Based Text-to-SQL Accuracy for Enterprise Data Querying* (IEEE, 2026) | https://ieeexplore.ieee.org/document/11627365 | Трикомпонентний semantic layer (glossary / relationship map / metric defs), 4 моделі, 60 питань; точні дельти — перевірити Author (16.01) |
| 3 | Atlan, *Semantic Layer for Text-to-SQL: How It Works and Fails* (2026) | https://atlan.com/know/ai-agent/semantic-layer/semantic-layer-for-text-to-sql/ | compile-route vs grounded-route, MetricFlow, owner/version для кожної метрики (16.01, індустріальний погляд) |
| 4 | Xue et al. (2026). *Embeddings vs. Grep: Rethinking the Dense Advantage in Code Search* (Repo-Premium), arXiv:2611.20455 | https://arxiv.org/abs/2611.20455 | Критика протоколу оцінювання, generate-then-grep, 91 репо, 6 мов, 2022–2026 PR; три рекомендації (16.02 — опорне) |
| 5 | *BLAgent: Agentic RAG for File-Level Bug Localization*, ACM TOSEM (2026-11) | https://dl.acm.org/doi/10.1145/3830238 | path-augmented AST-chunking, чому holistic code-embeddings + naive chunking програють (16.02) |
| 6 | *LegalBench-RAG: A Benchmark for Retrieval-Augmented Generation in the Legal Domain* | https://arxiv.org/abs/2408.10343 | Протокол single-shot retrieval, склад корпуса (ContractNLI/CUAD/MAUD/PrivacyQA, ~6 889 QA) — char-level recall; цифри звірити з paper (16.03) |
| 7 | *Evaluating large language models for evidence-based clinical question answering*, Patterns (2026-03) | https://pmc.ncbi.nlm.nih.gov/articles/PMC13161685/ | >20 000 QA з систематичних оглядів і гайдлайнів; accuracy structured guidelines ≈90% > narrative ≈70% > systematic reviews 50–60% (16.03) |
| 8 | *Authentic Sources, Potentially Unsafe Conclusions: Evidence Traceability Does Not Ensure Clinical Reliability in RAG for Perioperative IBD* (2026) | https://www.tandfonline.com/doi/full/10.2147/JMDH.S640102 | Контрприклад: RAG покращує accuracy нерівномірно, traceability ≠ клінічна надійність (16.03, §Критична оцінка) |
| 9 | *Hybrid Retrieval and Claim Verification: An Empirical Study of Constrained RAG for High-Stakes Professional Domains* (IEEE, 2026-10) | https://ieeexplore.ieee.org/document/11747783 | medical/legal/financial разом: database-native hybrid (RRF) + post-generation claim verification (16.03 — опорне) |
| 10 | *TreeBench-861: A Benchmark for Hierarchy-Sensitive Retrieval over Structured Regulatory Corpora* (Zenodo, 2026-06) | https://zenodo.org/records/20978266 | 861 питання, 5 доменів (tax/finance/legal/medical/compliance), gold structural annotations, parent/override/temporal conditions (16.03, 16.01) |
| 11 | *Legal-TREND: Uncertainty Trend Modeling with Domain-Aware Retrieval for Legal QA* (2026) | https://ieeexplore.ieee.org/document/11557610 | SOTA dynamic RAG (FLARE/DRAGIN/ETC) гірші за retrieval-free на юридичних QA; ентропійні пороги ламаються на термінології (16.03, 12.01-контекст) |
| 12 | *Query Translation vs. Cross-Lingual Embeddings for Sinhala-Tamil E-Government IR* (arXiv 2026) | https://arxiv.org/abs/2608.12820 | QT (Google Translate/NLLB/mBART50) vs CLE (LaBSE/mE5/BGE-M3), 500 QA-пар, human-verified; висновок по моделях — перевірити Author (16.04) |
| 13 | *An Empirical Comparison of Dense, Hybrid, and Reranked Retrieval under Monolingual and Multilingual Embeddings for Indic Languages* (IEEE 2026) | https://ieeexplore.ieee.org/document/11554809 | 9 пайплайнів × 3 сетинги (monolingual/shared-space/pivot), EN/HI/BN/TA — структура експерименту для 16.04 |
| 13a | Денисюк О.М. (2026). *Українськомовна RAG-система з морфологічною нормалізацією та верифікацією фактів*, «Штучний інтелект» 31(2):36–44 | https://jai.in.ua/index.php/архів?paper_num=1734 | Український випадок: 7 відмінків → wordform explosion ламає BM25/TF-IDF; морфонормалізація + fact verification (16.04 — обов'язкове) |
| 14 | *Stop Breaking Your Data: Enhancing RAG Integrity in Enterprise Documents via Heuristic-Based Adaptive Chunking* (Zenodo, 2025-12) | https://zenodo.org/records/17778487 | Deterministic захист структурних блоків (tables/JSON/logs/hierarchies), оцінка на FinanceBench-subset (16.01) |
| 15 | MohamedAbdallah-14, *RAG for Code: Research Survey* (2026-03) + *Retrieval-Augmented Code Generation: A Survey* (Tao et al., arXiv:2510.04905) | https://arxiv.org/abs/2510.04905 | Карта робіт code-RAG, таксономія retrieval modalities; secondary source — використовувати лише для орієнтації, числа — з першоджерел (16.02) |
| 16 | Piryani, Anand & Jatowt (2026). *Temporal Information Retrieval And Question Answering in the Age of LLMs*, tutorial, Companion Proc. WWW 2026 | https://dl.acm.org/doi/10.1145/3774905.3793911 · сайт: https://datascienceuibk.github.io/temporal-ir-qa-tutorial-www2026/ | Ландшафт TIR/TQA: від rule-based/probabilistic priors до LLM/RAG; історична рамка й класифікація типів темпоральних запитів для 16.05 |
| 16a | *It's High Time: A Survey of Temporal Question Answering* (ACL 2026) | https://github.com/DataScienceUIBK/TemporalQA-Survey | Таксономія TQA-датасетів і метрик; репозиторій із курованим списком робіт — джерело для «Як вимірювати» в 16.05 (конкретні датасети звірити з body paper) |
| 17 | *GroundLM 2026: Lifecycle Faithfulness for Grounded RAG — Benchmarks and the Vera-Life Controller* (Qi, Sarti, Fernández, Bisazza) | https://aclanthology.org/2026.groundlm-1.pdf | citation-supported lifecycle error, VERA-LIFE-EVAL (8 500 питань / 41 203 versioned pieces), 6 lifecycle-сетингів (16.05 — опорне) |
| 18 | *FreScO: Factual Recency and Evolving Semantic Conflict* — benchmark rerankers у часі (NAACL-авторська сторінка 2026) | https://aclanthology.org/people/vijai-mohan/unverified/ | Повний citation і метрики — **перевірити Author** за антологією (16.05) |

Опційно (для глибини, всі — з позначкою «перевірити Author»): *Beyond Search Scores: Retrieval Quality, Computational Cost, and LLM Judgment Sensitivity in a Multilingual Research Archive* (Pylypenko, 2026-10, Zenodo https://zenodo.org/records/23602155) — UA-PAR корпус 7 070 файлів, lemma expansion, nDCG@10 0,674 для multilingual-E5; *Graphs RAG at Scale* (LPG+RDF для напівструктурованих, 2026); *Understanding Multi-Structured Documents via LLMs* (ECIR 2026, RAG+preprocessing ≈+5% над MLLM); *AV-SQL: Decomposing Complex Text-to-SQL Queries with Agentic Views* (VLDB vol.20, https://www.vldb.org/pvldb/vol20/p410-nguyen.pdf — Spider 2.0-Snow 70,38% з Gemini-3-Pro, застереження про 3 різні eval-скрипти); *IFIR* (NAACL 2025, instruction-following IR у 4 доменах, https://aclanthology.org/2025.naacl-long.511/).

**Попередження про джерела:** пункти 12, 13, 18 та опційні знайдені через пошукові видачі й частково цитовані третинними джерелами; перед внесенням числових тверджень Author звіряє назву, авторів, рік і метрику за першоджерелом. IEEE/ACM-посилання можуть бути платними — тоді використати DOI + arXiv-версію або прибрати число.

## 4. Ключові терміни для глосарію (за пропозицією Editor)

| Термін (укр.) | Англ. | Коротко |
|---|---|---|
| Семантичний шар | Semantic layer | Шар визначень метрик/вимірів/join-шляхів між питанням і сховищем |
| Крос-мовний пошук | Cross-lingual information retrieval (CLIR) | Пошук документами однією мовою за запитом іншою |
| Переклад запиту | Query translation (QT) | Клас CLIR-стратегії: перекласти запит → шукати в монолінвний індекс |
| Спільний мовний простір | Shared multilingual embedding space | Представлення різних мов в одній метриці |
| Вибух словоформ | Wordform explosion | Десятки форм одного поняття у флективній мові → падіння lexical recall |
| Лематизація | Lemmatization | Зведення словоформи до леми для BM25/індексу |
| As-of запит | Point-in-time / as-of query | Питання про стан знання на заданий момент |
| Час валідності / час транзакції | Valid time / transaction time | Два таймлайни факту (у 13.06 — графова версія) |
| Скасування факту | Supersession / invalidation | Новий факт закриває інтервал старого замість видалення |
| Пріоритет свіжості | Half-life / recency prior | Буст ранжування за давністю документа |
| Lifecycle faithfulness | Lifecycle faithfulness | Підтримка твердження з урахуванням його чинності на цільовий час |
| AST-чанкінг | AST-aware chunking | Сегментація коду за синтаксичним деревом |
| Граф символів | Symbol / call graph | Структурний індекс визначень і викликів у репозиторії |
| Hierarchy-sensitive retrieval | Hierarchy-sensitive retrieval | Пошук із урахуванням ієрархії й override-зв'язків норм |
| Доменна онтологія | Domain ontology / controlled vocabulary | Контрольований словник понять домену для expansion і фільтрів |
| Верифікація тверджень | Claim verification | Постгенераційна перевірка речень відповіді на наявність доказу |

## 5. Перехресні посилання (точні шляхи, усі існують)

- Вхід у модуль: `../15-multimodal-rag/README.md` (попередній модуль), `../07-retrieval-strategies/README.md`
- 16.01 → `../08-query-understanding/08.06-structured-queries.md`, `../07-retrieval-strategies/07.02-metadata-filtering.md`, `../07-retrieval-strategies/07.03-routing.md`, `../03-ingestion-parsing/03.04-tables-figures.md`, `../03-ingestion-parsing/03.05-other-formats.md`, `../19-system-design/19.02-index-lifecycle.md`, `../15-multimodal-rag/15.03-charts-tables-mm.md`, `16.05-temporal-rag.md`
- 16.02 → `../04-chunking/04.03-structure-aware.md`, `../03-ingestion-parsing/03.05-other-formats.md`, `../14-agentic-rag/14.01-agents-basics.md`, `../14-agentic-rag/14.02-agentic-search.md`, `../02-information-retrieval/02.01-classic-ir.md`, `../02-information-retrieval/02.03-learned-sparse.md`, `../05-embeddings/05.02-modern-models.md`, `../12-advanced-patterns/12.04-multi-hop.md`
- 16.03 → `../10-context-engineering-generation/10.04-citations.md`, `../10-context-engineering-generation/10.05-abstention-conflicts.md`, `../11-faithfulness-hallucinations/11.02-knowledge-conflicts.md`, `../20-security-governance/20.04-access-control.md`, `../20-security-governance/20.05-privacy-compliance.md`, `../20-security-governance/20.06-guardrails.md`, `../05-embeddings/05.06-embedding-finetuning.md`, `../07-retrieval-strategies/07.02-metadata-filtering.md`, `16.04-multilingual.md`, `16.05-temporal-rag.md`
- 16.04 → `../05-embeddings/05.01-embedding-theory.md`, `../05-embeddings/05.02-modern-models.md`, `../05-embeddings/05.07-embedding-selection.md`, `../02-information-retrieval/02.01-classic-ir.md`, `../07-retrieval-strategies/07.02-metadata-filtering.md`, `../15-multimodal-rag/15.04-audio-video.md`, `../17-evaluation/17.04-datasets.md`, `16.03-domain-rag.md`
- 16.05 → `../13-graphrag/13.06-temporal-kg.md`, `../14-agentic-rag/14.06-agent-memory.md`, `../07-retrieval-strategies/07.02-metadata-filtering.md`, `../19-system-design/19.02-index-lifecycle.md`, `../11-faithfulness-hallucinations/11.02-knowledge-conflicts.md`, `../09-reranking-compression/09.01-cross-encoders.md`, `16.01-structured-data.md`, `16.03-domain-rag.md`
- Оцінювання скрізь: `../17-evaluation/17.02-eval-metrics.md`, `../17-evaluation/17.06-eval-tools-benchmarks.md`, `../02-information-retrieval/02.04-ir-metrics.md`
- Наступний модуль: `../17-evaluation/README.md`; попередній: `../15-multimodal-rag/README.md`

## 6. Примітки для Author

- Позначки зрілості за SYLLABUS: усі 16.01–16.05 🟡 Emerging; внутрішні 🔴-підтеми (агентний code-navigation, lifecycle-контролери, доменні dynamic-RAG-тригери) подавати з відкритими питаннями.
- Кожне число (EX %, nDCG, розмір бенчмарку, кількість питань) — лише з першоджерела + дата зрізу; leaderboard-позиції позначати «станом на YYYY-MM». Джерела з таблиці вище, позначені «перевірити Author», без звірки в урок **не вносити**.
- Обов'язковий розділ «Межа уроку» на початку (1–3 речення: що тут НЕ розглядається і куди йти) — це пряма вимога після порушення минулого модуля.
- Mermaid-ідеї: 16.01 flowchart «питання → семантичний шар → SQL-канал / векторний канал → fusion»; 16.02 sequenceDiagram агентної навігації grep/LSP/embedding; 16.03 flowtree ієрархії норм; 16.04 flowchart чотирьох мовних архітектур; 16.05 stateDiagram переходу факту active → superseded.
- Не дублювати одне одного в межах модуля: 16.01 = форма даних; 16.02 = код як окремий клас; 16.03 = вимоги високих ставок; 16.04 = мова; 16.05 = час. Якщо тема «на перетину» (напр. темпоральні версії таблиць), її веде урок-власник осі, інший — одна згадка + посилання.
- Обсяг: 6 000–8 000 слів; 16.01 і 16.04 — найнасиченіші (можуть претендувати на якірні), 16.05 тримати чітко поза межами 13.06.
