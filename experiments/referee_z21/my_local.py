# Written by an AI model (z21), not read by a person.
# Independent exact local step for the five Gaussian / four rational class systems
# (GAUSS_DESCENT.md s1, LAST_PAIR.md s12/s14), by disc refinement with an exactness argument:
#   a disc is recorded only when every place has a class constant on it (R1/R3/R4/R5),
#   or (split p) exactly one component is undetermined: then its zero lies in the disc and the
#   component runs over a*p^k*Z_p, i.e. all four classes, while every other place is constant.
# Unit scaling over Z_p*/Z_p*^2 is applied to every recorded disc.
import sys, math
from itertools import product
from sympy import primerange, factorint

def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def gadd(a, b): return (a[0]+b[0], a[1]+b[1])
def gsc(c, a): return (c*a[0], c*a[1])
I = (0, 1); ONE = (1, 0); PI = (1, 1)

def is_gsq(z):
    x, y = z
    r2 = x*x+y*y
    r = math.isqrt(r2)
    if r*r != r2: return False
    if (r+x) % 2: return False
    a2, b2 = (r+x)//2, (r-x)//2
    return math.isqrt(a2)**2 == a2 and math.isqrt(b2)**2 == b2

def vp(n, p):
    if n == 0: return 10**9
    v = 0
    while n % p == 0: n //= p; v += 1
    return v

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p-1)//2, p) == 1 else -1

M = 40
def sqrtm1(p, M):
    # Hensel lift of a root of x^2+1 mod p^M
    for g in range(2, p):
        if pow(g, (p-1)//2, p) == p-1:
            x = pow(g, (p-1)//4, p); break
    pk = p
    for _ in range(M.bit_length()+2):
        pk2 = min(pk*pk, p**M)
        x = (x - (x*x+1)*pow(2*x, -1, pk2)) % pk2
        pk = pk2
    assert (x*x+1) % p**M == 0
    return x

# p = 2 unit classes mod squares, mod 8
UNITS8 = [(x, y) for x in range(8) for y in range(8) if (x+y) % 2 == 1]
SQ8 = sorted(set(((a*a-b*b) % 8, (2*a*b) % 8) for (a, b) in UNITS8))
def canon8(u):
    u = (u[0] % 8, u[1] % 8)
    return min(((u[0]*s[0]-u[1]*s[1]) % 8, (u[0]*s[1]+u[1]*s[0]) % 8) for s in SQ8)
def vpi(z):
    x, y = z
    if x == 0 and y == 0: return 10**9, None
    w = 0
    while (x - y) % 2 == 0:
        x, y = (x+y)//2, (y-x)//2
        w += 1
    return w, (x, y)

class Place:
    def __init__(self, p):
        self.p = p
        if p == 2: self.kind = '2'
        elif p % 4 == 3: self.kind = 'inert'
        else:
            self.kind = 'split'; self.pM = p**M; self.iota = sqrtm1(p, M)
    def comps(self, z):
        return [(z[0]+self.iota*z[1]) % self.pM, (z[0]-self.iota*z[1]) % self.pM]
    def label(self, z):
        p = self.p
        if self.kind == 'split':
            out = []
            for c in self.comps(z):
                assert c != 0
                v = vp(c, p)
                out.append((v % 2, legendre(c//p**v, p)))
            return tuple(out)
        if self.kind == 'inert':
            v = min(vp(z[0], p), vp(z[1], p))
            assert v < 10**9
            x, y = z[0]//p**v, z[1]//p**v
            return ((v % 2, legendre(x*x+y*y, p)),)
        w, u = vpi(z)
        assert u is not None
        return ((w % 2, canon8(u)),)
    def nplaces(self): return 2 if self.kind == 'split' else 1
    def const(self, V, D, k):
        """for each place: True if the class of V+D*p^k*x is constant in x in Z_p"""
        p = self.p
        if self.kind == 'split':
            res = []
            for c, a in zip(self.comps(V), self.comps(D)):
                va = vp(a, p); assert va < M - 5
                vc = vp(c, p) if c != 0 else 10**9
                res.append(vc < k + va)
            return res
        if self.kind == 'inert':
            vV = min(vp(V[0], p), vp(V[1], p)); vD = min(vp(D[0], p), vp(D[1], p))
            return [vV < k + vD]
        wV, _ = vpi(V); wD, _ = vpi(D)
        return [wV + 5 <= wD + 2*k]
    def all_labels_comp(self):
        return [(e, c) for e in (0, 1) for c in (1, -1)]
    def unit_reps(self):
        if self.p == 2: return [1, 3, 5, 7]
        g = next(g for g in range(2, self.p) if legendre(g, self.p) == -1)
        return [1, g]

def forms(m, n, system):
    a0 = ((0, n), (m, 0)); a8 = ((0, m), (n, 0)); g4 = ((1, 0), (0, 1))
    gL = ((m, n), (-n, -m)); gU = ((m, n), (n, m))
    if system == 'five': return [a0, a8, g4, gL, gU]
    pi = PI
    return [a0, a8, (gmul(pi, gL[0]), gmul(pi, gL[1])), (gmul(pi, gU[0]), gmul(pi, gU[1]))]

def ev(f, u, v): return gadd(gsc(u, f[0]), gsc(v, f[1]))

def allowed(m, n, system, p, maxdepth=60):
    P = Place(p); F = forms(m, n, system)
    W = set(); lams = P.unit_reps(); npl = P.nplaces()
    stack = [(0, t0, 1) for t0 in range(p)] + [(1, 0, 1)]
    ndisc = 0
    while stack:
        ch, t0, k = stack.pop(); ndisc += 1
        assert k <= maxdepth
        if ch == 0:
            V = [ev(f, t0, 1) for f in F]; D = [f[0] for f in F]
        else:
            V = [ev(f, 1, t0) for f in F]; D = [f[1] for f in F]
        cst = [P.const(Vj, Dj, k) for Vj, Dj in zip(V, D)]
        und = [(j, q) for j in range(len(F)) for q in range(npl) if not cst[j][q]]
        if len(und) == 0 or (len(und) == 1 and P.kind == 'split'):
            for lam in lams:
                labs = []
                for j, Vj in enumerate(V):
                    z = gsc(lam, Vj)
                    if P.kind == 'split':
                        out = []
                        for q, c in enumerate(P.comps(z)):
                            if cst[j][q]:
                                v = vp(c, p); out.append(((v % 2, legendre(c//p**v, p)),))
                            else:
                                out.append(tuple(P.all_labels_comp()))
                        labs.append(out)
                    else:
                        labs.append([(P.label(z)[0],)])
                # expand
                if P.kind == 'split':
                    per_form = []
                    for out in labs:
                        per_form.append([tuple(c) for c in product(*out)])
                    for combo in product(*per_form):
                        W.add(tuple(combo))
                else:
                    W.add(tuple((l[0][0],) for l in labs))
        else:
            for j in range(p):
                stack.append((ch, t0 + j*p**k, k+1))
    return W, ndisc

def Dsets(m, n, system):
    def sqf_divs(N):
        ps = sorted(factorint(N).keys())
        out = []
        for mask in range(1 << len(ps)):
            d = 1
            for i, q in enumerate(ps):
                if mask >> i & 1: d *= q
            out.append(d)
        return out
    S = m*m+n*n; mn = m*n; dd = m*m-n*n
    odd = lambda x: x >> vp(x, 2) if x else x
    if system == 'four':
        A = sqf_divs(2*mn); B = sqf_divs(2*dd)
        return [[(d, 0) for d in A], [(d, 0) for d in A], [(d, 0) for d in B], [(d, 0) for d in B]]
    units = [ONE, I]
    A = [gmul(u, (d, 0)) for u in units for d in sqf_divs(odd(mn))]
    b = (1 + vp(S, 2)) % 2
    D4 = [gmul(u, PI if b else ONE) for u in units]
    B = [gmul(gmul(u, PI), (d, 0)) for u in units for d in sqf_divs(odd(dd))]
    return [A, A, D4, B, B]

def degenerate(m, n, system):
    S = m*m+n*n
    r = math.isqrt(S)
    if r*r == S: pts = [(1, 1), (-1, 1)]
    else:
        r = math.isqrt(S//2); assert 2*r*r == S; pts = [(0, 1), (1, 0)]
    F = forms(m, n, system); Ds = Dsets(m, n, system)
    out = []
    for (u, v) in pts:
        tup = []
        for f, Dj in zip(F, Ds):
            val = ev(f, u, v)
            c = [d for d in Dj if is_gsq(gmul(val, d))]
            assert len(c) == 1, (val, c)
            tup.append(c[0])
        out.append(tuple(tup))
    return out

def descent(m, n, system, pmax=200, verbose=True):
    S = m*m+n*n
    bad = set(factorint(2*m*n*(m*m-n*n)*S).keys())
    primes = sorted(set(primerange(2, pmax+1)) | bad)
    Ds = Dsets(m, n, system)
    tuples = list(product(*Ds))
    start = len(tuples)
    changes = []; Wsizes = {}
    for p in primes:
        P = Place(p)
        W, nd = allowed(m, n, system, p)
        Wsizes[p] = len(W)
        labs = [{d: P.label(d) for d in Dj} for Dj in Ds]
        new = []
        for t in tuples:
            pat = tuple(labs[j][t[j]] for j in range(len(t)))
            if pat in W: new.append(t)
        if len(new) != len(tuples): changes.append((p, len(new)))
        tuples = new
    deg = degenerate(m, n, system)
    return start, changes, tuples, deg, Wsizes

def gstr(z):
    x, y = z
    if y == 0: return str(x)
    if x == 0: return ('' if y == 1 else '-' if y == -1 else str(y)) + 'i'
    return f"{x}{'+' if y > 0 else '-'}{'' if abs(y)==1 else abs(y)}i"

if __name__ == '__main__':
    system = sys.argv[1]
    ratios = [tuple(map(int, a.split(','))) for a in sys.argv[2:]]
    for (m, n) in ratios:
        start, changes, surv, deg, Ws = descent(m, n, system)
        cs = ' '.join(f"{p}:{c}" for p, c in changes)
        def fmt(t):
            return '(' + ', '.join(str(d[0]) if system == 'four' else gstr(d) for d in t) + ')'
        print(f"({m},{n}) {system}: start {start}; changes {cs}; survivors {sorted(fmt(t) for t in surv)}; "
              f"== degenerate: {sorted(surv) == sorted(deg)}")
        print("   |W_p|:", ' '.join(f"{p}:{w}" for p, w in sorted(Ws.items()) if p <= 29))
        sys.stdout.flush()
