import math
spans=[(100,250),(400,480)]
A=[(0,150),(150,300),(300,450),(450,600)]
B=[(0,120),(120,260),(260,400),(400,520),(520,600)]
def inter(c,g): return max(0,min(c[1],g[1])-max(c[0],g[0]))
def run(ch,k=10,scale=None):
    # scale: if not None, gain computed only over spans[:scale] i.e. single-span case with S=1 divisor? test both
    pass
# Case "define gain as covering ONE span g1, divide by S=1"
S=[(100,250)]
def dcg_idcg(order,pool):
    covered=[0]*len(S); dcg=0
    for rank,c in enumerate(order[:10],start=1):
        new=min(S[0][1]-S[0][0],covered[0]+inter(c,S[0]))-covered[0]
        covered[0]+=new
        g=new/(S[0][1]-S[0][0])/1.0
        dcg+=g/math.log2(rank+1)
    cov=[0]; pool=list(pool); ideal=0; used=[]
    for rank in range(1,11):
        best=None;bg=-1
        for i,c in enumerate(pool):
            new=min(S[0][1]-S[0][0],cov[0]+inter(c,S[0]))-cov[0]
            gv=new/(S[0][1]-S[0][0])
            if gv>bg: bg=gv;best=i
        if bg<=0: break
        c=pool.pop(best); new=bg*(S[0][1]-S[0][0]); cov[0]=min(S[0][1]-S[0][0],cov[0]+int(round(new)))
        ideal+=bg/math.log2(rank+1)
    return dcg,ideal,dcg/ideal
print("A g1-only:", [round(x,6) for x in dcg_idcg(A,A)])
print("B g1-only:", [round(x,6) for x in dcg_idcg(B,B)])
