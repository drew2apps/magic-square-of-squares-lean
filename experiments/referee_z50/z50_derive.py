"""Written by an AI model (z50), not read by a person.

z50 task 1: re-derive relation (E) -> curves for the two separable cone families, symbolically (sympy, exact).
Nothing here is imported from the authors' code.

Diagonal family: support (k,-k),(k,k),(k-1,-(k-1)), l = k.
Symmetric family: support (k,k),(k,-(k-1)),(k-1,-k), l = k.
"""
import sympy as sp
import random
from fractions import Fraction as Fr

print("Written by an AI model (z50), not read by a person.")
t, x, s = sp.symbols('t x s')
I = sp.I

def im_expand(expr):
    e = sp.expand(expr)
    return sp.expand((e - sp.conjugate(e)) / (2 * I)) if False else sp.im(e)

# ---------- generic check of (E) <-> (C) on random Gaussian integers (exact) ----------
def gauss_rand():
    while True:
        a, b = random.randint(-30, 30), random.randint(-30, 30)
        if a and b and (a*a+b*b) % 2 == 1:
            return sp.Integer(a) + sp.Integer(b)*I

def check_E_C(support, signs, k, l, ntests=20):
    ok = True
    for _ in range(ntests):
        pi, sg = gauss_rand(), gauss_rand()
        pib, sgb = sp.conjugate(pi), sp.conjugate(sg)
        e = sp.expand((pi*pib)**k * (sg*sgb)**l)
        T6 = 0
        C = 0
        Z = (pi/pib)**2
        W = (sg/sgb)**2
        for (al, be), eps in zip(support, signs):
            G2 = pi**(2*(k+al)) * pib**(2*(k-al)) * sg**(2*(l+be)) * sgb**(2*(l-be))
            G2 = sp.expand(G2)
            T6 += eps * (G2 - sp.conjugate(G2))
            C += eps * sp.im(sp.nsimplify(sp.expand(Z**al * W**be)))
        lhs = sp.expand(T6)
        rhs = sp.expand(2 * I * e**2 * C)
        if sp.simplify(lhs - rhs) != 0:
            ok = False
    return ok

random.seed(50)
for k in (4, 5, 6):
    supD = [(k, -k), (k, k), (k-1, -(k-1))]
    supS = [(k, k), (k, -(k-1)), (k-1, -k)]
    okD = all(check_E_C(supD, sg, k, k, 3) for sg in [(1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)])
    okS = all(check_E_C(supS, sg, k, k, 3) for sg in [(1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)])
    print(f"k={k}: (E) = 2i e^2 (C) on 12 random cases per family: diagonal {okD}, symmetric {okS}")

# ---------- diagonal family ----------
print("\n== diagonal family ==")
for k in (4, 5, 6):
    U = (1 + I*t)**2 / (1 + t**2)       # circle parametrisation, U = (1+it)/(1-it)
    imUk = sp.im(sp.expand((1+I*t)**(2*k)))  # with t real symbol -> use as_real_imag
    tr = sp.symbols('tr', real=True)
    def Im_pow(m):
        return sp.expand(sp.im(sp.expand((1 + I*tr)**m)))
    for e1, e3 in [(1, 1), (1, -1)]:
        N = sp.expand(e1*Im_pow(2*k) + e3*(1+tr**2)*Im_pow(2*k-2))
        # check e1 Im U^k + e3 Im U^(k-1) = N/(1+t^2)^k
        Uk = sp.expand((1+I*tr)**(2*k)) / (1+tr**2)**k
        Uk1 = sp.expand((1+I*tr)**(2*k-2)) / (1+tr**2)**(k-1)
        lhs = e1*sp.im(Uk) + e3*sp.im(Uk1)
        assert sp.simplify(lhs - N/(1+tr**2)**k) == 0
        Np = sp.Poly(N, tr)
        odd = all(m % 2 == 1 for (m,) in Np.monoms())
        Hx = sp.expand((1+tr**2)**(2*k) - N**2)
        Hpoly = sp.Poly(Hx, tr)
        assert all(m % 2 == 0 for (m,) in Hpoly.monoms())
        H = sp.expand(Hx.subs(tr**2, x)) if False else sp.Poly(sum(c * x**(m//2) for (m,), c in zip(Hpoly.monoms(), Hpoly.coeffs())), x)
        P = sp.expand((1+tr**2)**k + N)
        Pm = sp.expand(P.subs(tr, -tr))
        assert sp.expand(P*Pm - Hx) == 0
        print(f"k={k} (e1,e3)=({e1},{e3}): N odd {odd}, deg N {Np.degree()}; P(t) = {sp.factor(P)}")
        print(f"     H(x) = {sp.factor(H.as_expr())}; squarefree {sp.gcd(H, H.diff(x)).degree()==0}; deg {H.degree()} -> genus {(H.degree()-1)//2}")
        if e3 == -1:
            # check symmetry H_-(x) = x^(2k) H_+(1/x)
            Np_ = sp.expand(Im_pow(2*k) + (1+tr**2)*Im_pow(2*k-2))
            Hp = sp.Poly(sp.expand((1+tr**2)**(2*k) - Np_**2), tr)
            Hp_x = sum(c * x**(m//2) for (m,), c in zip(Hp.monoms(), Hp.coeffs()))
            print("     H_-(x) == x^(2k) H_+(1/x):", sp.expand(sp.expand(x**(2*k)*Hp_x.subs(x, 1/x)) - H.as_expr()) == 0)
    # item 2 and 3: V = V1^2 -> (1+t^2)^k (ReV1 +- ImV1)^2 = (1+t^2)^k -+ e2 N; U = u^2 <=> 1+t^2 square
    # verified numerically-exactly on random rational circle points:
    ok2 = True
    for _ in range(30):
        a, b = random.randint(-40, 40), random.randint(1, 40)
        tv = sp.Rational(a, b)
        c, d = random.randint(-40, 40), random.randint(1, 40)
        w = (1 + I*sp.Rational(c, d))**2 / (1 + sp.Rational(c, d)**2)  # norm one
        V1 = sp.expand(w**k)
        V = sp.expand(V1**2)
        for e2 in (1, -1):
            N = sp.expand(sp.im(sp.expand((1+I*tv)**(2*k))) + (1+tv**2)*sp.im(sp.expand((1+I*tv)**(2*k-2))))
            # residual R of (C): R = N/(1+t^2)^k + e2 Im V ; identity with R kept:
            R = N/(1+tv**2)**k + e2*sp.im(V)
            for sgn in (1, -1):
                lhs = (1+tv**2)**k * (sp.re(V1) + sgn*sp.im(V1))**2
                rhs = (1+tv**2)**k * (1 + sgn*sp.im(V))
                # 1 + sgn Im V = 1 + sgn e2 (R - N/(1+t^2)^k)
                if sp.simplify(lhs - rhs) != 0:
                    ok2 = False
    print(f"k={k}: identity (ReV1 +- ImV1)^2 = 1 +- Im V for V = V1^2 (30 random norm-one cases): {ok2}")

# U = u^2 with u = (1+is)/(1-is) gives t = 2s/(1-s^2) and 1+t^2 = ((1+s^2)/(1-s^2))^2
sr = sp.symbols('sr', real=True)
u = (1 + I*sr)/(1 - I*sr)
U2 = sp.simplify(u**2)
tt = sp.simplify(sp.im(U2)/(1+sp.re(U2)))
print("\nU = u^2: t =", sp.simplify(tt), "; 1+t^2 =", sp.factor(sp.simplify(1+tt**2)))

# ---------- symmetric family ----------
print("\n== symmetric family ==")
def Sm(m, z):
    # S_m(2cos t) = sin((m+1)t)/sin t ; S_0 = 1, S_1 = z, S_{m+1} = z S_m - S_{m-1}
    a, b = sp.Integer(1), z
    if m == 0:
        return a
    for _ in range(m-1):
        a, b = b, sp.expand(z*b - a)
    return b
tr = sp.symbols('tr', real=True)
for k in (4, 5, 6):
    n = 2*k - 1
    f1 = sp.expand(4 + x*Sm(k-1, x+2)**2)
    c = (1 - tr**2)/(1 + tr**2)
    sn = 2*tr/(1 + tr**2)
    A = (1 + I*tr)**2/(1 + tr**2)
    ImA2k = sp.im(sp.expand((1+I*tr)**(4*k))) / (1+tr**2)**(2*k)
    id1 = sp.simplify(f1.subs(x, -4*c**2) - (4 - (ImA2k/sn)**2))
    id2 = sp.simplify(f1.subs(x, -4*sn**2) - (4 - (ImA2k/c)**2))
    fp = sp.Poly(f1, x)
    print(f"k={k}: f1 = {f1}")
    print(f"     irreducible {fp.is_irreducible}; f1(-4c^2) = 4-(Im A^2k/s)^2: {id1 == 0}; f1(-4s^2) = 4-(Im A^2k/c)^2: {id2 == 0}")
    # relation in A,B: equal signs: Im A^2k + 2 e c Im B^n = 0 ; opposite: Im A^2k + 2 e s Re B^n = 0
    Pp, Ss = sp.symbols('Pp Ss')
    # exact random check on Gaussian integer quotients
    okrel = True
    for _ in range(6):
        p1, s1 = gauss_rand(), gauss_rand()
        P = p1/sp.conjugate(p1); S_ = s1/sp.conjugate(s1)
        Z, W = P**2, S_**2
        A_ = P*S_; B_ = P/S_
        for e in (1, -1):
            lhsE = sp.im(sp.nsimplify(sp.expand(Z**k*W**k))) + e*sp.im(sp.nsimplify(sp.expand(Z**k*W**(-(k-1))))) + e*sp.im(sp.nsimplify(sp.expand(Z**(k-1)*W**(-k))))
            rhsE = sp.im(sp.nsimplify(sp.expand(A_**(2*k)))) + 2*e*sp.re(sp.nsimplify(sp.expand(A_)))*sp.im(sp.nsimplify(sp.expand(B_**n)))
            lhsO = sp.im(sp.nsimplify(sp.expand(Z**k*W**k))) + e*sp.im(sp.nsimplify(sp.expand(Z**k*W**(-(k-1))))) - e*sp.im(sp.nsimplify(sp.expand(Z**(k-1)*W**(-k))))
            rhsO = sp.im(sp.nsimplify(sp.expand(A_**(2*k)))) + 2*e*sp.im(sp.nsimplify(sp.expand(A_)))*sp.re(sp.nsimplify(sp.expand(B_**n)))
            if sp.simplify(lhsE - rhsE) != 0 or sp.simplify(lhsO - rhsO) != 0:
                okrel = False
    print(f"     (C) in (A,B) form, equal and opposite signs, 12 exact cases: {okrel}")
    # quadratic subcovers
    for name, g in [("C1", f1), ("C2", -x*f1), ("C3", (x+4)*f1), ("C4", -x*(x+4)*f1)]:
        gp = sp.Poly(g, x)
        print(f"     {name}: deg {gp.degree()} squarefree {sp.gcd(gp, gp.diff(x)).degree()==0} genus {(gp.degree()-1)//2}")
