import math, re, itertools
k1,b=1.5,0.75
def idf(N,n): return math.log(1+(N-n+0.5)/(n+0.5))
def contrib(f,L,dl):
    norm=dl*(1-b)+b*L
    return f*(k1+1)/(f+k1*norm) if f>0 else 0.0, norm

# ---- Section bodies (normalized tokens per lesson rules) ----
A="Термін повернення — 14 днів з дати отримання замовлення. Для товарів із порушеним пакетування діє §7.3 Винятки.".split()
B="""Виняток №3: технічно складні товари повертаються лише за наявності висновку сервісного центру. Компенсація доставки у цьому разі не проводиться.""".split()
C="Гарантія на побутову техніку становить 24 місяці. Гарантія не покриває пошкодження, спричинені перепадом напруги в мережі.".split()
D="Ліміт відповідальності за шкоду здоров'ю — 500 000 грн. Франшиза за вікно та перепад тиску — 850 грн.".split()
def norm(tok):
    t=re.sub(r'[—:,\.\№§\'"]',' ',tok.lower())
    return t.replace(' ','') if len(t.strip())>0 else ''
raw={'A':A,'B':B,'C':C,'D':D}
print("RAW word counts:", {k:len(v) for k,v in raw.items()}, "sum", sum(len(v) for v in raw.values()))
normed={k:[norm(t) for t in v] for k,v in raw.items()}
for k,v in normed.items(): print(k,len(v),v[:6],'...',v[-3:])
body_len=[len(normed[x]) for x in 'ABCD']
print("normalized body lengths:",body_len,"sum",sum(body_len))
