# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# Curves under review, evaluated at integer (r, s): M4a^{+-ab}, M6^{+-2ab} (wildA closed forms) and the Q-forms
# (A0, +-B0) of M4c, M4e, M4b (rankstones r45_qforms). Integer arithmetic only.
import sympy as sp, pickle
r, s = sp.symbols('r s')
_m = pickle.load(open('../../../experiments/exceptional_locus/surface_w/parity/inputs/models46.pkl', 'rb'))
_q = pickle.load(open('../../../experiments/exceptional_locus/surface_w/parity/r45_qforms.pkl', 'rb'))
def _poly(e): return [(int(c), i, j) for (i, j), c in sp.Poly(sp.expand(e), r, s).terms()]
P = {k: (_poly(v[0]), _poly(v[1])) for k, v in list(_m.items()) + list(_q.items())}
for k, (pa, pb) in P.items():
    for c, i, j in pa + pb: assert c == int(c)
def ev(p, R, S): return sum(c * R**i * S**j for c, i, j in p)
def forms(R, S):
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S; N = R*R + S*S
    P8m = R**8 - 4*R**7*S + 4*R**6*S**2 + 28*R**5*S**3 + 6*R**4*S**4 - 28*R**3*S**5 + 4*R**2*S**6 + 4*R*S**7 + S**8
    P8p = R**8 + 4*R**7*S + 4*R**6*S**2 - 28*R**5*S**3 + 6*R**4*S**4 + 28*R**3*S**5 + 4*R**2*S**6 - 4*R*S**7 + S**8
    return dict(r=R, s=S, rms=R-S, rps=R+S, N=N, a=a, b=b, P8m=P8m, P8p=P8p)
def coeffs(R, S):
    """returns {(name, eps): [a1..a6]} for the ten Q-curves"""
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S; d = a*b; out = {}
    for k in ('M4a', 'M6'):
        A4, A6 = ev(P[k][0], R, S), ev(P[k][1], R, S)
        for e in (1, -1):
            dd = e*d*(2 if k == 'M6' else 1)
            out[(k, e)] = [0, 0, 0, A4*dd**2, A6*dd**3]
    for k in ('M4c', 'M4e', 'M4b'):
        A0, B0 = ev(P[k][0], R, S), ev(P[k][1], R, S)
        for e in (1, -1): out[(k, e)] = [0, 0, 0, A0, e*B0]
    return out
