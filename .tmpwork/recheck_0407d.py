import math, random
g1=(100,250); g2=(400,480); spans=[g1,g2]
A=[(0,150),(150,300),(300,450),(450,600)]
B=[(0,120),(120,260),(260,400),(400,520),(520,600)]
def inter(c,g): return max(0,min(c[1],g[1])-max(c[0],g[0]))
def cov(cs,S_div,k=10):
    L=[x[1]-x[0] for x in spans]; n=len(spans)
    covered=[set() for _ in range(n)]; dcg=0.0
    for i,c in enumerate(cs[:k],1):
        s=set(range(*c)); v=sum(len((s&set(range(*spans[j])))-covered[j])/L[j] for j in range(n))
        for j in range(n): covered[j]|=(s&set(range(*spans[j])))
        dcg+=(v/S_div)/math.log2(i+1)
    rest=list(cs); cov2=[set() for _ in range(n)]; ideal=0.0; order=[]
    for rank in range(1,min(k,len(rest))+1):
        best=None;bv=-1
        for idx,c in enumerate(rest):
            s=set(range(*c)); v=sum(len((s&set(range(*spans[j])))-cov2[j])/L[j] for j in range(n))/S_div
            if v>bv: bv=v;best=idx
        if bv<=0: break
        s=set(range(*rest[best]))
        for j in range(n): cov2[j]|=(s&set(range(*spans[j])))
        ideal+=bv/math.log2(rank+1); order.append(best); rest.pop(best)
    return dcg,ideal,dcg/ideal,order
print("=== step4a literal reading (both spans, divide by S=1) ===")
for nm,cs in (('A',A),('B',B)):
    d,i,r,o=cov(cs,1); print(f"{nm}: DCG={d:.6f} IDCG={i:.6f} ratio={r:.6f}")
print("=== step4b only g2 (S=1) ===")
spans=[g2]
for nm,cs in (('A',A),('B',B)):
    d,i,r,o=cov(cs,1); print(f"{nm}: DCG={d:.4f} IDCG={i:.4f} ratio={r:.4f}")
spans=[g1,g2]
print("=== per-span MRR ===")
for nm,cs in (('A',A),('B',B)):
    tot=0
    for j,(sp,L) in enumerate(zip(spans,[150,80])):
        covn=0;rank=None
        for i,c in enumerate(cs,1):
            covn=min(L,covn+inter(c,sp))
            if covn/L>=0.5: rank=i;break
        print(f"  {nm} span{j+1} first-hit rank={rank}", end='; ')
        tot+=1/rank
    print(f"=> MRR_span={tot/2:.4f}")
print("=== Q7 Bonferroni ===")
from statistics import NormalDist
nd=NormalDist(); za=nd.inv_cdf(1-0.05/56); zb=nd.inv_cdf(0.8)
print("two-sided alpha/m: z=",round(za,4),"sum=",round(za+zb,4),"n=",(round(((za+zb)/0.11)**2)))
za2=nd.inv_cdf(1-0.05/28); print("one-sided-ish (lesson): z=",round(za2,4),"sum=",round(za2+zb,4),"n=",(round(((za2+zb)/0.11)**2)))
print("=== §9.3 sim with t-dist ===")
random.seed(7)
def tcdf(t,df):
    # normal approx fallback + proper via incomplete beta
    import math
    x=df/(df+t*t)
    def betainc(a,b,x,iters=200):
        # simple continued fraction not needed; use series for our purposes
        pass
    return None
for n in (20,50,100,500,2000,10000):
    sig=0;s=0;reps=400
    for _ in range(reps):
        x=[(0.02 if random.random()<0.3 else 0.0)+random.gauss(0,0.18) for _ in range(n)]
        m=sum(x)/n; s+=m
        sd=math.sqrt(sum((v-m)**2 for v in x)/(n-1))
        t=m/(sd/math.sqrt(n))
        p=2*(1-0.5*(1+math.erf(abs(t)/math.sqrt(2))))
        if p<0.05: sig+=1
    print(f"n={n}: mean={s/reps:.4f} power={sig/reps:.3f}")
