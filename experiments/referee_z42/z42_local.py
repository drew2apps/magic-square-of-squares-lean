"""z42: an independent implementation of the exact local test of the repository (tuple_descent.Local docstring,
LOCAL_LAW.md section 1).  Written by an AI model (z42), not read by a person.  Experiment; nothing here changes
the census.  Uses no repository code and no ll_lib code.

Definition used.  Forms over Z[i] (tuple_descent.magic):
  g0 = m v + i n u,  g8 = n v - i m u,  gL = (m+n)(u-v) + i(m-n)(u+v),  gU = (m-n)(u-v) + i(m+n)(u+v).
A tuple (d0, d8, dL, dU) of nonzero rationals passes at p for the ratio (m : n) iff some primitive (u, v) in Z_p^2
makes every d_j g_j(u, v) a nonzero square of Q_p (x) Q(i).

Decision from residues.  If (m, n) and (u, v) are known modulo p^N, each g_j is known modulo p^N (bilinear, Z[i]
coefficients).  An "observation" of a form is None (undecided) or a label; the tuple's label must equal every
decided observation.
  p = 2:  Q_2(i), pi = 1 + i, p^N = pi^(2N) up to a unit.  z = pi^w e (e a unit) is decided when w + 5 <= 2N: the
          class of e modulo squares is fixed by e mod pi^5, because 1 + pi^5 Z_2[i] consists of squares (Hensel on
          X^2 + X - pi*beta; checked by brute force on Z[i]/pi^k, k <= 12, in z42_enum.py).  One observation.
  p = 1 mod 4:  Q_p x Q_p via i -> (iota, -iota); two observations (the components a +- iota b), each decided when
          its valuation is < N; label (v mod 2, Legendre symbol of the unit part).  A rational d has the same label
          in both components.
  p = 3 mod 4:  Q_p(i) unramified; z = p^v e decided when v < N; z is a rational times a square iff e mod p is a
          square in F_{p^2} (the squares of F_{p^2} are listed); its label is then p^(v mod 2), else 'X'.
A disc (a residue class of (u, v) mod p^N) is dead for a tuple if some decided observation differs from the tuple's
label; a witness if every observation is decided and equal.  Over all primitive (u, v) mod p^N: pass if a witness
exists; fail if every disc is dead; otherwise '?' (no claim)."""
from math import gcd

def forms(m, n, u, v):
    """The four Gaussian values (re, im)."""
    return ((m * v, n * u), (n * v, -m * u), ((m + n) * (u - v), (m - n) * (u + v)), ((m - n) * (u - v), (m + n) * (u + v)))

# ---------------------------------------------------------------- p = 2 -----------------------------------------
def _canon5(x, y):
    """Canonical representative of x + iy modulo pi^5 = 4 + 4i (the lattice spanned by (4,4) and (-4,4))."""
    k = y // 4
    return ((x - 4 * k) % 8, y - 4 * k)

def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

SQ5 = sorted({_canon5(*gmul((x, y), (x, y))) for x in range(8) for y in range(8) if (x + y) % 2})   # unit squares mod pi^5

def _coset5(e): return min(_canon5(*gmul(e, s)) for s in SQ5)

def cls2(z, prec):
    """Label of z in Q_2(i)*/squares if z is known modulo pi^prec and the label is decided, else None."""
    x, y = z; w = 0
    while w + 5 <= prec and (x + y) % 2 == 0:
        x, y = (x + y) // 2, (y - x) // 2; w += 1           # divide by pi = 1 + i
    if w + 5 > prec: return None
    return (w % 2, _coset5((x, y)))

RAT2 = {d: cls2((d, 0), 10**6) for d in (1, 2, 3, 6)}

class Two:
    p = 2
    def __init__(self, N): self.N = N; self.M = 2**N
    def obs(self, z): return (cls2(z, 2 * self.N),)
    def rat(self, d): return (cls2((d, 0), 10**6),)

# ---------------------------------------------------------------- odd p -----------------------------------------
def vp(a, p):
    if a == 0: return None
    v = 0
    while a % p == 0: a //= p; v += 1
    return v

def chi(a, p): return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1

def sqrt_m1(p, N):
    r = next(x for x in range(2, p) if (x * x + 1) % p == 0); M = p**N
    for _ in range(2 * N + 4): r = (r - (r * r + 1) * pow(2 * r, -1, M)) % M
    assert (r * r + 1) % M == 0
    return r

class Odd:
    def __init__(self, p, N):
        self.p, self.N, self.M = p, N, p**N
        if p % 4 == 1: self.iota = sqrt_m1(p, N)
        else: self.sq = {((x * x - y * y) % p, (2 * x * y) % p) for x in range(p) for y in range(p) if (x, y) != (0, 0)}
    def obs(self, z):
        p, N, M = self.p, self.N, self.M
        if p % 4 == 1:
            out = []
            for s in (1, -1):
                c = (z[0] + s * self.iota * z[1]) % M
                v = vp(c, p)
                out.append(None if (v is None or v >= N) else (v % 2, chi(c // p**v, p)))
            return tuple(out)
        a, b = z[0] % M, z[1] % M
        v = min(x for x in (vp(a, p), vp(b, p), N) if x is not None)
        if v >= N: return (None,)
        e = ((a // p**v) % p, (b // p**v) % p)
        return ((v % 2,) if e in self.sq else 'X',)
    def rat(self, d):
        p = self.p; v = vp(d, p); u = d // p**v
        if p % 4 == 1: return ((v % 2, chi(u, p)),) * 2
        assert (u % p, 0) in self.sq            # a unit of Z_p is a square in F_{p^2}
        return ((v % 2,),)

# ---------------------------------------------------------------- the test --------------------------------------
def disc_obs(L, m0, n0, u, v):
    return tuple(L.obs(z) for z in forms(m0, n0, u, v))

def status(obs_list, target):
    """obs_list: the observations of the four forms at every disc; target: the four rational labels (as returned by
    L.rat).  'pass', 'fail' or '?'."""
    unknown = False
    for ob in obs_list:
        dead = any(o is not None and o != t[k] for f, t in zip(ob, target) for k, o in enumerate(f))
        if dead: continue
        if all(o is not None for f in ob for o in f): return 'pass'
        unknown = True
    return '?' if unknown else 'fail'

def primitive_pairs(p, N):
    M = p**N
    return [(u, v) for u in range(M) for v in range(M) if u % p or v % p]

def proj_reps(p, N):
    """Representatives of P^1(Z/p^N): (r, 1), r mod p^N, and (1, p s), s mod p^(N-1)."""
    M = p**N
    return [(r, 1) for r in range(M)] + [(1, p * s) for s in range(M // p)]
