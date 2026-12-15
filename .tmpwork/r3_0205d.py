# -*- coding: utf-8 -*-
from fractions import Fraction as F
import math
n={'CQADupStack':13145,'Quora':10000,'TREC-COVID':50,'Touche':49}
N=sum(n.values()); print("N =",N)
bm={'CQADupStack':0.2990,'Quora':0.7890,'TREC-COVID':0.6560,'Touche':0.3670}
dn={'CQADupStack':0.2600,'Quora':0.7500,'TREC-COVID':0.7350,'Touche':0.4250}
print("macro BM25", sum(bm.values())/4, "raw sum", sum(bm.values()))
print("macro Dense", sum(dn.values())/4, "raw sum", sum(dn.values()))
print("macro diff", (sum(dn.values())-sum(bm.values()))/4)
w={k:F(v,N) for k,v in n.items()}
for k in w: print(k,"micro weight", float(w[k]), "%.2f%%"%(float(w[k])*100), "table says", {'CQADupStack':'56,6%','Quora':'43,0%','TREC-COVID':'0,22%','Touche':'0,21%'}[k])
def micro(d, weights=None):
    if weights is None: return sum(d[k]*float(w[k]) for k in d)
    return sum(d[k]*weights[k] for k in d)
# exact
mb=sum(F(str(bm[k]))*w[k] for k in bm); md=sum(F(str(dn[k]))*w[k] for k in dn)
print("micro BM25 exact", float(mb), "Dense exact", float(md), "diff", float(md-mb))
# with rounded weights used in text
wr={'CQADupStack':0.5655,'Quora':0.4302,'TREC-COVID':0.0022,'Touche':0.0021}
print("rounded weights sum", sum(wr.values()))
print("micro BM25 rounded", sum(bm[k]*wr[k] for k in bm), "Dense rounded", sum(dn[k]*wr[k] for k in dn))
print("ratio 25%/micro TREC-COVID:", 0.25/float(w['TREC-COVID']), " vs 116")
print("CQA macro/micro ratio:", 0.5655/0.25)
# BEIR-wide
tot=47282
print("CQA share", 13145/tot*100, "Quora", 10000/tot*100, "both", (13145+10000)/tot*100)
print("1/18=",100/18, "two ds macro", 200/18)
print("ratio shares/macro", ((13145+10000)/tot)/(2/18))
print("TREC-COVID share of BEIR", 50/tot*100, "macro 5.56 ratio", (1/18)/(50/tot))
# variance decomposition
sig=0.28
terms={k: sig**2/v for k,v in n.items()}
S=sum(terms.values())
print("sum 1/n_d", sum(1/v for v in n.values()))
print("Var macro = S/16 =", S/16, "SE=",math.sqrt(S/16), "in points", math.sqrt(S/16)*100)
print("text intermediate 0.0784*0.04058/16 =", 0.0784*0.04058/16)
small=(terms['TREC-COVID']+terms['Touche'])
print("small terms", terms['TREC-COVID'], terms['Touche'], "sum", small, "share %", small/S*100)
print("big share %", (terms['CQADupStack']+terms['Quora'])/S*100)
print("big queries", 13145+10000)
var_micro=sig**2/N; se_micro=math.sqrt(var_micro)
print("SE micro", se_micro, "points", se_micro*100)
print("ratio SE macro/micro", math.sqrt(S/16)/se_micro)
print("CI macro ±", 1.96*math.sqrt(S/16)*100, "CI micro ±", 1.96*se_micro*100)
# MDE at 300
from scipy.stats import norm
z=norm.ppf(0.975)+norm.ppf(0.8)
print("MDE n=300 sd=0.11:", z*0.11/math.sqrt(300)*100)
# question 3 & 4
A={'s1':(900,0.60),'s2':(100,0.40)}; B={'s1':(900,0.62),'s2':(100,0.30)}
ma=(0.60+0.40)/2; mb_=(0.62+0.30)/2
mi_a=(900*0.60+100*0.40)/1000; mi_b=(900*0.62+100*0.30)/1000
print("Q3 macro A",ma,"B",mb_, "diff",(ma-mb_)*100)
print("Q3 micro A",mi_a,"B",mi_b,"diff",(mi_b-mi_a)*100)
sd=0.09;nq=25
SE=sd/math.sqrt(nq); t_=0.03/SE
from scipy.stats import t as td
print("Q4 SE",SE,"t",t_,"p",2*(1-td.cdf(t_,24)))
tc=td.ppf(0.975,24); print("tcrit",tc,"CI",0.03-tc*SE,0.03+tc*SE)
print("MDE normal 2.802*0.09/5 =", 2.802*0.09/5)
t8=td.ppf(0.8,24); print("t.8 df24",t8,"sum",tc+t8,"MDE_t",(tc+t8)*0.09/5)
print("n delta2:", (2.8016*0.09/0.02)**2)
zc=norm.ppf(1-0.05/12); print("z .99583", zc, "sum", zc+norm.ppf(0.8), "n6cmp", ((zc+norm.ppf(0.8))*0.09/0.02)**2)
print("12.11*0.0081/0.0004 =", 12.11*0.0081/0.0004)
