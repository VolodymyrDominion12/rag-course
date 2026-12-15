# -*- coding: utf-8 -*-
import re, json, itertools, statistics, math
P='/home/volodymyr/PycharmProjects/rag-course/modules/02-information-retrieval/02.05-ir-benchmarks.md'
src=open(P,encoding='utf-8').read()
lines=src.split('\n')

# --- strip code blocks & inline code for text-level checks ---
in_fence=False; keep=[]; fences=[]
fence_ranges=[]
start=None
for i,l in enumerate(lines):
    if l.strip().startswith('```'):
        if not in_fence:
            in_fence=True; start=i
        else:
            in_fence=False; fence_ranges.append((start,i))
        keep.append('')
        continue
    keep.append('' if in_fence else l)
text_nocb='\n'.join(keep)
print("FENCE RANGES:", fence_ranges, "count=",len(fence_ranges))
print("unclosed fence:", in_fence)

# 1 control chars
bad=[]
for i,l in enumerate(lines,1):
    for ch in l:
        o=ord(ch)
        if (o<32 and ch not in '\t') or (0x7f<=o<=0x9f):
            bad.append((i,hex(o)))
print("CTRL CHARS:", bad[:20], "n=",len(bad))
# unusual unicode spaces / BOM / zero width
weird=[(i,repr(c)) for i,l in enumerate(lines,1) for c in l if c in '\ufeff\u00a0\u200b\u200c\u200d\u2060\u00ad']
print("ZWSP/NBSP/BOM:", weird[:20], "n=",len(weird))

# 2 unpaired $ outside code blocks
ln=text_nocb.split('\n')
odd=[]
for i,l in enumerate(ln,1):
    n=l.count('$')
    if n%2==1: odd.append((i,n,l[:120]))
print("ODD $ LINES:", len(odd))
for o in odd[:20]: print("   ",o)
tot=text_nocb.count('$'); print("TOTAL $ outside cb:", tot, "even" if tot%2==0 else "ODD")

# block math $$ count
print("$$ occurrences outside cb:", text_nocb.count('$$'))

# 3 details balance
print("<details>:", src.count('<details>'), "</details>:", src.count('</details>'), "<summary>:",src.count('<summary>'))

# 4 table pipe consistency
rows=[]
cur=[]
for i,l in enumerate(lines,1):
    s=l.strip()
    if s.startswith('|') and s.endswith('|'):
        cur.append((i,s))
    else:
        if cur: rows.append(cur); cur=[]
if cur: rows.append(cur)
print("TABLES DETECTED:", len(rows))
for t in rows:
    counts={}
    for (i,s) in t:
        # count cells ignoring escaped pipes and pipes inside $...$
        body=s[1:-1]
        cells=re.split(r'(?<!\\)\|', body)
        c=len(cells)
        counts.setdefault(c,[]).append(i)
    if len(counts)>1:
        print("  MISMATCH table starting line",t[0][0],{k:v for k,v in counts.items()})
    else:
        print("  ok table line",t[0][0],"cols=",list(counts.keys()),"rows=",len(t))
