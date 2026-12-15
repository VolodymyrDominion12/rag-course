import math

def cov_ndcg(ranked_chunks, spans, k=10):
    """gain = середня частка НОВИХ покритих символів gold-спанів."""
    def new_chars(c, covered):                       # Δ per span, у символах
        return [max(0, min(len(g), covered[i] + len(set(c) & set(g))) - covered[i])
                for i, g in enumerate(spans)]
    def score(order):                                # DCG за заданим порядком
        covered, dcg = [0] * len(spans), 0.0
        for rank, c in enumerate(order[:k], start=1):
            delta = new_chars(c, covered)
            for i, d in enumerate(delta):
                covered[i] += d
            gain = sum(d / len(g) for d, g in zip(delta, spans)) / len(spans)
            dcg += gain / math.log2(rank + 1)
        return dcg
    ideal, rest, covered = 0.0, list(ranked_chunks), [0] * len(spans)   # greedy max-coverage
    for rank in range(1, min(k, len(rest)) + 1):
        best = max(range(len(rest)), key=lambda i: sum(
            max(0, min(len(g), covered[j] + len(set(rest[i]) & set(g))) - covered[j])
            / len(g) for j, g in enumerate(spans)) / len(spans))
        g = sum(new_chars(rest[best], covered)[j] / len(spans[j])
                for j in range(len(spans))) / len(spans)
        if g <= 0: break
        ideal += g / math.log2(rank + 1)
        for j in range(len(spans)):
            covered[j] = min(len(spans[j]), covered[j] + len(set(rest[best]) & set(spans[j])))
        rest.pop(best)
    return score(ranked_chunks) / ideal if ideal else 0.0

# ---- test harness with distinct characters (correct data model) ----
doc = "".join(chr(0x4e00+i) for i in range(600))   # 600 unique chars
def sub(a,b): return doc[a:b]
spans=[sub(100,250), sub(400,480)]
A=[sub(0,150), sub(150,300), sub(300,450), sub(450,600)]
B=[sub(0,120), sub(120,260), sub(260,400), sub(400,520), sub(520,600)]
print("A =", round(cov_ndcg(A,spans),4), " expected 0.8821")
print("B =", round(cov_ndcg(B,spans),4), " expected 0.6885")
print("oracle A =", round(cov_ndcg([A[1],A[2],A[3],A[0]],spans),4))
print("oracle B =", round(cov_ndcg([B[3],B[1],B[0],B[2],B[4]],spans),4))

