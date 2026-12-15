import math, statistics as st
lg = lambda i: math.log2(i+1)
def dcg(gains, k=None):
    return sum(g/lg(i) for i,g in enumerate(gains, start=1) if g!=0)

# qrels
rel = {'q1': {'d3':2,'d1':1,'d6':1}, 'q2':{'d4':2,'d9':1}, 'q3':{'d6':2,'d3':1,'d9':1,'d1':1}}
runsA = {'q1':['d3','d7','d10','d1','d8'], 'q2':['d2','d4','d7','d8','d10'], 'q3':['d6','d7','d2','d8','d5']}
runsB = {'q1':['d1','d6','d3','d7','d10'],'q2':['d1','d5','d9','d4','d6'], 'q3':['d1','d7','d2','d5','d6']}
g = lambda q,d: rel[q].get(d,0)

print("== P/R/F1 ==")
for name,runs in (('A',runsA),('B',runsB)):
    ps=[];rs=[];f1s=[]
    for q in ('q1','q2','q3'):
        n=sum(1 for d in runs[q] if g(q,d)>=1); R=len(rel[q])
        p=n/5; r=n/R; f=2*p*r/(p+r) if p+r else 0
        ps.append(p);rs.append(r);f1s.append(f)
        print(name,q,f"P={p:.3f} R={r:.3f} F1={f:.3f}")
    print(name,"mean P",round(sum(ps)/3,3),"R",round(sum(rs)/3,3),"F1",round(sum(f1s)/3,3))

print("== MRR ==")
for name,runs in (('A',runsA),('B',runsB)):
    v=[]
    for q in ('q1','q2','q3'):
        rr=0
        for i,d in enumerate(runs[q],1):
            if g(q,d)>=1: rr=1/i; break
        v.append(rr); print(name,q,round(rr,4))
    print(name,"MRR",round(sum(v)/3,4))

print("== AP/MAP ==")
for name,runs in (('A',runsA),('B',runsB)):
    aps=[]
    for q in ('q1','q2','q3'):
        s=0;hits=0
        for i,d in enumerate(runs[q],1):
            if g(q,d)>=1:
                hits+=1; s+=hits/i
        ap=s/len(rel[q]); aps.append(ap); print(name,q,f"AP={ap:.4f}")
    print(name,"MAP",round(sum(aps)/3,4))

print("== nDCG exp & linear (all queries) ==")
for gainf,gname in ((lambda x:(2**x-1),'exp'), (lambda x:x,'lin')):
    res={}
    for name,runs in (('A',runsA),('B',runsB)):
        vals=[]
        for q in ('q1','q2','q3'):
            gl=[gainf(g(q,d)) for d in runs[q]]
            ideal=sorted((gainf(v) for v in rel[q].values()),reverse=True)+[0]*(5-len(rel[q]))
            d_=dcg(gl); i_=dcg(ideal)
            vals.append(d_/i_)
            res[(name,q)]=(d_/i_,d_,i_)
            print(gname,name,q,f"DCG={d_:.4f} IDCG={i_:.4f} nDCG={d_/i_:.4f}")
        print(gname,name,"mean",round(sum(vals)/3,4))
    for q in ('q1','q2','q3'):
        a=res[('A',q)][0]; b=res[('B',q)][0]
        print(gname,q,"winner",'A' if a>b else 'B')

print("== ERR gmax=2 and gmax=3 ==")
def err(gains,gmax,k=5):
    tot=0.0; surv=1.0
    for r in range(1,k+1):
        gi=gains[r-1]; Ri=(2**gi-1)/(2**gmax)
        tot += surv*Ri/r
        surv *= (1-Ri)
    return tot
for gmax in (2,3):
    for name,runs in (('A',runsA),('B',runsB)):
        vals=[]
        for q in ('q1','q2','q3'):
            e=err([g(q,d) for d in runs[q]],gmax); vals.append(e)
            print(f"gmax={gmax}",name,q,round(e,4))
        print(f"gmax={gmax}",name,"mean",round(sum(vals)/3,4))

print("== RBP k=5 ==")
def rbp(relev,p,k=5):
    return (1-p)*sum(ri*p**(i-1) for i,ri in enumerate(relev,1))
for name,runs in (('A',runsA),('B',runsB)):
    pass
for p in (0.5,0.8,0.95):
    a=rbp([g('q1',d)/2 for d in runsA['q1']],p); b=rbp([g('q1',d)/2 for d in runsB['q1']],p)
    print(f"p={p} A={a:.4f} B={b:.4f} ceiling={1-p**5:.4f} norm_A={a/(1-p**5):.4f} norm_B={b/(1-p**5):.4f}")

print("== bpref per m_bpref.c ==")
def bpref(run, q, judged_all=True, depth=None):
    R=len(rel[q]); N=7  # judged nonrel out of 10
    nonrel_so_far=0; s=0.0
    seq = run if depth is None else run[:depth]
    for d in seq:
        if g(q,d)>=1:
            s += 1.0 if nonrel_so_far==0 else 1.0 - min(nonrel_so_far,R)/min(N,R)
        else:
            nonrel_so_far+=1
    return s/R
for name,runs in (('A',runsA),('B',runsB)):
    vals=[bpref(runs[q],q) for q in ('q1','q2','q3')]
    print(name,[round(v,4) for v in vals],"mean",round(sum(vals)/3,4))
# dup case: d3' first then rest of A order, full depth 5
dupA={'q1':['d3p','d3','d7','d10','d1'],'q2':['d2p','d2','d4','d7','d8'],'q3':['d6p','d6','d7','d2','d8']}
for q in ('q1','q2','q3'):
    print("dup bpref",q,round(bpref(dupA[q],q),4))
# nDCG with duplicate first for all queries
for gainf,gn in ((lambda x:2**x-1,'exp'),):
    vals=[]
    for q in ('q1','q2','q3'):
        ideal=sorted((gainf(v) for v in rel[q].values()),reverse=True)+[0]*(5-len(rel[q]))
        gl=[gainf(g(q,d)) for d in dupA[q]]
        vals.append(dcg(gl)/dcg(ideal)); print("dup nDCG",q,round(dcg(gl)/dcg(ideal),4))
    print("dup mean",round(sum(vals)/3,4))
# single dup case q1
single=['d3p','d3','d1','d6','u']
gl=[0,3,1,1,0]; ideal=[3,1,1,0,0]
print("single dup DCG",round(dcg(gl),4),"IDCG",round(dcg(ideal),4),"nDCG",round(dcg(gl)/dcg(ideal),4))
# loss per query vs A
print("== stats step 7 ==")
sd=0.11*math.sqrt(2*(1-0.8)); print("sd_diff",round(sd,4))
n=(1.96+0.842)**2*sd**2/0.02**2; print("n",round(n,1))
t=0.026/(sd/math.sqrt(40)); print("t",round(t,3))
from math import sqrt
SE=0.11/sqrt(40); print("SE",round(SE,5),"t",round(0.026/SE,4))
ci=2.023*SE; print("CI halfwidth",round(ci,4),[round(0.026-ci,4),round(0.026+ci,4)])
n1=(1.96+0.842)**2*0.11**2/0.02**2; print("n base",round(n1,1))
n2=(2.807+0.842)**2*0.11**2/0.02**2; print("n bonf",round(n2,1))
mde=2.802*0.11/sqrt(40); print("MDE",round(mde,4))
print("z check", )
