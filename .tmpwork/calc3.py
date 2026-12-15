import math
qrels = {
 'q1': {'d3':2,'d1':1,'d6':1},
 'q2': {'d4':2,'d9':1},
 'q3': {'d6':2,'d3':1,'d9':1,'d1':1},
}
allchunks = ['d%d'%i for i in range(1,11)]
runs = {
 'A': {'q1':['d3','d7','d10','d1','d8'], 'q2':['d2','d4','d7','d8','d10'], 'q3':['d6','d7','d2','d8','d5']},
 'B': {'q1':['d1','d6','d3','d7','d10'],'q2':['d1','d5','d9','d4','d6'], 'q3':['d1','d7','d2','d5','d6']},
}
def rel(q,d): return qrels[q].get(d,0)

print("=== bpref strict trec_eval ===")
for sysn in ['A','B']:
    tot=0
    for q in ['q1','q2','q3']:
        R=sum(1 for d in qrels[q] if qrels[q][d]>=1)
        N=len(allchunks)-R
        lst = list(runs[sysn][q]) + [d for d in allchunks if d not in runs[sysn][q]]
        nonrel_so_far=0; s=0.0
        for d in lst:
            if rel(q,d)>=1:
                s += 1.0 if nonrel_so_far==0 else 1.0 - min(nonrel_so_far,R)/min(N,R)
            else:
                nonrel_so_far+=1
        v=s/R; tot+=v
        print(sysn,q,'R=%d N=%d min(R,N)=%d bpref=%.4f'%(R,N,min(R,N),v))
    print(sysn,'mean %.4f'%(tot/3))

print()
print("=== ERR gmax=collection scale top=2 ===")
def err(gr,gmax,k=5):
    s=0.0; prod=1.0
    for r in range(1,k+1):
        gi=gr[r-1]; Ri=(2**gi-1)/(2**gmax)
        s+=(1.0/r)*prod*Ri; prod*=(1-Ri)
    return s
for sysn in ['A','B']:
    tot=0
    for q in ['q1','q2','q3']:
        gr=[rel(q,d) for d in runs[sysn][q]]
        e=err(gr,2); tot+=e
        print(sysn,q,'grades',gr,'ERR=%.4f'%e)
    print(sysn,'mean %.4f'%(tot/3))
print('gmax=3 q1 A %.4f  B %.4f'%(err([rel('q1',d) for d in runs['A']['q1']],3), err([rel('q1',d) for d in runs['B']['q1']],3)))

print()
print("=== RBP finite k=5 ===")
for p in [0.5,0.8,0.95]:
    row=[]
    for sysn in ['A','B']:
        gr=[rel('q1',d)/2 for d in runs[sysn]['q1']]
        v=(1-p)*sum(g*p**i for i,g in enumerate(gr))
        row.append('%s=%.4f'%(sysn,v))
    print('p=%.2f '%p, ' '.join(row), '1-p^5=%.4f'%(1-p**5))

print()
print("=== case 4.8 ===")
# C run [d3', d3, d1, d6, u] grades [0,2,1,1,0]
gr=[0,2,1,1,0]
ideal=sorted(qrels['q1'].values(),reverse=True)+[0]
def dcg(g_,conv='exp'):
    return sum(((2**x-1) if conv=='exp' else x)/math.log2(i+2) for i,x in enumerate(g_))
print('DCG C=%.4f IDCG=%.4f nDCG=%.4f'%(dcg(gr),dcg(ideal[:5]),dcg(gr)/dcg(ideal[:5])))
print('shift=%.4f'%(0.8305-dcg(gr)/dcg(ideal[:5])))
# system C mean nDCG over 3 queries? review says avg C nDCG 0.608
