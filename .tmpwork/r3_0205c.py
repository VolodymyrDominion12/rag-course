# -*- coding: utf-8 -*-
import math
from scipy.stats import t as tdist, norm
print("scipy ok")
sd=0.11; n=40
print("SE", sd/math.sqrt(n))
print("t = 0.026/SE =", 0.026/(sd/math.sqrt(n)))
df=n-1
print("two-sided p:", 2*(1-tdist.cdf(0.026/(sd/math.sqrt(n)), df)))
tcrit=tdist.ppf(0.975, df)
print("t crit .975 df39:", tcrit, "CI:", 0.026-tcrit*sd/math.sqrt(n), 0.026+tcrit*sd/math.sqrt(n))
t80=tdist.ppf(0.80, df)
print("t .80 df39:", t80, "sum:", tcrit+t80, "MDE_t:", (tcrit+t80)*sd/math.sqrt(n))
z=norm.ppf(0.975)+norm.ppf(0.8); print("normal z sum:", z, "MDE_norm:", z*sd/math.sqrt(n))
def nreq(delta, mult):
    return (mult*sd/delta)**2
for d,m,lbl in [(0.05,z,''),(0.03,z,''),(0.02,z,''),(0.01,z,''),(0.02,norm.ppf(1-0.025/10)+norm.ppf(0.8),'bonf m=10'),(0.02,norm.ppf(1-0.025/4)+norm.ppf(0.8),'bonf m=4')]:
    print(lbl or 'plain', "delta",d,"mult",round(m,4),"n=",nreq(d,m), "ceil", math.ceil(nreq(d,m)))
# rule of three for tau
for rho in [0.33,0.145,0.011]:
    print("rho",rho,"tau",1-2*rho)
for tau in [0.978]:
    print("tau",tau,"rho",(1-tau)/2, "pct", (1-tau)/2*100, "1 in", 1/((1-tau)/2))
