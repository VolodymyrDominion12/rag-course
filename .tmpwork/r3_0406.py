import re, math
p='modules/04-chunking/04.06-hierarchical.md'
txt=open(p).read(); lines=txt.split('\n')
fails=[]; oks=[]

def get(line, pat):
    m=re.search(pat, lines[line-1])
    return m.group(1) if m else None

# --- item 1: 10^6 x 25 x 7 ---
for ln in (159,749):
    v=get(ln, r'10⁶ × 25 × 7 = \*\*([\d,]+×10[⁰¹²³⁴⁵⁶⁷⁸⁹]+)')
    ok = v=='1,75×10⁸'
    (oks if ok else fails).append(f"L{ln}: 1e6*25*7 -> {v} (expect 1,75×10⁸)")
orig_ok = all('2,5×10⁷' in lines[l-1] for l in (159,749))
print("§3.2/Q9 original corpus stated as 2,5×10⁷:", orig_ok)
stale=[i for i,l in enumerate(lines,1) if '1,75×10⁷' in l]
print("stale 1,75×10⁷ occurrences:", stale)
c42 = get(299, r'\*\*(\d[\d ]*)\*\* \(7×\)'); print("§4.2 stored:", c42, "check 70000*7 =", 70000*7)
print("§4.2 sentences:", get(299, r'\| (\d[\d ]*) речень \|'), "check 70000/25 =", 70000//25)

# --- §4.1 tree arithmetic ---
nodes=[int(get(l, r'\| (\d+) \| 131 \|') or 0) for l in (282,283,284)]
exp=[math.ceil(700/6.7), math.ceil(math.ceil(700/6.7)/6.7), math.ceil(math.ceil(math.ceil(700/6.7)/6.7)/6.7)]
print("layer nodes table", nodes, "recomputed", exp, "sum", sum(nodes), "=124?", sum(nodes)==124)
print("total tok table:", get(285, r'\*\*(\d[\d ]*)\*\* \|'), "recomputed", 70000+sum(n*131 for n in exp))
print("new text:", get(287, r'= \*\*(\d[\d ]*) токени\*\*'), "recomputed", 124*131)
print("pct:", get(287, r'\=\+\*\*?([\d,]+)%'), "recomputed %.1f%%"%(124*131/70000*100))
print("cost mini/gpt4o:", get(289, r'≈ \*\*([\d.,]+) дол\.'), get(289, r'≈ \*\*([\d.,]+) дол\.\*\* —'))
print("recomputed", round(124*0.14/682,4), round(124*4/682,3), "ratio", round((4/682)/(0.14/682),1), "lesson says ~30×")

# --- Q2 (128k doc) ---
l=lines[692]
nums=re.findall(r'= ([\d ]+)',l)
print("Q2 extracted:", nums[:12])
chain=[1280]; 
while chain[-1]>1: chain.append(math.ceil(chain[-1]/6.7))
print("recomputed layers:", chain, "generated:", sum(chain[1:-1]), "pool:", 1280+sum(chain[1:-1]))
print("Q2 newtok check:", 226*131, "%.2f%%"%(226*131/128000*100), "cost", round(226*0.14/682,4), round(226*4/682,3))

# --- §4.3 parent-child expectation ---
p=[0.5,0.25,0.15,0.10]; s=sum(1-(1-x)**5 for x in p)
print("E[parents] recomputed %.4f"%s, "terms",[round(1-(1-x)**5,3) for x in p], "tokens %.0f"%(s*2000))
print("all-from-one prob %.4f"%sum(x**5 for x in p))

# --- details/source numbering ---
print("details open/close:", txt.count('<details'), txt.count('</details>'))
src=re.findall(r'^(\d+)\.\s', txt.split('## Джерела')[1].split('## Що далі')[0], re.M)
print("sources:", len(src), src[0], src[-1], "sequential:", [int(x) for x in src]==list(range(1,len(src)+1)))
used=set(int(m.group(1)) for m in re.finditer(r'\[(\d{1,2})[\],\s]', txt.split('## Джерела')[0]))
print("undefined refs:", sorted(used-set(int(x) for x in src)))
