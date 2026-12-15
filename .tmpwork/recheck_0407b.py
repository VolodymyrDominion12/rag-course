import math, random
g1=(100,250); g2=(400,480)
A=[(0,150),(150,300),(300,450),(450,600)]
B=[(0,120),(120,260),(260,400),(400,520),(520,600)]
def inter(c,g): return max(0, min(c[1],g[1])-max(c[0],g[0]))

def run(cs, spans, k=10, verbose=False):
    L=[g[1]-g[0] for g in spans]; S=len(spans)
    def gain_list(order):
        covered=[0]*S; out=[]; dcg=0.0
        for i,c in enumerate(order[:k],start=1):
            d=[min(L[j], covered[j]+inter(c,spans[j]))-covered[j] for j in range(S)]
            # but new chars must exclude ALREADY covered positions -> use sets
            d=[]
            for j in range(S):
                newc=len(set(range(*c)) & set(range(*spans[j])) - set(range(*spans[j])) )  # placeholder
            # proper: track covered char positions per span
            out.append(None)
        return None
    # proper implementation with position sets
    covered=[set() for _ in range(S)]
    gains=[]; dcg=0.0
    for i,c in enumerate(cs[:k],start=1):
        cs_set=set(range(*c)); tot=0.0
        gl=[]
        for j in range(S):
            sp=set(range(*spans[j]))
            new=len((cs_set & sp) - covered[j])
            gl.append(new/L[j])
            covered[j] |= (cs_set & sp)
        g=sum(gl)/S
        gains.append(g)
        dcg += g/math.log2(i+1)
    if verbose: print("   gains:", [f"{x:.4f}" for x in gains], f"DCG={dcg:.4f}")
    # IDCG greedy max-marginal-coverage over this condition's chunks
    rest=list(cs); cov2=[set() for _ in range(S)]; ideal=0.0; order=[]
    for rank in range(1, min(k,len(rest))+1):
        best=None; bv=-1
        for idx,c in enumerate(rest):
            cs_set=set(range(*c)); v=0.0
            for j in range(S):
                sp=set(range(*spans[j])); v+= len((cs_set & sp)-cov2[j])/L[j]
            v/=S
            if v>bv: bv=v; best=idx
        if bv<=0: break
        c=rest[best]; cs_set=set(range(*c))
        for j in range(S): cov2[j] |= (cs_set & set(range(*spans[j])))
        ideal += bv/math.log2(rank+1); order.append(c); rest.pop(best)
    if verbose: print("   ideal order:",order,f"IDCG={ideal:.4f}", "cov-nDCG=", f"{dcg/ideal:.6f}" if ideal else 0)
    return dcg, ideal, (dcg/ideal if ideal else 0.0), order

print("=== STEP 2 (both spans) ===")
for nm,cs in (('A',A),('B',B)):
    print(nm+":"); run(cs,[g1,g2],verbose=True)
print("=== STEP 4a scale-invariance check: divide by 1 instead of 2 ===")
for nm,cs in (('A',A),('B',B)):
    d,i,r,_=run(cs,[g1]); print(f"{nm} only-g1-as-single-span: DCG={d:.6f} IDCG={i:.6f} ratio={r:.6f}")
print("=== STEP 4b only g2 ===")
for nm,cs in (('A',A),('B',B)):
    d,i,r,_=run(cs,[g2]); print(f"{nm} only-g2: DCG={d:.4f} IDCG={i:.4f} ratio={r:.4f}")
print("=== ORACLE ranking (both spans) ===")
ordB=[B[3],B[1],B[0],B[2],B[4]]
ordA=[A[1],A[2],A[3],A[0]]
def dcg_order(order,spans,k=10):
    L=[g[1]-g[0] for g in spans]; S=len(spans)
    covered=[set() for _ in range(S)]; dcg=0.0
    for i,c in enumerate(order[:k],start=1):
        cs_set=set(range(*c)); v=0.0
        for j in range(S):
            sp=set(range(*spans[j])); v+=len((cs_set&sp)-covered[j])/L[j]; covered[j]|=(cs_set&sp)
        dcg+= (v/S)/math.log2(i+1)
    return dcg
dBo=dcg_order(ordB,[g1,g2]); dAo=dcg_order(ordA,[g1,g2])
_,iA,_,_=run(A,[g1,g2]); _,iB,_,_=run(B,[g1,g2])
print(f"oracle B DCG={dBo:.4f} vs IDCG_B={iB:.4f} ratio={dBo/iB:.4f}")
print(f"oracle A DCG={dAo:.4f} vs IDCG_A={iA:.4f} ratio={dAo/iA:.4f}")
