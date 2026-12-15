# -*- coding: utf-8 -*-
import pathlib, re
p = pathlib.Path("modules/04-chunking/04.07-chunking-eval.md")
t = p.read_text(encoding="utf-8")
orig = len(re.findall(r"\S+", t))

def span_rep(sm, em, new):
    global t
    try:
        i0 = t.index(sm); i1 = t.index(em, i0)
    except ValueError:
        print("SPAN MISS:", sm[:55]); return
    t = t[:i0] + new + t[i1:]

# ===== Q9 answer (find actual marker)
span_rep("Це типова сигнатура", "</details>",
"""Типова сигнатура «поліпшили пошук, не поліпшили продукт». **Крок 1 — бюджет:** порахуйте token-budget coverage @512/@2048; дрібніші або довші за префіксом чанки витісняють доказ з вікна генератора — це й дає падіння faithfulness при зростанні retrieval-метрики [4]. **Крок 2 — reranker:** чи не з'їв він різницю [16]. **Крок 3 — одиниці вартості:** ×4,8 індексу — RAM, query throughput, p95 [7]. **Крок 4 — drift середньої довжини** (артефакт tok/chunk). Рішення — за парою (Δcorrectness з CI, Δ$/запит): якщо відповідь не рухається, а ціна росте лінійно з розміром індексу, виграш не варто своєї ціни, навіть коли nDCG значущий.
""")

# ===== §3.5 first paragraph shorten
span_rep("Канонічна база — систематичні порівняння тестів", "| Робота | Одиниця |",
"""Канонічна база — порівняння тестів значущості в IR [20][21], дисципліна power/effect size [22], критика «decontextualized significance» [23], рамка відтворюваності [18]; їхні конкретні висновки тут не цитуються цифрами (звірено бібліографічні дані, не твердження статей), деталі тестування — у [02.04](../02-information-retrieval/02.04-ir-metrics.md) §9. Корисніше подивитися, **що фактично застосовують у свіжих chunking-роботах**:

""")

# ===== §5.5 numbered list item 4 shorten
span_rep("4. **Рішення: з reranker'ом.**", "5. **Online",
"""4. **Рішення — з reranker'ом.** У [16] LLM-rerank топ-50 знизив Fail@20 з 18,0% до 9,8% ($p = 0{,}00007$) і **прибрав відмінності між варіантами індексації**; $13,5, витрачені на генерацію контекстів, «не купили нічого» після його увімкнення [16].
""")

# ===== §6.1 last paragraph shorten (internal vs external validity now stated once)
span_rep("Компроміс, який рідко проговорюють, — **internal validity", "### 6.2",
"""Компроміс, який рідко проговорюють, — **internal validity проти external validity**. У [7] свідомо взято фіксовані гіперпараметри замість тюнінгу кожного методу: «which improves comparability but may understate the best possible performance of individual methods» — порядок чесний, максимум кожного занижений. Протилежна стратегія (sweeped baselines у [8]) робить чесним кожен baseline, але ускладнює відповідь «чому саме мій метод кращий». Обирайте загрозу свідомо й **запишіть вибір у протокол до запуску** [7][8].

""")

# ===== §11.2 tail shorten (factuality numbers appear in Q8 too -> keep here, cut Q8 later)
span_rep("Те саме пояснює, чому retrieval-метрики **не карають за неправдивий префікс**", "### 11.3",
"""Те саме пояснює, чому retrieval-метрики **не карають за неправдивий префікс**: «nDCG@10 scores annotated chunk identifiers rather than prefix text, fabricated prefixes that match query keywords can still rank the target chunk near the top and even inflate embedding retrieval scores … while degrading final reranked nDCG@10»; у paired-аудиті 200 matched target chunks прибирання factuality-компонента з нагороди підвищило частку помилок префіксів з 4,5% до 16,0% [17]. Стратегії, що додають текст, потребують **окремого factuality-контролю** — retrieval-метрика його не замінить.

""")

# ===== Q8: drop duplicated placebo mechanism recap, point to §3.7
span_rep("Placebo-умова — службовий текст тієї самої форми", "</details>",
"""Placebo — службовий текст тієї самої форми, глибини й розподілу довжин, але семантично порожній (шляхи секцій, перемішані між документами) [4]; він відкидає гіпотезу «стало краще, бо додали **будь-які** токени» (§3.7). Перемагає реальний префікс placebo — ефект у **змісті**; ні — у **довжині**. Число: на QASPER P = 0,109 проти A2 = 0,117 — placebo не просто не допоміг, а **зашкодив**; A3 − P = +0,0161 [4]. Той самий принцип у зворотний бік: retrieval-метрики не карають за неправдивий префікс — у [17] прибирання factuality-нагороди підвищило частку помилок префіксів з 4,5% до 16,0% без помітного погіршення emb-рівневого nDCG (§11.2).
""")

p.write_text(t, encoding="utf-8")
print("orig:", orig, "now:", len(re.findall(r"\S+", t)))
