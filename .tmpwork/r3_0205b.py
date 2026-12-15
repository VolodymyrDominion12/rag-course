# -*- coding: utf-8 -*-
import re, math
P='/home/volodymyr/PycharmProjects/rag-course/modules/02-information-retrieval/02.05-ir-benchmarks.md'
src=open(P,encoding='utf-8').read()
lines=src.split('\n')

print("="*30, "INTERNAL § REFS")
heads=set()
for l in lines:
    m=re.match(r'^#{2,4}\s+(\d+(?:\.\d+)*)\.?\s',l)
    if m: heads.add(m.group(1))
    m2=re.match(r'^#{2,4}\s+([\w\u0406-\u049f\'’]+)',l)
print("numbered headings:", sorted(heads, key=lambda s:[int(x) for x in s.split('.')]))
refs=set(re.findall(r'§\s*(\d+(?:\.\d+)*)', src))
print("all § refs:", sorted(refs, key=lambda s:[int(x) for x in s.split('.')]))
missing=[r for r in refs if r not in heads]
print("REFS WITH NO HEADING:", missing)
# section 10/11 unnumbered subheads -> check refs like §10, §11
print()
print("="*30, "CROSS-FILE LINK TARGETS")
links=re.findall(r'\]\(([^)]+)\)', src)
import os
base=os.path.dirname(P)
seen=set()
for l in links:
    if l.startswith('http'): continue
    if l in seen: continue
    seen.add(l)
    p=os.path.normpath(os.path.join(base,l))
    print(("OK  " if os.path.exists(p) else "MISS"), l, "->", p)
print()
print("="*30, "BRACKET CITATIONS [n]")
cits=sorted(set(int(x) for x in re.findall(r'\[(\d{1,2})\]', src)))
print("used citation numbers:", cits)
srcs=re.search(r'## Джерела\n(.*?)(?=\n## )', src, re.S).group(1)
nums=[int(m.group(1)) for m in re.finditer(r'^\s*(\d+)\.\s', srcs, re.M)]
print("defined sources:", nums, "count=",len(nums))
print("used but undefined:", [c for c in cits if c not in nums])
print("defined but unused:", [n for n in nums if n not in cits])
