import math
from itertools import product

g1=(100,250); g2=(400,480)
spans=[g1,g2]
A=[(0,150),(150,300),(300,450),(450,600)]
B=[(0,120),(120,260),(260,400),(400,520),(520,600)]

def inter(c,g): return max(0, min(c[1],g[1]) - max(c[0],g[0]))

# ---- step 1: classic nDCG@10 binary qrels (IDCG over full relevant set)
def rel_rule(c):
    # chunk relevant if |c∩g|/|g| >= 0.5 for some span
    return any(inter(c,g)/(g[1]-g[0]) >= 0.5 for g in spans)
def ndcg_binary(order):
    dcg=sum(1/math.log2(i+2) for i,c in enumerate(order) if rel_rule(c))
    nrel=sum(1 for c in order if rel_rule(c))
    idcg=sum(1/math.log2(i+2) for i in range(nrel))
    return dcg,idcg,dcg/idcg
for name,ch in [('A',A),('B',B)]:
    d,i,v=ndcg_binary(ch)
    print(f"step1 {name}: DCG={d:.6f} IDCG={i:.6f} nDCG={v:.4f}")

# ---- step 2: cov-nDCG
def gain(c,covered):
    tot=0.0
    for j,g in enumerate(spans):
        new = min(g[1]-g[0], covered[j]+inter(c,g)) - covered[j]
        tot += new/(g[1]-g[0])
    return tot/len(spans), [min(g[1]-g[0], covered[j]+inter(c,g))-covered[j] for j,g in enumerate(spans)]

def dcg_of(order,k=10):
    covered=[0]*len(spans); dcg=0.0; rows=[]
    for rank,c in enumerate(order[:k],start=1):
        gv,new=gain(c,covered)
        for j,n in enumerate(new): covered[j]+=n
        contrib=gv/math.log2(rank+1)
        dcg+=contrib
        rows.append((rank,c,new,gv,math.log2(rank+1),contrib,dcg))
    return dcg,rows

def idcg_greedy(pool,k=10):
    covered=[0]*len(spans); pool=list(pool); ideal=0.0; order=[]
    for rank in range(1,min(k,len(pool))+1):
        best=None;bg=-1
        for idx,c in enumerate(pool):
            gv,_=gain(c,covered)
            if gv>bg+1e-15: bg=gv;best=idx
        if bg<=0: break
        c=pool.pop(best); order.append(c)
        gv,new=gain(c,covered)
        for j,n in enumerate(new): covered[j]=min(spans[j][1]-spans[j][0], covered[j]+n)
        ideal+=gv/math.log2(rank+1)
    return ideal,order

for name,ch in [('A',A),('B',B)]:
    d,rows=dcg_of(ch)
    i,order=idcg_greedy(ch)
    print(f"step2 {name}: DCG={d:.4f} IDCG={i:.4f} cov-nDCG={d/i:.4f} greedy={order}")
    for r in rows: print("   ",r[0],r[1],"new",r[2],f"gain={r[3]:.4f} log={r[4]:.4f} add={r[5]:.4f} cum={r[6]:.4f}")

# ---- oracle ranking
for name,ch in [('A',A),('B',B)]:
    i,order=idcg_greedy(ch)
    d,_=dcg_of(order)
    print(f"oracle {name}: order={order} DCG={d:.4f} IDCG={i:.4f} ratio={d/i:.4f}")

# ---- step 4 sensitivity: only g1 as spans, and only g2
def run(spanset,label):
    globals()['spans']=spanset
    out={}
    for name,ch in [('A',A),('B',B)]:
        d,_=dcg_of(ch); i,_=idcg_greedy(ch)
        out[name]=(round(d,4),round(i,4),round(d/i,6))
    print(label,out)
run([g1],"only g1 (S=1):")
run([g2],"only g2:")
globals()['spans']=[g1,g2]

# ---- step 5 span recall @k, success@k, MRR
def span_recall(order,k):
    cov=[0]*len(spans)
    for c in order[:k]:
        for j,g in enumerate(spans): cov[j]=min(g[1]-g[0], cov[j]+inter(c,g))
    fr=[cov[j]/(spans[j][1]-spans[j][0]) for j in range(len(spans))]
    found=sum(1 for f in fr if f>=0.5)
    return fr, found/len(spans), int(all(f>=0.5 for f in fr))
for name,ch in [('A',A),('B',B)]:
    for k in range(1,6):
        fr,sr,su=span_recall(ch,k)
        print(f"step5 {name} k={k}: frac=({fr[0]:.3f},{fr[1]:.3f}) span-recall={sr:.2f} success={su}")
# query MRR (first binary-relevant chunk)
for name,ch in [('A',A),('B',B)]:
    r=[i+1 for i,c in enumerate(ch) if rel_rule(c)][0]
    print(f"query-MRR {name}: first rel rank={r} mrr={1/r:.4f}")
# per-span MRR
for name,ch in [('A',A),('B',B)]:
    vals=[]
    for j,g in enumerate(spans):
        rr=None
        for i,c in enumerate(ch,start=1):
            if inter(c,g)/(g[1]-g[0])>=0.5: rr=i;break
        vals.append(1/rr)
    print(f"per-span MRR {name}: ranks-> {[round(v,4) for v in vals]} mean={sum(vals)/len(vals):.4f}")

# ---- step 6 token budget coverage: 100 tokens = 300 chars, consume whole chunks only
def budget_cov(order,budget=300):
    used=0; cov=[0]*len(spans)
    for c in order:
        L=c[1]-c[0]
        if used+L>budget: break
        used+=L
        for j,g in enumerate(spans): cov[j]=min(g[1]-g[0], cov[j]+inter(c,g))
    fr=[cov[j]/(spans[j][1]-spans[j][0]) for j in range(len(spans))]
    return used,fr,sum(fr)/len(fr)
for name,ch in [('A',A),('B',B)]:
    print(f"budget {name}:",budget_cov(ch))

# ---- step 7 F1@5 Qu-style
for name,ch in [('A',A),('B',B)]:
    top=ch[:5]
    hits=set()
    for c in top:
        for j,g in enumerate(spans):
            if inter(c,g)/(g[1]-g[0])>=0.5: hits.add(j)
    prec=len(hits)/len(top); rec=len(hits)/len(spans)
    f1=2*prec*rec/(prec+rec)
    print(f"F1@5 {name}: |top|={len(top)} hits={len(hits)} p={prec:.3f} r={rec:.3f} F1={f1:.4f}")
