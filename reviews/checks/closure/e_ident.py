# Written with Claude (an AI model). (e): both identifications of F_tau with the census five-form system, symbolically,
# and the four-form (no Wt) Selmer sets on the 37 fibres r <= 13 (do C1..C4 alone force laws A and B?).
import sys, json, math
sys.path.insert(0, '.')
import sympy as sp
s1, s2, t1, t2 = sp.symbols('s1 s2 t1 t2')
C1 = (s1+s2)**2*t1**2 + (s1-s2)**2*t2**2; C2 = (s1-s2)**2*t1**2 + (s1+s2)**2*t2**2
C3 = (s1**2+s2**2)*(t1**2+t2**2) + 2*(s1**2-s2**2)*t1*t2; C4 = (s1**2+s2**2)*(t1**2+t2**2) - 2*(s1**2-s2**2)*t1*t2
Wt = t1**2 + t2**2
def census(m, n, u, v):   # FOUR_POINTS.md sec. 1, homogenised in t = u/v
    S = m**2 + n**2
    F0 = m**2*v**2 + n**2*u**2; F8 = n**2*v**2 + m**2*u**2; G4 = 2*S*(u**2 + v**2)
    return F0, F8, G4, G4 - 8*m*n*u*v, G4 + 8*m*n*u*v
# tower: ratio m:n = s2:s1, (u,v) = (t1+t2, t1-t2)
F0, F8, G4, GL, GU = census(s2, s1, t1+t2, t1-t2)
print("tower  C3=F0, C4=F8, 4C1=GU, 4C2=GL, G4=4N^2 Wt:",
      [sp.expand(a-b)==0 for a,b in [(C3,F0),(C4,F8),(4*C1,GU),(4*C2,GL),(G4,4*(s1**2+s2**2)*Wt)]])
# DM: ratio m:n = (s1-s2):(s1+s2), (u,v) = (t1,t2)
F0, F8, G4, GL, GU = census(s1-s2, s1+s2, t1, t2)
print("DM     C1=F0, C2=F8, 4C4=GL, 4C3=GU, G4=4N^2 Wt:",
      [sp.expand(a-b)==0 for a,b in [(C1,F0),(C2,F8),(4*C4,GL),(4*C3,GU),(G4,4*(s1**2+s2**2)*Wt)]])
# the two ratios of one point of W are edge ratios of the same square: (s1-s2):(s1+s2) and t1:t2 (checked in a_identities
# style here on random points): alpha+beta and alpha+conj(beta) for u=u'=1
from sel import *
names = ['C1','C2','C3','C4']
out = []
for r, s in json.load(open('taus13.json')):
    a, b = r*r - s*s, 2*r*s
    F = forms_tau(a, b); fl = [F[k] for k in names]
    sel, n0, used, dropped = selmer(fl, prime_list(a, b, fl, 200))
    M = abs(a*a - b*b)
    lawA = all(sqfree(t[0]*t[1]*M) == 1 for t in sel); lawB = all(sqfree(t[2]*t[3]) == 1 for t in sel)
    out.append(((r, s), len(sel), lawA, lawB, dropped))
print("four forms C1..C4 only: fibres", len(out), "| A forced", sum(o[2] for o in out), "| B forced", sum(o[3] for o in out),
      "| Sel sizes", sorted(set(o[1] for o in out)), "| dropped", [o for o in out if o[4]])
