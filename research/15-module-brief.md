# Бриф модуля 15 — Мультимодальний RAG

> Для Author'ів уроків 15.01–15.04. Станом на 2026-12. Оркестратор/Editor: цей бриф + точкові витяги з глобальних документів; повні SYLLABUS/глосарій перечитувати не потрібно.

## 1. Межі модуля

**Розкриваємо:**
- Як представити позамовні дані (зображення, сторінки, аудіо, відео) в embedding-просторі й як за ними шукати.
- Visual document retrieval: «сторінка як зображення» проти класичного парсингу в текст.
- Робота з графіками/таблицями всередині RAG-конвеєра (пошук + генерація над знайденим).
- Аудіо- та відеоконтент: транскрипція, діаризація, вибір кадрів, сегментація, часові мітки.
- Економіка: storage/latency multi-vector індексів, квантизація, MUVERA/FDE, двостадійний пошук.

**НЕ розкриваємо (коротко згадати + посилання):**
- Теорію single/dense ембедингів, Matryoshka, late interaction на токенах, ColBERT/MUVERA як алгоритми → [05.01](../05-embeddings/05.01-embedding-theory.md), [05.03](../05-embeddings/05.03-matryoshka-quantization.md), [05.04](../05-embeddings/05.04-late-interaction.md); межі single-vector → [05.05](../05-embeddings/05.05-embedding-limits.md).
- ANN-індекси та вибір БД → [06.01–06.06](../06-vector-indexes-databases/README.md) (тут — лише специфіка multi-vector сховищ).
- Парсинг PDF, OCR-новітнього покоління, VLM-парсинг як етап підготовки даних → [03.02](../03-ingestion-parsing/03.02-pdf-parsing.md), [03.03](../03-ingestion-parsing/03.03-vlm-parsing.md), [03.04](../03-ingestion-parsing/03.04-tables-figures.md). Межа: модуль 03 = «витягнути текст», модуль 15 = «навіщо взагалі не витягувати».
- Гібридний пошук і RRF як методи злиття → [07.01](../07-retrieval-strategies/07.01-hybrid-search.md); тут — гібрид *текстового й візуального* індексів як архітектурне рішення.
- Генерація, цитування, відмова, економіка токенів → модулі [10](../10-context-engineering-generation/README.md), [11](../11-faithfulness-hallucinations/README.md).
- Агентний пошук і мультиагентність → [14.02](../14-agentic-rag/14.02-agentic-search.md); в 15.04 агентні відео-пайплайни (VideoAgent, DrVideo) згадувати лише як патерн «query-driven frame selection», без повторення теорії агентів.
- Text-to-SQL / структуровані дані → [16.01](../16-specialized-rag/16.01-structured-data.md); багатомовність/українська → [16.04](../16-specialized-rag/16.04-multilingual.md).
- Метрики пошуку (nDCG, Recall@k) → [02.04](../02-information-retrieval/02.04-ir-metrics.md); оцінювання RAG загалом → [17](../17-evaluation/README.md).

## 2. План уроків

### 15.01 Мультимодальні ембединги 🟡
Тези для Author:
1. Контрастивне навчання «текст–зображення» (CLIP, Radford et al. 2021): два енкодери, спільний простір, InfoNCE-подібна втрата; zero-shot як наслідок.
2. SigLIP: sigmoid-замість-softmax втрата → менша залежність від розміру батча, вища ефективність при фіксованих ресурсах (конкретні цифри — перевірити Author за статтею).
3. Придатність CLIP-подібних просторів для задач «лише зображення»: гіпотеза intra-modal misalignment — і робота CVPR 2026, що її переосмислює («Reevaluating the Intra-Modal Misalignment Hypothesis in CLIP») → подати як спірне питання, а не як встановлений факт.
4. Композиційність: CLIP як «bag-of-words», слабкість у subject/object/attribution; напрямок виправлення через grounding/region-alignment на інференсі (Compositional Image-Text Matching by Grounding Entities, 2025; Revisiting Compositionality in Dual-Encoder VLMs, 2026).
5. Уніфіковані/omnimodal ембедери: jina-embeddings-v4 (3.8B, Qwen2.5-VL backbone, single- і multi-vector режими, task LoRA) — приклад переходу від text-only до text+image.
6. Аудіо-ембединги: CLAP (LAION-Audio-630K) як аналог CLIP для звуку; якість падає на довгих і суб'єктивних описах → FLAM (ICML 2025, покадрова локалізація), Nanami (2025, на базі MLLM). Тут лише окреслення — глибина в 15.04.
7. Правило вибору: біенкодер для масового пошуку зображень за текстом, VLM-багатовекторність для документів.
Межа: жодного ColPali/ViDoRe-глибокого розбору — це 15.02; математика contrastive loss — посилання на 05.01.

### 15.02 Visual document retrieval: ColPali та ін. 🟡
1. Теза модуля (з TOPICS_ANALYSIS #7): сторінку часто вигідніше індексувати як зображення, ніж парсити в текст; що зберігається (layout, кольори, зв'язки) і що втрачає парсинг.
2. ColPali = пізня взаємодія у стилі ColBERT поверх ViT-патчів VLM (PaliGemma-3B + лінійна проекція); MaxSim між векторами запиту й патчів.
3. Бенчмарк ViDoRe v1→v2→v3: версія v3 (2025-11, DR ILLUIN за участі NVIDIA) — 10 датасетів, ~26 000 сторінок, 3 099 human-verified запитів, промислові домени, кілька мов; довгі багатосторінкові документи та запити на синтез інформації як новий клас складності (деталі перевірити Author за статтею).
4. Наступні моделі: ColQwen2.5 (dynamic resolution, PatchMerger), ColSmol-500M (consumer HW), DSE (single-vector screenshot embedding, Ma et al. 2024, + MMRC), VisRAG (VLM-ретривер + VLM-генератор, ICLR 2025; VisRAG 2.0/EVisRAG — evidence-guided multi-image).
5. Llama Nemoretriever ColEmbed (NVIDIA, 2025): VLM Eagle2 + двонаправлена увага + голова ColBERT; Nemotron ColEmbed V2 (2026) — подано як лідер ViDoRe V3 («станом на 2026-01-26, 63.54 за 8 публічних задач» — перевірити Author).
6. Головна ціна: ~1 000 векторів на сторінку → вибух сховища; рішення: пулінг на рівні тайлів (SIGIR '26 workshop), MUVERA/FDE → ANN + другий етап MaxSim, бінарна/int8 квантизація, нативна підтримка багатовекторності в БД (Qdrant, Vespa, Weaviate — із датою зрізу).
7. Індексування без попереднього парсингу прискорює конвеєр (перевага зі статті ColPali), але вартість інференсу вища, ніж у біенкодера.
Межа: теорію late interaction/MUVERA не виводити повторно — посилання на 05.04; графіки/таблиці як контент → 15.03; audio/video → 15.04.

### 15.03 Графіки, таблиці, діаграми 🟡
1. Три стратегії: (a) chart→data extraction у текст/таблицю перед індексацією; (b) індексувати зображення графіка як є; (c) гібрид (обидва індекси + rerank). Вибір за типом запитів.
2. Емпірика: у порівняннях на кшталт MMDocIR SigLIP/DSE/ColPali поводяться по-різному залежно від домену (PlotQA — найслабша ділянка для всіх; конкретні числа перевірити Author за першоджерелом).
3. VLM неточно зчитують графіки: бенчмарки ChartQA/ChartQAPro/EncQA/OneChart, вигадані значення та похибки осей; розрізнення «канонічних» і «неканонічних» графіків зі огляду 2026 року (arXiv 2602.10138).
4. Генерація відповідей над знайденими сторінками: answerer має бути VLM (VisRAG-патерн), інакше візуальна інформація втрачається вдруге.
5. Таблиці: чому плоска текстовіалізація руйнує структуру; коли досить markdown-подання з [03.04](../03-ingestion-parsing/03.04-tables-figures.md), а коли варто зберегти зображення.
6. Практичне ядро: метадані елемента (тип, підпис, сторінка-джерело, bbox) як умова layout-level пошуку (завдання MMDocIR level).
Межа: сам механізм multi-vector retrieval — не повторювати (15.02); побудова реляційних индексів/SQL — 16.01; парсинг-в-текст — 03.04.

### 15.04 Аудіо та відео RAG 🔴
1. Аудіоконвеєр: ASR (Whisper, Radford et al. 2023 — навчання на 680 тис. годин слабкого нагляду; для низькоресурсних мов, включно з українською, — перевірити Author якість Whisper на uk і послатися на [16.04](../16-specialized-rag/16.04-multilingual.md)), діаризація говорців, часові мітки як першокласні метадані для цитування й відтворення.
2. Чому «транскрипт ≠ відео»: текст на екрані й усне мовлення несуть комплементарну інформацію (лекційні відео Video-MMMU — приклад із пошукової видачі, перевірити Author).
3. Відео: рівномірний відбір кадрів не спрацьовує на годинних записах (квадратична увага, бюджет токенів); вибір ключових кадрів під запит; два потоки доказу (візуальні ембединги + пошук транскрипту) — пайплайни 2026 року на кшталт EGAgent/CRAFT як ілюстрації.
4. Патерни: LLoVi (кадри → описи → часове міркування в LLM; ~52,2% на EgoSchema — перевірити Author), VideoAgent (ітеративний пошук кадрів через CLIP, ~8 кадрів на запит), DrVideo (пошук документів за відео), VideoTree (адаптивне дерево представлення). Подати як еволюцію 2024→2026.
5. Нативні відеомовні моделі проти окремого пошуку над відео: компроміс контекстного вікна; де межа «класти все у вікно» — див. [10.07](../10-context-engineering-generation/10.07-long-context-cag.md).
6. Оцінювання: EgoSchema, Video-MME, NExT-QA, MMLongBench-V; обґрунтованість проти правильності цитування таймкодів (Wallat et al. 2025 — перевірити Author).
Межа: теорію агентів — одним реченням із посиланням на [14.01](../14-agentic-rag/14.01-agents-basics.md) і [14.02](../14-agentic-rag/14.02-agentic-search.md); CLIP-ембединги кадрів — 15.01; пам'ять діалогу — [08.05](../08-query-understanding/08.05-conversational.md), [14.06](../14-agentic-rag/14.06-agent-memory.md).

## 3. Спільні джерела (10–15)

| # | Джерело | URL | Що брати |
|---|---------|-----|----------|
| 1 | Radford et al. (2021). *Learning Transferable Visual Models from Natural Language Supervision* (CLIP), ICML | https://proceedings.mlr.press/v139/radford21a.html | Механізм контрастивного навчання, batch 32k, 400M пар (15.01) |
| 2 | Zhai et al. (2023). *Sigmoid Loss for Language Image Pre-Training* (SigLIP), ICCV | https://openaccess.thecvf.com/content/ICCV2023/papers/Zhai_Sigmoid_Loss_for_Language_Image_Pre-Training_ICCV_2023_paper.pdf | SigLIP vs CLIP втрата, batch-size ефекти (15.01) |
| 3 | Faysse et al. (2024/2025). *ColPali: Efficient Document Retrieval with Vision Language Models*, ICLR 2025 | https://arxiv.org/abs/2407.01449 (+ https://huggingface.co/vidore/colpali) | Архітектура, бенчмарк ViDoRe, індексування без попереднього OCR/парсингу (15.02, 15.03) |
| 4 | Yu et al. (2024). *VisRAG: Vision-based Retrieval-augmented Generation on Multi-modality Documents*, ICLR 2025 | https://proceedings.iclr.cc/paper_files/paper/2025/file/3640a1997a4c9571cea9db2c82e1fc35-Paper-Conference.pdf | Патерн «VLM-ретривер + VLM-генератор»; репозиторій hedral-labs/VisRAG (VisRAG 2.0 / EVisRAG) (15.02, 15.03) |
| 5 | Ma et al. (2024). *Unifying Multimodal Retrieval via Document Screenshot Embedding* (DSE) | https://arxiv.org/abs/2406.11251 | Single-vector screenshot-парадигма, MMRC (15.01, 15.02) |
| 6 | ViDoRe V3 (2025), DR ILLUIN — блог + стаття | https://huggingface.co/blog/QuentinJG/introducing-vidore-v3 , https://arxiv.org/abs/2601.08620 | Структура бенчмарку: ~26 000 сторінок / 3 099 запитів, enterprise-домени (15.02, 15.03) |
| 7 | NVIDIA (2025/2026). *Llama Nemoretriever ColEmbed*; картка моделі *Nemotron ColEmbed V2* | https://arxiv.org/abs/2507.05513 , https://huggingface.co/nvidia/nemotron-colembed-vl-8b-v2 | Ланцюжок «VLM → late interaction» у промислових моделях; позиція на ViDoRe V3 (перевірити Author) (15.02) |
| 8 | Günther et al. (2025). *Jina Embeddings v4* | https://jina.ai/news/jina-embeddings-v4-universal-embeddings-for-multimodal-multilingual-retrieval/ | Omnimodal unified encoder, single+multi-vector, LoRA (15.01) |
| 9 | Dhulipala et al. (2024). *MUVERA: Multi-Vector Retrieval via Fixed Dimensional Encodings*, NeurIPS | https://arxiv.org/abs/2405.19504 | FDE-компресія multi-vector, економіка storage (15.02; база в 05.04) |
| 10 | Chang et al. (2025). *MMDocIR: Benchmarking Multi-Modal Retrieval for Long Documents*, EMNLP 2025 | https://aclanthology.org/2025.emnlp-main.1576/ , https://arxiv.org/abs/2501.08828 | Пошук на рівні сторінки проти рівня елемента (layout); порівняння ретриверів (15.03) |
| 11 | *Multimodal Information Fusion for Chart Understanding: A Survey of MLLMs* (2026) | https://arxiv.org/abs/2602.10138 | Карта датасетів графіків (ChartQA/ChartQAPro, PlotQA, OneChart, EncQA) та обмеження MLLM (15.03) |
| 12 | Herzog & Wang (2026). *Reevaluating the Intra-Modal Misalignment Hypothesis in CLIP*, CVPR 2026 | https://cvpr.thecvf.com/virtual/2026/poster/36324 | Спірність тези «CLIP непридатний для image-only задач» (15.01, критична секція) |
| 13 | Wu et al. (2023/2025). *CLAP* (ICASSP 2023) та *FLAM: Frame-Wise Language-Audio Modeling* (ICML 2025) | https://arxiv.org/abs/2211.06687 , https://openreview.net/forum?id=7fQohcFrxG | Текст-аудіо ембединги, LAION-Audio-630K, покадрова локалізація подій (15.04; окреслення в 15.01) |
| 14 | Radford et al. (2023). *Robust Speech Recognition via Large-Scale Weak Supervision* (Whisper), ICML | https://proceedings.mlr.press/v202/radford23a.html | 680k годин, zero-shot robustness (15.04) |
| 15 | Довгі відео: *LLoVi* (2024), *VideoAgent* (2024/25), *DrVideo* (CVPR 2025), *VideoTree* (CVPR 2025); *Rethinking RAG in Long Videos (CARVE)* (2026) | https://arxiv.org/abs/2406.12846 (DrVideo), https://arxiv.org/abs/2606.13141 (CARVE) | Еволюція патернів відбору кадрів і багатопотокового доказу; конкретні accuracy — перевірити Author за оригіналами (15.04) |

Плюс опційно: *Visual RAG at Scale: Tile-Level Spatial Pooling for Efficient Multi-Vector Document Retrieval* (SIGIR '26 workshop) https://dl.acm.org/doi/10.1145/3805712.3808383 — двостадійний пошук майже не втрачає nDCG/Recall@5/10 на корпусі ViDoRe v2 (DOI і формулювання перевірити Author).

Примітка: пункти 9 (MUVERA), 11 (chart-survey), 15 (відео-роботи) знайдені через пошукові видачі й частково цитовані третинними джерелами — перед внесенням чисел в урок Author має звірити назву, рік і метрику за першоджерелом.

## 4. Ключові терміни для глосарію (за пропозицією Editor)

| Термін (укр.) | Англ. | Коротко |
|---|---|---|
| Мультимодальний ембединг | Multimodal embedding | Вектор зображення/сторінки/звуку в просторі, спільному з текстом |
| Подвійний енкодер | Dual encoder | Дубль Bi-encoder (модуль 05) — в глосарії не дублювати, лише перехресна згадка |
| Візуальний пошук документів | Visual document retrieval (VDR) | Пошук за зображеннями сторінок без парсингу |
| Скріншот-ембединг | Document screenshot embedding (DSE) | Сторінка-як-зображення як єдиний вхід ретривера |
| Баговекторний індекс | Multi-vector index | Індекс набору векторів на документ |
| Фіксованорозмірне кодування | Fixed dimensional encoding (FDE) | MUVERA-стиснення multi-vector → ANN |
| Пізня взаємодія на патчах | Patch-level late interaction | MaxSim між векторами запиту та векторами патчів зображення |
| Діаризація | Speaker diarization | «Хто говорить коли» в аудіо |
| Вибір ключових кадрів | Keyframe selection | Відбір кадрів відео з урахуванням поточного запиту |
| Часова прив'язка цитати | Timestamped citation | Посилання відповіді на таймкод/сторінку |
| Layout-level retrieval | Layout-level retrieval | Пошук елемента (таблиця/фігура) в межах документа |

## 5. Перехресні посилання (точні шляхи)

- Вхід у модуль: `../05-embeddings/05.04-late-interaction.md`, `../03-ingestion-parsing/03.03-vlm-parsing.md`
- 15.01 → `../05-embeddings/05.01-embedding-theory.md`, `../05-embeddings/05.05-embedding-limits.md`, `../16-specialized-rag/16.04-multilingual.md`
- 15.02 → `../05-embeddings/05.04-late-interaction.md`, `../06-vector-indexes-databases/06.02-ann-algorithms.md`, `../06-vector-indexes-databases/06.04-vector-db-landscape.md`, `../03-ingestion-parsing/03.02-pdf-parsing.md`
- 15.03 → `../03-ingestion-parsing/03.04-tables-figures.md`, `../10-context-engineering-generation/10.04-citations.md`, `../16-specialized-rag/16.01-structured-data.md`
- 15.04 → `../14-agentic-rag/14.02-agentic-search.md`, `../10-context-engineering-generation/10.07-long-context-cag.md`, `../08-query-understanding/08.05-conversational.md`, `../16-specialized-rag/16.04-multilingual.md`
- Оцінювання скрізь: `../17-evaluation/17.02-eval-metrics.md`, `../02-information-retrieval/02.04-ir-metrics.md`
- Наступний модуль: `../16-specialized-rag/README.md`

## 6. Примітки для Author

- Кожне число (nDCG, % accuracy, кількість сторінок/параметрів) — тільки з первинного джерела, з роком і «Актуально на: 2026-12»; leaderboard-позиції позначати датою зрізу.
- Позначки зрілості вже в SYLLABUS: 15.01–15.03 🟡, 15.04 🔴 (концептуально + відкриті питання).
- Mermaid: flowchart індекс-конвеєра (текст-vs-зображення шляхи), sequenceDiagram відео-запиту.
- Не дублювати один одного в межах модуля: 15.01 = представлення/ембединг-моделі; 15.02 = retrieval-системи на сторінках; 15.03 = контент-тип «графік/таблиця» end-to-end; 15.04 = модальності часу (audio/video).
