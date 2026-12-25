# Written with Claude (an AI model). BAK_W task 1: express Bak's (m, S, D) for a point of W in terms of tau, sigma.
# Uses the repository's square construction (surface_w/reduction/verify.py build(), read-only) symbolically.
import sympy as sp
r,s,p,q = sp.symbols('r s p q', integer=True)
I = sp.I
tau, sig = r+I*s, p+I*q
def ri(z): z=sp.expand(z); return sp.re(z), sp.im(z)
# repository: G = tau*sigma, G2 = tau*conj(sigma); z2+i z8 = (1+i)G^2 ; z4+i z6 = (1+i)G2^2 ; centre^2 E = (N(tau)N(sigma))^2
G = sp.expand(tau*sig); G2 = sp.expand(tau*sp.conjugate(sig).subs({sp.conjugate(p):p, sp.conjugate(q):q}))
z2,z8 = ri((1+I)*G**2); z4,z6 = ri((1+I)*G2**2)
Nt, Ns = r*r+s*s, p*p+q*q
E = (Nt*Ns)**2
A2,A8,A4,A6 = [sp.expand(v**2) for v in (z2,z8,z4,z6)]
assert sp.expand(A2+A8-2*E)==0 and sp.expand(A4+A6-2*E)==0
a = sp.expand(A8-A2+A6-A4); b = sp.expand(A8-A2-A6+A4)
grid = [[4*E+a, 4*A2, 4*E+b],[4*A4, 4*E, 4*A6],[4*E-b, 4*A8, 4*E-a]]
# magic
S0 = sp.expand(sum(grid[0]))
lines = [grid[0],grid[1],grid[2],[g[0] for g in grid],[g[1] for g in grid],[g[2] for g in grid],[grid[0][0],grid[1][1],grid[2][2]],[grid[0][2],grid[1][1],grid[2][0]]]
assert all(sp.expand(sum(l)-S0)==0 for l in lines)
# Bak: entries m + iS + jD. Here (scaled by 4): m = 4E, the two steps are a and b (corner half-differences).
s1, s2 = ri(tau**2); t1, t2 = ri(sig**2)
mt = s1*s2; ms = t1*t2
D1 = sp.expand(a/4); D2 = sp.expand(b/4)   # in units where the centre is E
print('a/4 == 2 s1 s2 (t1^2 - t2^2):', sp.expand(D1 - 2*s1*s2*(t1**2-t2**2))==0)
print('b/4 == 2 t1 t2 (s1^2 - s2^2):', sp.expand(D2 - 2*t1*t2*(s1**2-s2**2))==0)
# the nine entries / 4 are E + i*D1 + j*D2 :
vals = sorted([sp.expand(v/4) for row in grid for v in row], key=str)
want = sorted([sp.expand(E+i*D1+j*D2) for i in (-1,0,1) for j in (-1,0,1)], key=str)
print('nine entries/4 == {E + i D1 + j D2}:', [sp.expand(x-y) for x,y in zip(vals,want)]==[0]*9 or sorted(map(str,vals))==sorted(map(str,want)))
# corners: E +- D1 = N(Z1), N(Z2); E +- D2 = N(Z3), N(Z4)   (Z1 = s1 sigma^2 + s2 conj(sigma)^2, ...)
sg2 = t1+I*t2; sg2b = t1-I*t2; ta2 = s1+I*s2; ta2b = s1-I*s2
Z1 = s1*sg2 + s2*sg2b; Z2 = s1*sg2 - s2*sg2b; Z3 = t1*ta2 + t2*ta2b; Z4 = t1*ta2 - t2*ta2b
def Nm(z): x,y = ri(z); return sp.expand(x*x+y*y)
print('N(Z1)=E+D1, N(Z2)=E-D1:', sp.expand(Nm(Z1)-E-D1)==0, sp.expand(Nm(Z2)-E+D1)==0)
print('N(Z3)=E+D2, N(Z4)=E-D2:', sp.expand(Nm(Z3)-E-D2)==0, sp.expand(Nm(Z4)-E+D2)==0)
# the edges: E +- D1 +- D2 = A2, A8, A4, A6 (unscaled)
print('edges:', sorted([sp.expand(E+e1*D1+e2*D2 - X) == 0 for e1 in (1,-1) for e2 in (1,-1) for X in (A2,A8,A4,A6)]).count(True))
# Robertson points: on E_{D1}: x = E + j*D2 (j=-1,0,1), x, x +- D1 squares;  on E_{D2}: x = E + i*D1.
# so Bak's E_D (P_i abscissae m+iS) is E_{D1} with S = D2, and E_S = E_{D2}. Square classes:
print('D1 = Im(tau^4) Re(sigma^4):', sp.expand(D1 - ri(tau**4)[1]*ri(sig**4)[0])==0)
print('D2 = Im(sigma^4) Re(tau^4):', sp.expand(D2 - ri(sig**4)[1]*ri(tau**4)[0])==0)
# units u, u' (z2 + i z8 = (1+i) u (tau sigma)^2, z4 + i z6 = (1+i) u' (tau conj sigma)^2): only eps = u^2, eps' = u'^2 matter
for u in (1, I, -1, -I):
    for up in (1, I, -1, -I):
        y2, y8 = ri((1+I)*u*G**2); y4, y6 = ri((1+I)*up*G2**2)
        B2, B8, B4, B6 = [sp.expand(v**2) for v in (y2, y8, y4, y6)]
        aa = sp.expand((B8-B2+B6-B4)/4); bb = sp.expand((B8-B2-B6+B4)/4)
        steps = {sp.expand(aa), sp.expand(bb)}
        ok = steps in ({D1, D2}, {-D1, -D2}, {D2, D1}, {D1, -D2}, {-D1, D2}) or {sp.expand(x**2) for x in steps} == {sp.expand(D1**2), sp.expand(D2**2)}
        assert ok, (u, up)
print('units: for all 16 (u, u\') the two steps are +-D1, +-D2 (in some order): True')
