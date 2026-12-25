# Written with Claude (an AI model). rev_wildC: reviewer's own exact checks (sympy) for wildC claims 1-3.
import sympy as sp, itertools, math
I = sp.I
r, s, p, q, t = sp.symbols('r s p q t', real=True)
def parts(z):
    z = sp.expand(z); return sp.re(z), sp.im(z)
def Zs(tau, sig):
    s1, s2 = parts(tau**2); t1, t2 = parts(sig**2)
    S, Sb, T, Tb = sp.expand(sig**2), sp.expand(sp.conjugate(sig)**2), sp.expand(tau**2), sp.expand(sp.conjugate(tau)**2)
    return [sp.expand(s1*S + s2*Sb), sp.expand(s1*S - s2*Sb), sp.expand(t1*T + t2*Tb), sp.expand(t1*T - t2*Tb)]
Nm = lambda z: sp.expand(z*sp.conjugate(z))
tau, sig = r + I*s, p + I*q
Z = Zs(tau, sig); Zw = Zs(sig, tau)
print("1. swap: Z1(s,t)=Z3(t,s):", sp.expand(Zw[0]-Z[2]) == 0, " Z2(s,t)=Z4(t,s):", sp.expand(Zw[1]-Z[3]) == 0,
      " Z3(s,t)=Z1(t,s):", sp.expand(Zw[2]-Z[0]) == 0, " Z4(s,t)=Z2(t,s):", sp.expand(Zw[3]-Z[1]) == 0)
# 2. corners of the magic square built from (tau, sigma, u, u') for all 16 unit pairs
NZ = [Nm(z) for z in Z]
units = [1, I, -1, -I]; ok = 0
for u, up in itertools.product(units, units):
    al = sp.expand((1+I)*u*(tau*sig)**2); be = sp.expand((1+I)*up*(tau*sp.conjugate(sig))**2)
    b_, h_ = parts(al); d_, f_ = parts(be)
    E = sp.expand((Nm(tau)*Nm(sig))**2)
    U = sp.expand((h_**2 - b_**2 + f_**2 - d_**2)/4); V = sp.expand((h_**2 - b_**2 - f_**2 + d_**2)/4)
    cells = [E+U, b_**2, E+V, d_**2, E, f_**2, E-V, h_**2, E-U]
    A,B,C,D,EE,F,G,H,II = cells; T3 = 3*E
    magic = all(sp.expand(x - T3) == 0 for x in [A+B+C, D+EE+F, G+H+II, A+D+G, B+EE+H, C+F+II, A+EE+II, C+EE+G])
    corners = [sp.expand(x) for x in (A, C, G, II)]
    match = sorted([min(j for j in range(4) if sp.expand(c - NZ[j]) == 0) if any(sp.expand(c-NZ[j]) == 0 for j in range(4)) else -1 for c in corners])
    ok += magic and match == [0, 1, 2, 3]
    if not (magic and match == [0,1,2,3]): print("   unit pair", u, up, "magic", magic, "corner match", match)
print("2. 16 unit pairs: magic and corners = {N(Z1..Z4)} as polynomials:", ok, "/ 16")
# 3. degenerate points
for nm, sg in [("sigma=1", 1), ("sigma=i", I), ("sigma=1+i", 1+I), ("sigma=1-i", 1-I)]:
    Zd = [sp.factor(sp.expand(z.subs({p: sp.re(sg), q: sp.im(sg)}))) for z in Z]
    print("3.", nm, "Z1Z2 =", sp.factor(sp.expand(Zd[0]*Zd[1])), "; Z3Z4 =", sp.factor(sp.expand(Zd[2]*Zd[3])))
s1, s2 = parts(tau**2); ab = sp.expand((s1+s2)*(s1-s2))
print("   ab = s1^2 - s2^2:", sp.expand(ab - (s1**2 - s2**2)) == 0)
# 4. normalising symmetries: Z1Z2, Z3Z4 change by a constant times (conj or not) -> same class in Q*/+-Q*^2
def cls_change(new, old):
    for cand, lab in [(old, ""), (sp.expand(sp.conjugate(old)), "conj ")]:
        rat = sp.simplify(new / cand)
        if rat.free_symbols == set(): return lab + str(rat)
    return "NOT CONSTANT"
P12, P34 = sp.expand(Z[0]*Z[1]), sp.expand(Z[2]*Z[3])
for nm, (tt, ss) in {"sigma->i sigma": (tau, I*sig), "sigma->conj sigma": (tau, sp.conjugate(sig)),
                     "sigma->(1+i)sigma": (tau, (1+I)*sig), "tau->i tau": (I*tau, sig),
                     "tau->conj tau": (sp.conjugate(tau), sig), "tau->(1+i)tau": ((1+I)*tau, sig),
                     "sigma->i conj sigma": (tau, I*sp.conjugate(sig))}.items():
    Zn = Zs(sp.expand(tt), sp.expand(ss))
    print("4.", nm, ": Z1Z2 ->", cls_change(sp.expand(Zn[0]*Zn[1]), P12), "* ; Z3Z4 ->", cls_change(sp.expand(Zn[2]*Zn[3]), P34), "*",
          "; corner norms permuted:", sorted([sp.srepr(sp.expand(Nm(z))) for z in Zn]) == sorted([sp.srepr(x) for x in NZ]))
# 5. rev010_B mapping: ratio (m, n) = (s2, s1), (u, v) = (t1 + t2, t1 - t2)
t1, t2 = parts(sig**2); m_, n_ = s2, s1; u_, v_ = t1 + t2, t1 - t2
g0 = m_*v_ + I*n_*u_; g8 = n_*v_ - I*m_*u_
gL = (m_+n_)*(u_-v_) + I*(m_-n_)*(u_+v_); gU = (m_-n_)*(u_-v_) + I*(m_+n_)*(u_+v_)
g4 = (1+I)*(m_ + I*n_)*(u_ + I*v_); Z5 = t1 + I*t2
chk = [sp.expand(g0 - I*sp.conjugate(Z[2])), sp.expand(g8 - sp.conjugate(Z[3])), sp.expand(gL + 2*I*Z[1]),
       sp.expand(gU - 2*I*Z[0]), sp.expand(g4 + 2*sp.conjugate(sp.expand(tau**2))*sp.conjugate(Z5))]
print("5. gamma0 = i conj Z3, gamma8 = conj Z4, gammaL = -2i Z2, gammaU = 2i Z1, gamma4 = -2 conj(tau^2) conj(Z5):", [c == 0 for c in chk])
print("   2i = (1+i)^2:", sp.expand((1+I)**2 - 2*I) == 0, "; -2i = (1-i)^2:", sp.expand((1-I)**2 + 2*I) == 0, "; 2 = -i(1+i)^2:", sp.expand(-I*(1+I)**2 - 2) == 0)
print("   M4 family m + i n = i((s+1) - i s)^2 with m = s2, n = s1 means conj(tau^2) = ((s+1)-is)^2, tau = (s+1)+is:",
      sp.expand((s2 + I*s1).subs({r: s+1}) - I*((s+1) - I*s)**2) == 0)
# M4-H witnesses and degenerate tuples
for w in [(2,1,1,7,2), (2,1,14,2,1)]:
    d0, d8, dL, dU, d4 = w; d = (dU, dL, d0//2 if d0 % 2 == 0 else 2*d0, d8, (d4//2 if d4 % 2 == 0 else 2*d4))
    e = sp.factorint(d[0]*d[1]); e = math.prod(pp for pp, k in e.items() if k % 2); f = sp.factorint(d[2]*d[3]); f = math.prod(pp for pp, k in f.items() if k % 2)
    print("   M4 tuple", w, "-> (d1..d5) =", d, "-> (e, f) =", (e, f))
# 6. W = Q1 Q2
N2 = sp.expand(s1**2 + s2**2); J1 = s1**2 - 2*s1*s2 - s2**2; J2 = s1**2 + 2*s1*s2 - s2**2
Wo = sp.expand(s1**8 + 14*s1**4*s2**4 + s2**8)
print("6. 4W = (N^4 + J1^2)(N^4 + J2^2):", sp.expand(4*Wo - (N2**2 + J1**2)*(N2**2 + J2**2)) == 0)
X, Y = sp.symbols('X Y')
print("   factor of X^8 + 14 X^4 Y^4 + Y^8 over Q:", sp.factor(X**8 + 14*X**4*Y**4 + Y**8))
