# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# REV-B: exact check of the tangent lemma (which cone tangent goes with which T_j).
# Own script (not from untrusted/). Generic 2-covering of E: Y^2 = (X-th1)(X-th2)(X-th3),
#   D_c:  X - th_j = c_j y_j^2  (affine z = 1),  c_j = k_j^2 geometrically, rho_j = k_j y_j.
# Generic point: free symbols th1, k1,k2,k3, y1,y2,y3; then X = k1^2 y1^2 + th1,
#   th2 = X - k2^2 y2^2, th3 = X - k3^2 y3^2.  This parametrises the total space of the family
#   dominantly, so rational-function identities proved here hold on every member.
import sympy as sp

th1, k1, k2, k3, y1, y2, y3 = sp.symbols('th1 k1 k2 k3 y1 y2 y3')
X = k1**2*y1**2 + th1
th2 = X - k2**2*y2**2
th3 = X - k3**2*y3**2
th = [th1, th2, th3]
# E: y^2 = x^3 + a2 x^2 + a4 x + a6
a2 = -(th1 + th2 + th3)
a4 = th1*th2 + th1*th3 + th2*th3
a6 = -th1*th2*th3

def on_curve(P):
    x, y = P
    return sp.cancel(y**2 - (x - th1)*(x - th2)*(x - th3)) == 0

def add(P, Q):
    x1, y1_, x2, y2_ = P[0], P[1], Q[0], Q[1]
    lam = sp.cancel((y2_ - y1_)/(x2 - x1))
    x3 = sp.cancel(lam**2 - a2 - x1 - x2)
    y3_ = sp.cancel(-(lam*(x3 - x1) + y1_))
    return (x3, y3_)

def dbl(P):
    x, y = P
    lam = sp.cancel((3*x**2 + 2*a2*x + a4)/(2*y))
    x3 = sp.cancel(lam**2 - a2 - 2*x)
    y3_ = sp.cancel(-(lam*(x3 - x) + y))
    return (x3, y3_)

def neg(P):
    return (P[0], -P[1])

def eq(P, Q):
    return sp.cancel(P[0] - Q[0]) == 0 and sp.cancel(P[1] - Q[1]) == 0

def psi(r1, r2, r3):
    # halving map: x = X + r1 r2 + r1 r3 + r2 r3, y = (r1+r2)(r1+r3)(r2+r3)
    return (sp.expand(X + r1*r2 + r1*r3 + r2*r3), sp.expand((r1 + r2)*(r1 + r3)*(r2 + r3)))

r = [k1*y1, k2*y2, k3*y3]
P = psi(*r)
print("psi(P) on E:", on_curve(P))
# pi(P) = (X, Y) with Y = r1 r2 r3
piP = (X, r[0]*r[1]*r[2])
print("pi(P) on E:", on_curve(piP))
D2 = dbl(P)
print("2*psi(P) == pi(P):", eq(D2, piP), " 2*psi(P) == -pi(P):", eq(D2, neg(piP)))

T = [(th[j], sp.Integer(0)) for j in range(3)]

# deck transformations tau_k: negate rho_j for j != k (fix rho_k). Expect psi(tau_k P) = psi(P) + T_k.
for k in range(3):
    rr = [r[j] if j == k else -r[j] for j in range(3)]
    Pk = psi(*rr)
    S = add(P, T[k])
    print(f"tau_{k+1} (fixes y_{k+1}, negates others): psi(tau P) == psi(P)+T_{k+1}:", eq(Pk, S))

# involutions sigma_a: negate rho_a only (fibres of the cone forgetting y_a). Expect psi(sigma_a P) + psi(P) = T_a.
for a in range(3):
    rr = [-r[j] if j == a else r[j] for j in range(3)]
    Pa = psi(*rr)
    S = add(P, Pa)
    print(f"sigma_{a+1} (cone forgetting y_{a+1}): psi(sigma P)+psi(P) == T_{a+1}:", eq(S, T[a]),
          "; == other T:", [eq(S, T[b]) for b in range(3) if b != a])
# sigma_z: z -> -z, i.e. all rho negated (projectively).  Expect psi(sigma_z P) = -psi(P).
Pz = psi(*[-x for x in r])
print("sigma_z (cone forgetting z): psi(sigma_z P) == -psi(P):", eq(Pz, neg(P)))

# Tangent of a conic: for the cone forgetting y3 (c1 y1^2 - c2 y2^2 = (th2-th1) z^2), parametrise its points
# through a generic point p0 and check that the tangent form vanishes only at p0, doubly.
# Work with a general ternary diagonal form A U^2 + B V^2 + C W^2 = 0 with point (U0,V0,W0).
A, B, U0, V0, W0, t = sp.symbols('A B U0 V0 W0 t')
C = sp.cancel(-(A*U0**2 + B*V0**2)/W0**2)  # forces (U0,V0,W0) on the conic
q = lambda U, V, W: A*U**2 + B*V**2 + C*W**2
l = lambda U, V, W: A*U0*U + B*V0*V + C*W0*W  # (1/2) grad at p0
# line through p0 with direction (1, t, 0): second intersection
U, V, W = U0 + sp.Symbol('s'), V0 + sp.Symbol('s')*t, W0
s = sp.Symbol('s')
eqn = sp.expand(q(U, V, W))  # = s*(2 l(1,t,0)) + s^2 q(1,t,0)
sol = sp.solve(sp.cancel(eqn/s), s)
assert len(sol) == 1
Ut, Vt, Wt = [sp.cancel(e.subs(s, sol[0])) for e in (U, V, W)]
print("parametrised point on conic:", sp.cancel(q(Ut, Vt, Wt)) == 0)
lt = sp.factor(sp.cancel(l(Ut, Vt, Wt)))
print("tangent form along the parametrisation (homogeneous, deg-2 in t after clearing):", lt)
EOF = None
