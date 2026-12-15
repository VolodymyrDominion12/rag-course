import re, sys
P = '/home/volodymyr/PycharmProjects/rag-course/modules/04-chunking/04.05-contextual-late.md'
txt = open(P, encoding='utf-8').read()
lines = txt.split('\n')

def show(pat, label):
    print(f"--- {label}")
    hits = [(i+1, l) for i, l in enumerate(lines) if re.search(pat, l)]
    if not hits: print("  (no match)")
    for n, l in hits: print(f"  {n}: {l[:220]}")

print("=" * 70)
print("ITEM 1 — §4.5 cost consistency (b no-cache, c cached, saving%)")
print("=" * 70)
# recompute from the tariff table in §4.0
D, c, instr, ctxlen = 8000, 800, 50, 100
n = D // c                     # chunks per doc
docs = 1_000_000 // D          # docs per Mtok corpus
chunks = 1_000_000 // c        # chunks per Mtok corpus
per_call_in = instr + D + c
tot_in = chunks * per_call_in
out_tok = chunks * ctxlen
B6 = 6.00; WRITE = B6*1.25; READ = B6*0.1; OUT = 15.00
b_cost = tot_in/1e6*B6 + out_tok/1e6*OUT
prefix = D + instr
w_tok = docs*prefix
r_tok = docs*(n-1)*prefix
t_tok = docs*n*c
g_tok = docs*n*ctxlen
c_cost = w_tok/1e6*WRITE + r_tok/1e6*READ + t_tok/1e6*B6 + g_tok/1e6*OUT
print(f"chunks={chunks} docs={docs} per_call_in={per_call_in} tot_in={tot_in:,} out={out_tok:,}")
print(f"(b) no cache = {b_cost:.4f}   lesson says 68.25 / table ~68.3")
print(f"(c) cached   = {c_cost:.4f}   lesson says 20.86 / table ~20.9")
print(f"saving       = {(1-c_cost/b_cost)*100:.2f}%  lesson says -69,5%")
print(f"per-doc      = {c_cost/docs:.6f}  lesson says $0.1669")
print(f"write pool$  = {w_tok/1e6*WRITE:.4f} (lesson 6.04)   read pool$ = {r_tok/1e6*READ:.4f} (lesson 5.43)")
print(f"tail pool$   = {t_tok/1e6*B6:.4f} (lesson 6.00)     out pool$  = {g_tok/1e6*OUT:.4f} (lesson 1.88)")
print(f"sum of input pools = {(w_tok/1e6*WRITE + r_tok/1e6*READ + t_tok/1e6*B6):.4f}  lesson 'Разом' row says 18.98")
print(f"table total (6.04+5.43+6.00+1.88) = {6.04+5.43+6.00+1.88:.2f}")
print(f"total tokens all pools = {(w_tok+r_tok+t_tok+g_tok)/1e6:.3f} Mtok ; lesson says ~11.19")
print(f"discounted share of INPUT tokens = {(w_tok+r_tok)/(tot_in)*100:.2f}%  (lesson ~91%)")
print(f"write pool at base rate instead of 1.25x -> total = {w_tok/1e6*B6 + r_tok/1e6*READ + t_tok/1e6*B6 + g_tok/1e6*OUT:.4f}")
show(r'\$13\.5', "orphan $13.5 (§6.3)?")
show(r'§\s?6\.1|6\.1\.', "§6.1 mentions")
show(r'68\.25|68\.3|~\$68', "b figures")
show(r'20\.86|20\.9|~\$20\.9', "c figures")

print()
print("=" * 70)
print("ITEM 2 — §4.5(d) unit 'на 1 Мток корпуса'")
print("=" * 70)
show(r'\*\*\(d\) Late chunking', "")
d_line = [l for l in lines if l.startswith('**(d) Late chunking')][0]
print("  has 'на 1 Мток корпуса':", 'на 1 Мток корпуса' in d_line)
print("  embedding tokens:", f"{(D+instr+2)} x {docs} = {(D+instr+2)*docs:,} ≈ {(D+instr+2)*docs/1e6:.3f} Mtok")
print("  RAM/doc:", f"{8022*1024*4/1e6:.2f} MB (decimal) / {8022*1024*4/2**20:.2f} MiB ; batch32 = {8022*1024*4*32/2**30:.2f} GiB / {8022*1024*4*32/1e9:.2f} GB")

print()
print("=" * 70)
print("ITEM 3 — §11.3 cached-token share & savings vs §4.5 '91%'")
print("=" * 70)
cached_share = ((n-1)*prefix)/(n*(D+c+instr))
print(f"formula (n-1)(|D|+50) / n(|D|+|c|+50) = {cached_share*100:.2f}%  lesson says ~82%")
print(f"0.9 * share = {0.9*cached_share*100:.2f}%  lesson says ~73%")
# exact input-only saving
in_no = n*(D+c+instr); in_yes = prefix*WRITE/B6 + (n-1)*prefix*READ/B6 + n*c
print(f"exact input-only saving incl write premium = {(1-in_yes/in_no)*100:.2f}%")
print(f"exact input-only saving ignoring write premium = {(1-((n-1)*prefix*0.1 + n*c + prefix)/in_no)*100:.2f}%")
# short docs claim
for nn in (3,5):
    sh = ((nn-1)*(D+50))/(nn*(D+c+50)); print(f"  n={nn}: cached share {sh*100:.1f}%, approx saving {0.9*sh*100:.1f}%")
show(r'91%|82%|73%', "shares")

print()
print("=" * 70)
print("ITEM 4 — §4.1–§4.4 mapping Late/Contextual/Naive")
print("=" * 70)
T4 = {'ch1': dict(late=0.8305, ctx=0.8069, naive=0.8505),
      'ch2(relevant)': dict(late=0.8516, ctx=0.8590, naive=0.6343),
      'ch3($314M)': dict(late=0.8424, ctx=0.8546, naive=0.6169),
      'ch4(strategic)': dict(late=0.7997, ctx=0.8234, naive=0.5191),
      'ch5(resilience)': dict(late=0.8022, ctx=0.8061, naive=0.6007)}
# what lesson labels as №1/№4/№5
lesson = {'№1': (0.8505, 0.8305, 0.8069, 'The recent SEC filing...'),
          '№4': (0.6343, 0.8516, 0.8590, 'It highlighted a 3% revenue growth...'),
          '№5': (0.5191, 0.7997, 0.8234, 'They attributed this growth...')}
for k,(nv,lt,cx,tx) in lesson.items():
    src = [s for s,v in T4.items() if (v['naive'],v['late'],v['ctx'])==(nv,lt,cx)]
    print(f"  {k} naive={nv} late={lt} ctx={cx} -> matches source rows {src} text={tx[:45]}")
print("  deltas check:", round(0.8069-0.8505,4), round(0.8590-0.6343,4), round(0.8234-0.5191,4),
      "| margins:", round(0.8590-0.8234,4), round(0.6343-0.5191,4), round(0.8505-0.6343,4),
      "| late vs ctx:", round(0.8590-0.8516,4))
print("  ranking under Contextual:", sorted([(v[2],k) for k,v in lesson.items()], reverse=True))
print("  ranking under Late:", sorted([(v[1],k) for k,v in lesson.items()], reverse=True))
print("  full Table-4 ranking under Contextual:", sorted([(v['ctx'],k) for k,v in T4.items()], reverse=True))
print("  full Table-4 ranking under Late:", sorted([(v['late'],k) for k,v in T4.items()], reverse=True))

print()
print("=" * 70)
print("ITEM 5 — §5.2 FiQA 34.8→36.9 ; Qasper 951 vs Wikipedia-FA 951")
print("=" * 70)
show(r'34\.8.*36\.9|FiQA semantic', "")
print("  36.9-34.8 =", round(36.9-34.8, 2), "→ lesson says зростання на 2,1 п.")
show(r'951', "951 occurrences")
show(r'QASPER|Qasper', "Qasper mentions")

print()
print("=" * 70)
print("EXTRA — internal contradictions scan")
print("=" * 70)
# every number-with-% occurrences grouped
nums = {}
for i,l in enumerate(lines,1):
    for m in re.finditer(r'-?\d+[.,]\d+\s*(?:%|п\.п\.)', l):
        nums.setdefault(m.group().strip(), []).append(i)
for k,v in sorted(nums.items()):
    if len(v)>1: print(f"  '{k}' at lines {v}")
print()
show(r'A0→A2|A2→A3|\+0\.041|\+0,011|\+0\.019|\+0,009|\+0\.010|A3−A2', "boundary-vs-prefix deltas")
show(r'0\.0218|0\.0115|A3 > A1|A3 краще', "A3-A1 claims")
show(r'§\s?\d+\.\d+', "all § refs")
