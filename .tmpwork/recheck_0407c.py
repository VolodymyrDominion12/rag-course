import math, random
g1=(100,250); g2=(400,480)
A=[(0,150),(150,300),(300,450),(450,600)]
B=[(0,120),(120,260),(260,400),(400,520),(520,600)]
def inter(c,g): return max(0,min(c[1],g[1])-max(c[0],g[0]))
def cov(cs,spans,S_div,k=10):
    L=[g[1]-g[0] for g in spans]; n=len(spans)
    covered=[set() for _ in range(n)]; dcg=0.0
    for i,c in enumerate(cs[:k],start=1):
        s=set(range(*c)); v=0.0
        for j in range(n):
            sp=set(range(*spans[j])); v+=len((s&sp)-covered[j])/L[j]; covered[j]|=(s&sp)
        dcg+=(v/S_div)/math.log2(i+1)
    rest=list(cs); cov2=[set() for _ in range(n)]; ideal=0.0
    for rank in range(1,min(k,len(rest))+1):
        best=None;bv=-1
        for idx,c in enumerate(rest):
            s=set(range(*c)); v=sum(len((s&set(range(*spans[j])))-cov2[j])/L[j] for j in range(n))/S_div
            if v>bv: bv=v;best=idx
        if bv<=0: break
        s=set(range(*rest[best]))
        for j in range(n): cov2[j]|=(s&set(range(*spans[j])))
        ideal+=bv/math.log2(rank+1); rest.pop(best)
    return dcg,ideal,dcg/ideal
print("--- claim (a): gain over g1 only, divided by S=2 ---")
for nm,cs in (('A',A),('B',B)):
    d,i,r=cov(cs,[g1],2); print(f"{nm}: DCG={d:.6f} IDCG={i:.6f} ratio={r:.6f}")
print("--- alt reading: both spans but denominator S=1 (pure scale) ---")
for nm,cs in (('A',A),('B',B)):
    d,i,r=cov(cs,[g1,g2],1); print(f"{nm}: DCG={d:.6f} IDCG={i:.6f} ratio={r:.6f}")
print("--- alt reading: single span g1, divide by 1 ---")
for nm,cs in (('A',A),('B',B)):
    d,i,r=cov(cs,[g1],1); print(f"{nm}: DCG={d:.6f} IDCG={i:.6f} ratio={r:.6f}")

print("=== POWER TABLE ===")
z=lambda p: __import__('statistics').NormalDist().inv_cdf(p)
za=z(1-0.05/2); zb=z(0.8)
print(f"z_0.975={za:.4f} z_0.8={zb:.4f} sum={za+zb:.4f}")
for dz in (0.033,0.06,0.11,0.20,0.50):
    print(f"d_z={dz}: n={((za+zb)/dz)**2:.1f}")
# Bonferroni variant used in Q7 answer
zp=z(1-0.05/2/28); print(f"Bonferroni z={zp:.4f} sum={zp+zb:.4f} n@0.11={((zp+zb)/0.11)**2:.0f}")

print("=== SIMULATION (§9.3) ===")
random.seed(7)
mu=0.02; frac=0.30; sd=0.18; reps=400
for n in (20,50,100,500,2000,10000):
    tot=0; sig=0; s=0.0
    for _ in range(reps):
        d=[mu if random.random()<frac else 0.0 for _ in range(n)]
        noise=[random.gauss(0,sd) for _ in range(n)]
        x=[a+b for a,b in zip(d,noise)]
        m=sum(x)/n; s+=m
        # two-sided t-test normal approx
        sd_x=math.sqrt(sum((v-m)**2 for v in x)/(n-1))
        t=m/(sd_x/math.sqrt(n))
        p=2*(1-0.5*(1+math.erf(abs(t)/math.sqrt(2))))
        if p<0.05: sig+=1
    print(f"n={n}: mean effect={s/reps:.4f} power={sig/reps:.3f}")

print("=== SIGN TEST ===")
from math import comb
def sign_p(k,n): 
    return sum(comb(n,i) for i in range(k,n+1))*2/(2**n)
for k,n in ((14,20),(17,20)):
    print(f"{k}/{n}: p={sign_p(k,n):.4f}")

print("=== §6.3 ECONOMICS ===")
print("input per call:",8000+800+50, "per corpus:", (8000+800+50)*10**6*10/1e9,"B tokens")
print("cost @1.02/1M doc tokens:", 10**6*8000/10**6*1.02)
print("[7] rate scaled:", 9.60*100, 14.73*100)
for v in (0.26,5.26): print(f"docs/s={v}: {10**6/v/3600:.1f} h = {10**6/v/3600/24:.1f} d")
for s in (0.133,2.036): print(f"s/doc={s}: {10**6*s/86400:.2f} d")
print("SEISMOS vs Fixed s/doc ratio:", 0.133/0.0004)
print("1670x check 1854/1.11 =", 1854/1.11)
print("=== §1.1 ratios ===")
print("0.190/0.113 =", 0.190/0.113, "-> +%", (0.190-0.113)/0.113*100)
print("F1 gap:", 0.113-0.105)
print("Anthropic Fail@20:", (5.7-2.9)/5.7*100)
print("=== Q4 power ===")
dz=0.012/0.15; print("d_z=",dz,"n=",((za+zb)/dz)**2)
print("=== Q7 ===")
print("n at 0.11 =", (2.802/0.11)**2, " with 3.757:", (3.757/0.11)**2)
print("=== §11.2 second wing ===")
print("40/150 =", 40/150)
print("=== §3.6 last row delta ===")
print("0.8135-0.6924 =", 0.8135-0.6924)
print("=== §5.2 proposition drop ===")
print("(0.3484-0.4303)/0.4303*100 =", (0.3484-0.4303)/0.4303*100)
print("paragraph->proposition -15..-27%? also vs Semantic:", (0.3484-0.4104)/0.4104*100)
print("=== §10.3 GutenQA density ===")
print("39.3/146506*100 =", 39.3/146506*100)
print("Qasper:",239.4/4200*100,"OHRBench:",36.5/5400*100)
