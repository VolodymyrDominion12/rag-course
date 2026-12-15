import math, random
# ---- §4 mini corpus ----
g1=(100,250); g2=(400,480); spans=[g1,g2]
A=[(0,150),(150,300),(300,450),(450,600)]
B=[(0,120),(120,260),(260,400),(400,520),(520,600)]
def inter(c,g): return max(0, min(c[1],g[1])-max(c[0],g[0]))
print("== intersections table ==")
for name,cs in (('A',A),('B',B)):
    for c in cs:
        i1=inter(c,g1); i2=inter(c,g2)
        print(f"{name}{cs.index(c)+1} {c} |c&g1|={i1} frac1={i1/150:.4f} |c&g2|={i2} frac2={i2/80:.4f}  w1={i1/(c[1]-c[0]):.4f} w2={i2/(c[1]-c[0]):.4f}")
def gold(cs):
    out=[]
    for idx,c in enumerate(cs):
        if inter(c,g1)/150>=0.5 or inter(c,g2)/80>=0.5 or inter(c,g1)/(c[1]-c[0])>=0.8 or inter(c,g2)/(c[1]-c[0])>=0.8:
            out.append(idx+1)
    return out
print("gold A",gold(A),"gold B",gold(B))

# ---- step1 binary nDCG ----
def ndcg_bin(rel):  # rel list of 0/1 in ranked order
    dcg=sum(1/math.log2(i+2) for i,r in enumerate(rel) if r)
    return dcg
dA=ndcg_bin([0,1,1,0]); dB=ndcg_bin([0,1,0,1,0])
idcg=ndcg_bin([1,1])
print(f"STEP1 DCG_A={dA:.6f} DCG_B={dB:.6f} IDCG={idcg:.6f} nDCG_A={dA/idcg:.4f} nDCG_B={dB/idcg:.4f} diff={(dA-dB)/idcg:.4f}")

# ---- step2 cov-nDCG ----
def gains(cs):
    covered=[0,0]; out=[]
    for c in cs:
        d=[min(len(spans[j]),covered[j]+inter(c,spans[j]))-covered[j] for j in range(2)]
        g=sum(dj/len(spans[j]) for dj,j in zip(d,range(2)))/2
        out.append((c,d,g)); 
        for j in range(2): covered[j]+=d[j]
    return out
def dcg_of(cs,k=10):
    tot=0
    for i,(c,d,g) in enumerate(gains(cs)[:k],start=1): tot+=g/math.log2(i+1)
    return tot
def idcg_greedy(cs,k=10):
    rest=list(cs); covered=[0,0]; tot=0; rank=0
    while rest and rank<k:
        best=None;bestval=-1
        for i,c in enumerate(rest):
            v=sum(max(0,min(len(spans[j]),covered[j]+inter(c,spans[j]))-covered[j])/len(spans[j]) for j in range(2))/2
            if v>bestval: bestval=v; best=i
        if bestval<=0: break
        rank+=1
        tot+=bestval/math.log2(rank+1)
        c=rest[best]
        for j in range(2): covered[j]=min(len(spans[j]),covered[j]+inter(c,spans[j]))
        rest.pop(best)
    return tot,best_order if False else None
idA,_=idcg_greedy(A); idB,_=idcg_greedy(B)
dcA=dcg_of(A); dcB=dcg_of(B)
print(f"STEP2 DCG_A={dcA:.4f} IDCG_A={idA:.4f} cov={dcA/idA:.4f}")
print(f"      DCG_B={dcB:.4f} IDCG_B={idB:.4f} cov={dcB/idB:.4f}  normalized gap={dcA/idA-dcB/idB:.4f} raw gap={dcA-dcB:.4f} ratio={(dcA/idA-dcB/idB)/((dA-dB)/idcg):.2f}")
# per-gain dump
for nm,cs in (('A',A),('B',B)):
    print(nm,[f"{c}:{g:.4f}" for c,d,g in gains(cs)])
# oracle
print("ORACLE B:", f"{idB/idB:.4f}", "ORACLE A:", f"{idA/idA:.4f}")
# single-span variants
def cov_single(cs,sp):
    global spans
    old=spans; spans=[sp]
    d=dcg_of(cs); i,_=idcg_greedy(cs)
    res=d/i; spans=old
    return d,i,res
print("ONLY g1: A",["%.6f"%x for x in cov_single(A,g1)],"B",["%.6f"%x for x in cov_single(B,g1)])
print("ONLY g2: A",["%.6f"%x for x in cov_single(A,g2)],"B",["%.6f"%x for x in cov_single(B,g2)])
# step5 span recall
def spanrecall(cs,k):
    cov=[0,0]
    for c in cs[:k]:
        for j in range(2): cov[j]=min(len(spans[j]),cov[j]+inter(c,spans[j]))
    return [cov[j]/len(spans[j]) for j in range(2)], sum(1 for j in range(2) if cov[j]/len(spans[j])>=0.5)/2
for k in range(1,6):
    fa,ra=spanrecall(A,k); fb,rb=spanrecall(B,k)
    print(f"k={k} A {fa[0]:.3f}/{fa[1]:.3f} sr={ra:.2f} succ={int(ra>0)} | B {fb[0]:.3f}/{fb[1]:.3f} sr={rb:.2f} succ={int(rb>0)}")
# MRR
def mrr(cs):
    for i,c in enumerate(cs,1):
        if inter(c,g1)/150>=0.5 or inter(c,g2)/80>=0.5: return 1/i
def mrr_span(cs):
    vals=[]
    for sp,L in ((g1,150),(g2,80)):
        r=None
        cov=0
        for i,c in enumerate(cs,1):
            cov=min(L,cov+inter(c,sp))
            if cov/L>=0.5: r=i;break
        vals.append(1/r if r else 0)
    return sum(vals)/len(vals)
print("MRR A",mrr(A),"B",mrr(B),"per-span A",f"{mrr_span(A):.4f}","B",f"{mrr_span(B):.4f}")
# step6 token budget 300 chars
def budget(cs,lim=300):
    used=0; cov=[0,0]
    for c in cs:
        if used+(c[1]-c[0])<=lim:
            used+=c[1]-c[0]
            for j,sp in enumerate(spans): cov[j]=min(len(sp),cov[j]+inter(c,sp))
    return used,[cov[j]/len(spans[j]) for j in range(2)]
print("BUDGET A",budget(A),"B",budget(B))
# step7 F1@5
def f1(cs):
    hits=sum(1 for c in cs[:5] if inter(c,g1)/150>=0.5)+sum(1 for c in cs[:5] if inter(c,g2)/80>=0.5)
    p=hits/len(cs); r=hits/2
    return p,r,2*p*r/(p+r)
print("F1@5 A",["%.4f"%x for x in f1(A)],"B",["%.4f"%x for x in f1(B)])
