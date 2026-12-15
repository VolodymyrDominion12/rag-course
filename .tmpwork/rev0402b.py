import math, itertools
T=1_000_000
print("== §3.5 table ==")
for C,O in [(512,0),(512,51),(512,128),(256,64),(1024,256)]:
    h=C-O
    k1=math.ceil(T/h); k2=math.ceil((T-C)/h)+1
    # start-based loop: windows D[i:i+C] clipped at T
    tot=0; i=0; n=0
    while i<T:
        j=min(i+C,T); tot+=j-i; i+=h; n+=1
    print(f"C={C} O={O} h={h} k1={k1} k2={k2} saved={tot} infl={(tot/T-1)*100:.3f}%")
print("== Q3: T=4e6 ==")
for C,O in [(512,128),(1024,256)]:
    h=C-O; k1=math.ceil(4_000_000/h); k2=math.ceil((4_000_000-C)/h)+1
    tot=0;i=0;n=0
    while i<4_000_000:
        j=min(i+C,4_000_000); tot+=j-i; i+=h; n+=1
    print(C,O,"k1",k1,"k2",k2,"saved",tot,f"infl {(tot/4_000_000-1)*100:.4f}%")
    # alt formula variant: last window guaranteed to reach T
    tot2 = (k2-1)*C + min(C, 4_000_000-(k2-1)*h)
    print("   alt-loop saved",tot2, f"{(tot2/4_000_000-1)*100:.4f}%")
print("== Run A ==")
N,S,O=3153,400,50; h=S-O
lens=[];i=0
while i<N:
    j=min(i+S,N); lens.append(j-i); i+=h
print("n",len(lens),"sum",sum(lens), "infl%", (sum(lens)/N-1)*100, "formula", O/h*100)
print("ceil(N/h)",math.ceil(N/h), "alt", math.ceil((N-S)/h)+1)
print("counterfactual no-tail:", [S]*8, sum([S]*8), (sum([S]*8)/N-1)*100)
print("with forced tail:", len(lens[:9]), sum(lens[:9]), (sum(lens[:9])/N-1)*100)
print("== §11.2 derivative ==")
for x in (0.1,0.25,0.5):
    print(x, "f=",x/(1-x), "f'=",1/(1-x)**2)
print("== §11.3 sizes ==")
P=256_885_003; Ps=41_393_528
print(P/Ps, P*4096, P*4096/1e9, P*4096/2**30, Ps*4096/1e9, Ps*4096/2**30, Ps*4096/2**20)
print("== §11.5 fill ==")
E=[391,381,370,353,261]; F=[249,294,230,264,273,277,170]
print([round(v/400*100,1) for v in E], round(sum(E)/len(E)/400*100,1))
print([round(v/300*100,1) for v in F], round(sum(F)/len(F)/300*100,1))
print("== §4.1 densities ==")
print(3153/1759, 3153/1084, 1759/1084, 512*1.79, 512*2.91, 512*(3153/1759), 512*(3153/1084))
print("blocks sum", sum([31,413,408,35,315,330,33,278,342,365,319,262]))
sent={'б1':[105,67,239],'б2':[135,107,164],'б4':[59,190,64],'б5':[155,174],'б7':[153,124],'б8':[90,94,156],'б9':[51,99,43,81,87],'б10':[99,158,60],'б11':[74,186]}
tot=sum(sum(v) for v in sent.values()); cnt=sum(len(v) for v in sent.values())
print("sent count",cnt,"sum",tot,"diff",3131-tot, "seams", sum(len(v)-1 for v in sent.values()))
allv=sorted(x for v in sent.values() for x in v); print("median", allv[len(allv)//2-1:len(allv)//2+1], "max", max(allv))
print("== runs B/C/D sums ==")
B=[31,413,408,352,365,313,342,365,319,261]; C_=[31,400,58,400,54,352,365,313,342,365,319,261]
print("B",len(B),sum(B),(sum(B)/3153-1)*100)
print("C",len(C_),sum(C_),(sum(C_)/3153-1)*100)
Ech=[691,675,676,624,482]; Fch=[446,506,412,489,495,473,323]
print("E",sum(Ech),(sum(Ech)/3153-1)*100, "F",sum(Fch),(sum(Fch)/3153-1)*100)
print("A tok", 1999/1759*100, "B",1780/1759*100,"C",1832/1759*100,"D",1765/1759*100,"E",1756/1759*100,"F",1757/1759*100)
print("D mean", 3109/33, "min/max ok")
print("== ingest ratios ==")
for a,b in [(30.43,0.04),(30.43,5.63),(389.25,5.63),(389.25,0.04),(146.85,0.04)]:
    print(a,"/",b,"=",round(a/b,1))
