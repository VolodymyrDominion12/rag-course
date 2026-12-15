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
# C: first returned doc is the unjudged duplicate of the best doc, then rest as A
C={'q1':['d3p','d7','d10','d1','d8'],
   'q2':['d4p','d2','d7','d8','d10'],
   'q3':['d6p','d7','d2','d8','d5']}
for q in ['q1','q2','q3']:
    print('C',q,'grades',[rel(q,d) for d in C[q]],'nDCG=%.4f'%ndcg(q,C[q]))
print('C mean exp %.4f'%(sum(ndcg(q,C[q]) for q in C)/3))
print('A mean exp %.4f'%(sum(ndcg(q,r) for q,r in {'q1':['d3','d7','d10','d1','d8'],'q2':['d2','d4','d7','d8','d10'],'q3':['d6','d7','d2','d8','d5']}.items())/3))
