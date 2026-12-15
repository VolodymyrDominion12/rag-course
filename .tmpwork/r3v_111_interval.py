import math

def cov_ndcg(ranked_chunks, spans, k=10):
    """gain = середня частка НОВИХ покритих символів gold-спанів."""
    def new_chars(c, covered):                       # Δ per span, у символах
        return [max(0, min(len(g), covered[i] + (min(c[1],g[1])-max(c[0],g[0]))) - covered[i])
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

doc_len=600
spans=[(100,250),(400,480)]
A=[(0,150),(150,300),(300,450),(450,600)]
B=[(0,120),(120,260),(260,400),(400,520),(520,600)]
print("interval-patch A =", round(cov_ndcg(A,spans),4), "expected 0.8821")
print("interval-patch B =", round(cov_ndcg(B,spans),4), "expected 0.6885")
