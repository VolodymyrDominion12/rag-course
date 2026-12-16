Модуль 12. Просунуті RAG-патерни

Частина V: Просунуті архітектури

Мета модуля

Розібрати ключові архітектурні патерни за межами лінійного конвеєра.

Результати навчання

Після модуля слухач зможе:

- Пояснити й порівняти iterative, adaptive, active та self-reflective RAG
- Проєктувати multi-hop пошук
- Розуміти model-level RAG (FiD, RETRO, REPLUG) як теоретичну базу

Уроки

  #       Урок                                                   Зрілість   Статус
  ------- ------------------------------------------------------ ---------- ------------
  12.01   Iterative і active retrieval: IRCoT, FLARE             🟡         ⬜ planned
  12.02   Adaptive RAG: маршрутизація за складністю              🟡         ⬜ planned
  12.03   Self-reflective RAG: Self-RAG, CRAG, Speculative RAG   🟡         ⬜ planned
  12.04   Multi-hop QA                                           🟡         ⬜ planned
  12.05   Пам'ять, натхненна нейронаукою: HippoRAG               🔴         ⬜ planned
  12.06   RAG на рівні моделі: FiD, RETRO, REPLUG, Atlas         🟢         ⬜ planned

Детальний зміст

- 12.01 Iterative і active retrieval: IRCoT, FLARE 🟡
  - Чергування міркувань і пошуку
  - Пошук, ініційований невпевненістю генерації
- 12.02 Adaptive RAG: маршрутизація за складністю 🟡
  - No-retrieval / single-step / multi-step
  - Класифікатори складності, бюджет обчислень
- 12.03 Self-reflective RAG: Self-RAG, CRAG, Speculative RAG 🟡
  - Рефлексивні токени і критика
  - Коригувальний пошук і fallback на веб
  - Спекулятивні чернетки малою моделлю
- 12.04 Multi-hop QA 🟡
  - Типи multi-hop питань, bridge entities
  - Ланцюги пошуку, декомпозиція, графові підходи
  - Бенчмарки: HotpotQA, MuSiQue, 2Wiki, FRAMES
- 12.05 Пам'ять, натхненна нейронаукою: HippoRAG 🔴
  - HippoRAG / HippoRAG 2: personalized PageRank над графом
  - Асоціативна пам'ять і безперервне навчання знань
- 12.06 RAG на рівні моделі: FiD, RETRO, REPLUG, Atlas 🟢
  - Fusion-in-Decoder
  - Retrieval в архітектурі моделі (RETRO)
  - Black-box LM + навчений retriever (REPLUG)

------------------------------------------------------------------------

← До програми курсу
