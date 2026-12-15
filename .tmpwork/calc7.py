import math
qrels = {
 'q1': {'d3':2,'d1':1,'d6':1},
 'q2': {'d4':2,'d9':1},
 'q3': {'d6':2,'d3':1,'d9':1,'d1':1},
}
def rel(q,d): return qrels[q].get(d,0)
def dcg(g_,conv='exp'):
    return sum(((2**x-1) if conv=='exp' else x)/math.log2(i+2) for i,x in enumerate(g_))
def ndcg(q,run,conv='exp',k=5):
    gr=[rel(q,d) for d in run]
    ideal=sorted(qrels[q].values(),reverse=True)[:k]
    return dcg(gr,conv)/dcg(ideal,conv)
cands = {
 'dup@1 rest=A':      {'q1':['d3p','d7','d10','d1','d8'],'q2':['d4p','d7','d8','d10','d2'],'q3':['d6p','d7','d2','d8','d5']},
 'dup@1 shift A':     {'q1':['d3p','d3','d10','d1','d8'],'q2':['d4p','d2','d7','d8','d10'],'q3':['d6p','d6','d7','d2','d8']},
 'dup replaces best': {'q1':['d3p','d7','d10','d1','d8'],'q2':['d4p','d2','d7','d8','d10'],'q3':['d6p','d7','d2','d8','d5']},
}
for name,run in cands.items():
    vals=[ndcg(q,run[q]) for q in ['q1','q2','q3']]
    print('%-20s per-query %s mean %.4f'%(name,['%.4f'%v for v in vals],sum(vals)/3))
# also: C = same as B but with duplicates? try all "one dup at pos1 of each A run, keeping 5"
run={'q1':['d3p','d7','d10','d1','d8'],'q2':['d4p','d2','d7','d8','d10'],'q3':['d6p','d7','d2','d8','d5']}
vals=[ndcg(q,run[q]) for q in run]; print('mix', ['%.4f'%v for v in vals], '%.4f'%(sum(vals)/3))
