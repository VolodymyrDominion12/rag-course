import math
D=70000
# 4.1 tree
leaf=math.ceil(D/100); l1=math.ceil(leaf/6.7); l2=math.ceil(l1/6.7); l3=math.ceil(l2/6.7)
print("nodes:", leaf,l1,l2,l3, "total", leaf+l1+l2+l3)
toks = leaf*100 + (l1+l2+l3)*131
print("layer tok:", l1*131, l2*131, l3*131, "sum new text", (l1+l2+l3)*131, "index total", toks)
inner=l1+l2+l3
print("inner nodes/LLM calls:", inner, "new text", inner*131, "pct", round(inner*131/D*100,2))
print("pool ratio", round((leaf+inner)/leaf*100-100,2),"%")
c1=0.14/682; c2=4/682
print("$/call", c1, c2)
print("doc cost mini", round(inner*c1,4), "gpt4o", round(inner*c2,3), "ratio", round(c2/c1,1))
print("1M docs mini $", round(leaf and inner*1e6*c1/1000,1),"k")
# 4.2
print("flat vec", D/400, "sentences", D/25, "windows tok", D/25*7)
print("auto-merge leaf", D/128)
# 4.3 parent-child expectation
p=[0.5,0.25,0.15,0.10]
terms=[1-(1-x)**5 for x in p]
print("E parents terms", [round(x,3) for x in terms], "sum", round(sum(terms),3))
print("tokens", round(sum(terms)*2000,0))
print("all from one parent prob", round(sum(x**5 for x in p),4))
# 4.3 budget
print("B config b:", 131+100+5*100, "rem", 1024-(131+100+5*100))
# Q2 self-check: 128k doc
D2=128000
L=math.ceil(D2/100); a=math.ceil(L/6.7); b=math.ceil(a/6.7); c=math.ceil(b/6.7); d=math.ceil(c/6.7)
print("128k:", L,a,b,c,d, "inner(gen)",a+b+c, "newtext",(a+b+c)*131, "pct", round((a+b+c)*131/D2*100,3))
print("pool", L+a+b+c+d, "pct+", round((L+a+b+c+d)/L*100-100,2))
print("cost mini", round((a+b+c)*c1,4), "gpt4o", round((a+b+c)*c2,3))
# Q9 sentence window vs parent child
orig=1_000_000*25
print("orig tok", orig, "windows", orig*7, "PC vectors", orig/400, "ratio", (orig/400)/1_000_000)
# 5.3 arithmetic claims
print("QASPER diffs:", 53.1-51.3, 55.7-53.0, 36.6-32.1, "| BM25:", 55.7-50.2, 36.6-26.4)
print("QuALITY:", 62.4-60.4, 62.4-57.3)
print("NarrativeQA ROUEL-L deltas:", 30.87-29.26, 27.93-23.52, 30.94-29.56, "rel%", round((27.93-23.52)/23.52*100,1))
print("QuALITY SBERT/BM25/DPR +1.7/+2.2/+1.6 check unknown baselines")
# DOS
print("DOS-RAPTOR @30K", 93.1-85.0, "@20K", 91.4-84.4, "@10K",90.0-82.4,"@5K",85.9-79.0,"@1.5K",75.6-73.8, "Vanilla-DOS@1.5",76.2-75.6)
# NavTree QuALITY gaps
print("RAPTOR vs flat @1024:", 71.0-68.1, 71.6-68.1, 72.1-68.1, 72.2-68.1)
print("@2000:", 76.4-71.3, 76.7-71.3, 76.6-71.3, 77.0-71.3)
# compression consistency
print("0.28*(6.7*85.6)=", round(0.28*6.7*85.6,1), "131/85.6=", round(131/85.6,2))
