import re,math
lines=open('modules/04-chunking/04.06-hierarchical.md').read().split('\n')
def L(n): return lines[n-1]
# §4.2 row 300 auto-merging
print("row300:", L(300))
D=70000
for s in (2048,512,128):
    print(s, math.ceil(D/s), math.ceil(D/s)*s)
print("sum all levels:", sum(math.ceil(D/s)*s for s in (2048,512,128)))
print("leaves:", math.ceil(D/128))
# Q9 parent-child chain
q9=L(749)
print("\nQ9:", q9[:400])
T=10**6*25
print("1M sentences x25tok =", T, "= %.1e"%T)
print("parent-child vectors if corpus = 2,5e7 tok:", T/400, "ratio vs 1e6:", 1e6/(T/400))
print("parent-child vectors if corpus = 1,75e8 tok:", 1.75e8/400)
# §3.6 (в) chunk counts
print("\n@1024..2000 with 100-tok leaves:", 1024//100, "..", 2000//100, " lesson says 7–14")
