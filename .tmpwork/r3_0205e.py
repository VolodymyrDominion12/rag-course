# -*- coding: utf-8 -*-
import re, collections
P='/home/volodymyr/PycharmProjects/rag-course/modules/02-information-retrieval/02.05-ir-benchmarks.md'
src=open(P,encoding='utf-8').read()
lines=src.split('\n')
inf=False; prose=[]
for i,l in enumerate(lines,1):
    if l.strip().startswith('```'): inf=not inf; continue
    if not inf: prose.append((i,l))

# collect numeric tokens with context to find same-concept-different-value
def find(pat):
    out=[]
    for i,l in prose:
        for m in re.finditer(pat,l): out.append((i,m.group(0),l[max(0,m.start()-45):m.end()+45]))
    return out

checks = {
 'macro diff (dense +X)': r'dense (?:випереджає|краще)[^.]{0,40}',
 'micro diff (BM25 +X)': r'BM25 (?:випереджає|краще)[^.]{0,40}',
 'SE macro': r'SE[^\n]{0,30}макро[^.\n]{0,60}',
 'CI macro': r'±\s?[0-9,]+\s?пункта',
 'ratio 7,7': r'у 7,7 раза',
 'ratio ~8': r'[8九]\s?разів?( |:)',
 'percent of variance': r'9[89],[0-9]%',
 'total BEIR queries': r'47 282',
 'four-set total': r'23 244',
 'big two sets': r'23 145',
 'TREC-COVID w': r'0,22%|5,56%|25,0%',
 'inversion pct': r'інверсій[^.\n]{0,40}',
 'tau values': r'τ\s*[≈=]{1}\s*0,[0-9]+',
}
for k,p in checks.items():
    print("==",k)
    for i,a,b in find(p): print(f"   L{i}: ...{b}...")
