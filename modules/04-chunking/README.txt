Модуль 04. Chunking: стратегії сегментації

Частина II: Дані та індексація

Мета модуля

Розібрати всі сучасні підходи до розбиття документів і навчитися обирати стратегію емпірично.

Результати навчання

Після модуля слухач зможе:

- Пояснити trade-off розміру чанка між точністю пошуку і повнотою контексту
- Застосовувати structure-aware, semantic, contextual та late chunking
- Оцінювати стратегії chunking метриками, а не інтуїцією

Уроки

  #       Урок                                                       Зрілість   Статус
  ------- ---------------------------------------------------------- ---------- -----------
  04.01   Навіщо chunking і в чому trade-off                         🟢         ✅ done
  04.02   Базові стратегії: fixed, recursive, sentence               🟢         👀 review
  04.03   Structure-aware chunking                                   🟢         👀 review
  04.04   Semantic, LLM-based і proposition chunking                 🟡         ✅ done
  04.05   Contextual retrieval і late chunking                       🟡         👀 review
  04.06   Ієрархічні структури: parent-child, small-to-big, RAPTOR   🟡         👀 review
  04.07   Як оцінювати стратегії chunking                            🟢         👀 review

Детальний зміст

- 04.01 Навіщо chunking і в чому trade-off 🟢
  - Обмеження ембедингів на довгому тексті; «розмивання» сенсу
  - Розмір, overlap і їхній вплив на recall/precision
  - Одиниця пошуку vs одиниця генерації
- 04.02 Базові стратегії: fixed, recursive, sentence 🟢
  - Fixed-size за токенами/символами
  - Recursive character splitting
  - Sentence/paragraph-based
  - Чому базові методи досі сильний бейзлайн
- 04.03 Structure-aware chunking 🟢
  - Розбиття за заголовками, секціями, Markdown/HTML-структурою
  - Код: розбиття за AST (функції, класи)
  - Збереження ієрархії (breadcrumbs) в чанку
- 04.04 Semantic, LLM-based і proposition chunking 🟡
  - Semantic chunking за зміною схожості ембедингів
  - LLM/agentic chunking
  - Propositions (Dense X Retrieval): атомарні твердження
  - Вартість vs виграш: коли це виправдано
- 04.05 Contextual retrieval і late chunking 🟡
  - Проблема втрати контексту в ізольованому чанку
  - Contextual retrieval: LLM-генерований контекст до кожного чанка + prompt caching
  - Contextual chunk headers
  - Late chunking: спочатку ембединг документа, потім пулінг по чанках
- 04.06 Ієрархічні структури: parent-child, small-to-big, RAPTOR 🟡
  - Parent document retrieval, sentence window
  - Multi-representation indexing (summary → повний текст)
  - RAPTOR: рекурсивна кластеризація і дерево summary
  - Доступ до документа цілком у добу довгого контексту
- 04.07 Як оцінювати стратегії chunking 🟢
  - Метрики на рівні токенів/відповідей, recall релевантних фрагментів
  - Методика A/B порівняння стратегій
  - Типові антипатерни й рекомендовані дефолти

------------------------------------------------------------------------

← До програми курсу
