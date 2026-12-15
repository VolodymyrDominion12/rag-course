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
C={'q1':['d3p','d1p','d6p','d9p','d2p'],'q2':['d4p','d9p','d2p','d8p','d10p'],'q3':['d6p','d3p','d9p','d1p','d2p']}
for q in ['q1','q2','q3']:
    print('C',q,'nDCG=%.4f'%ndcg(q,C[q]))
print('C mean %.4f'%(sum(ndcg(q,C[q]) for q in C)/3))
s=0.11;n=40;d=0.026
SE=s/math.sqrt(n); t=d/SE
print('SE=%.4f t=%.3f'%(SE,t))
# sd of paired diffs with rho
sig=0.11; rho=0.8
sd_d = sig*math.sqrt(2*(1-rho))
print('sd diff rho=0.8 -> %.4f'%sd_d)
z1,zb=1.96,0.842
for ss,dl in [(0.11,0.02),(sd_d,0.02)]:
    n=(z1+zb)**2*ss**2/dl**2
    print('s=%.4f Delta=0.02 n=%.1f'%(ss,n))
