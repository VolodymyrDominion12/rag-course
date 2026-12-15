import math, itertools
# qrels
qrels = {
 'q1': {'d3':2,'d1':1,'d6':1},
 'q2': {'d4':2,'d9':1},
 'q3': {'d6':2,'d3':1,'d9':1,'d1':1},
}
runs = {
 'A': {'q1':['d3','d7','d10','d1','d8'], 'q2':['d2','d4','d7','d8','d10'], 'q3':['d6','d7','d2','d8','d5']},
 'B': {'q1':['d1','d6','d3','d7','d10'],'q2':['d1','d5','d9','d4','d6'], 'q3':['d1','d7','d2','d5','d6']},
}
def g(q,d): return qrels[q].get(d,0)
def dcg(gr, gain='exp'):
    s=0
    for i,x in enumerate(gr,1):
        s += ((2**x-1) if gain=='exp' else x)/math.log2(i+1)
    return s
print("=== nDCG ===")
for conv in ['exp','lin']:
    tot={'A':0,'B':0}
    for sysn in ['A','B']:
        for q in ['q1','q2','q3']:
            gr=[g(q,d) for d in runs[sysn][q]]
            ideal=sorted(qrels[q].values(),reverse=True)[:5]
            ideal+= [0]*(5-len(ideal))
            n=dcg(gr,conv)/dcg(ideal,conv)
            print(conv,q,sysn,'DCG=%.4f IDCG=%.4f nDCG=%.4f'%(dcg(gr,conv),dcg(ideal,conv),n))
            tot[sysn]+=n
    print(conv,'mean A=%.4f B=%.4f'%(tot['A']/3,tot['B']/3))
