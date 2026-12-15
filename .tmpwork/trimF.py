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

# ===== §9.4 body (marker without leading bold) -> fold into 9.3 tail, delete subsection
span_rep("[7] коригують **Bonferroni на 28 парних порівнянь**", "### 9.5",
"""Окремо — **множинність**: [7] коригують Bonferroni на $\\binom{8}{2} = 28$ пар у межах кожної комірки (model × dataset × corpus size) і агрегують результат у significant-win rates; [4] коригують Holm по 4 попередньо зареєстрованих контрастах. Holm пасує короткому заздалегідь визначеному списку порівнянь (підтверджувальний дизайн); Bonferroni на всю сітку пар — коли метою є ранжування методів, і тоді win-rate-матриця чесніша за одну «перемогу» [7].

""")
t = t.replace("### 9.5. Що швидко вбиває висновок", "### 9.4. Що швидко вбиває висновок")

# ===== §11.4 bootstrap paragraph shorten
span_rep("Bootstrap відповідає на інше питання", "### 11.5",
"""Bootstrap відповідає на інше питання — «який інтервал для середнього ефекту», тому роботи комбінують: [4] — bootstrap-CI + Holm, [7] — randomization + Bonferroni. **Головне — одиниця ресемплювання:** умова змінюється на рівні **документа**, залишки корельовані внутрішньо нього, iid-бутстрап за запитами занижує дисперсію; [4] ресемплюють документи з поверненням (10 000 ітерацій). Якщо два запити можуть стосуватися одного документа (у RAG-датасетах це норма), ваш $n$ — не кількість запитів.

""")

# ===== §11.6 phase ablation shorten
span_rep("SEISMOS звітує **внесок кожної фази**", "### 11.7",
"""SEISMOS звітує внесок **кожної фази** детектора границь (NDCG@10, %): Primitive rolling-mean → Adaptive Prominence → z-score → Laplacian дає ArguAna 49,27 → 60,63 → 63,53 → 63,63; FiQA 29,29 → 37,80 → 39,23 → 39,50; NFCorpus 36,75 → 37,03 → 37,63 → 37,63; SciFact 70,44 → 74,47 → 74,52 → 74,55; Δ (фаза 4 − фаза 1) = +14,36/+10,21/+0,88/+4,11. Найбільший стрибок дає **нормалізація дисперсією** (фаза 3), а не складність детектора — саме такий результат дозволяє взяти половину методу за третину ціни; плюс held-out corpus без retuning (перенесення на TREC-COVID) як протидія «підбору за тестом» [8].

""")

# ===== §5.4 procedure table: drop rows duplicated in §6.4 tree
for row in ["| Мультидоказові запити (enumeration, summary) | evidence-dense підмножина + cov-nDCG / span-recall | [3][4] |\n"]:
    if row in t: t = t.replace(row, "")

# ===== §3.3 last paragraph shorten
span_rep("Метрика не є загальноприйнятим стандартом", "### 3.4",
"""Метрика не є загальноприйнятим стандартом — це конвенція однієї роботи [4], тож, наприклад, +23,8% MRR@5 із production-оцінки title-chain [9] і +0,011/+0,009 cov-nDCG@10 із placebo-контролю [4] описують той самий механізм у **несумірних шкалах**: порівнювати можна напрямок і порядок величин, не числа.

""")

# ===== §11.1 preamble shorten
span_rep("Ілюстративний код (≤30 рядків), що відтворює §4 крок 2:", "```python",
"""Ілюстративний Python, що відтворює §4 крок 2:

""")

p.write_text(t, encoding="utf-8")
print("orig:", orig, "now:", len(re.findall(r"\S+", t)))
