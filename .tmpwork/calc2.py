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

print("=== bpref (trec_eval formula, full run of 10 judged docs) ===")
full_runs = {
 'A': {'q1':['d3','d7','d10','d1','d8'], 'q2':['d2','d4','d7','d8','d10'], 'q3':['d6','d7','d2','d8','d5']},
 'B': {'q1':['d1','d6','d3','d7','d10'],'q2':['d1','d5','d9','d4','d6'], 'q3':['d1','d7','d2','d5','d6']},
}
# extend each run with remaining docs (order matters little for bpref since unjudged skipped; all judged here)
for sysn in ['A','B']:
    tot=0
    for q in ['q1','q2','q3']:
        R=sum(1 for d in qrels[q] if qrels[q][d]>=1)
        N=len(allchunks)-R
        lst = list(full_runs[sysn][q]) + [d for d in allchunks if d not in full_runs[sysn][q]]
        nonrel_so_far=0; bpref=0
        for d in lst:
            if rel(q,d)>=1:
                bpref += 1.0 if nonrel_so_far==0 else 1.0 - min(nonrel_so_far,R)/min(N,R)
            else:
                nonrel_so_far+=1
        bpref/=R
        tot+=bpref
        print(sysn,q,'R=%d N=%d bpref=%.4f'%(R,N,bpref))
    print(sysn,'mean %.4f'%(tot/3))

print()
print("=== ERR, gmax = collection scale top (2) ===")
def err(gr,gmax,k=5):
    s=0.0; prod=1.0
    for r in range(1,k+1):
        gi=gr[r-1]
        Ri=(2**gi-1)/(2**gmax)
        s+= (1.0/r)*prod*Ri
        prod*= (1-Ri)
    return s
for sysn in ['A','B']:
    tot=0
    for q in ['q1','q2','q3']:
        gr=[rel(q,d) for d in runs[sysn][q]]
        e=err(gr,2); tot+=e
        print(sysn,q,'grades',gr,'ERR=%.4f'%e)
    print(sysn,'mean %.4f'%(tot/3))
print('q1 A with gmax=3:', '%.4f'%err([rel('q1',d) for d in runs['A']['q1']],3))
print('q1 B with gmax=3:', '%.4f'%err([rel('q1',d) for d in runs['B']['q1']],3))

print()
print("=== RBP p values, finite run k=5 ===")
for p in [0.5,0.8,0.95]:
    for sysn in ['A','B']:
        gr=[rel('q1',d)/2 for d in runs[sysn]['q1']]
        v=(1-p)*sum(g*p**(i) for i,g in enumerate(gr))
        print('p=%.2f %s RBP=%.4f'%(p,sysn,v), 'ideal=%.4f'%((1-p)*sum(1*p**i for i in range(5))))
