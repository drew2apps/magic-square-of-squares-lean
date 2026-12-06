"""Written by an AI model, not read by a person.

Library for PAIRING_CONJECTURE.md, part C: the candidate classes delta of Theorem E, the criteria E (elementary) and
G (radical of Theta on S', formula (3) of the pairing notes), the explicit corollaries E1, E2, G1, the tier-A tests.
Uses note2/isogeny_part.py (Sprime, Theta) and note2/closed_formula.py (triple) of the repository unchanged.
Not a script; imported by laws_check.py, family_counts.py, family_verify.py."""
import sys, math, itertools, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
RP = HERE.parent; REPO = RP.parent.parent
sys.path.insert(0, str(RP / 'note2'))
import cypari2
P = cypari2.Pari(); P.allocatemem(10**9, silent=True)
from isogeny_part import Sprime, Theta
from closed_formula import triple

_F = {}
def fact(x):
    x = abs(int(x))
    if x <= 1: return {}
    if x not in _F:
        f = P.factor(x); _F[x] = {int(q): int(e) for q, e in zip(f[0], f[1])}
    return _F[x]
def sqf(x): return math.prod(q for q, e in fact(x).items() if e % 2)
def leg(a, q): return 1 if pow(a % q, (q - 1)//2, q) == 1 else -1
def H2(m, n): return (m*n) % 4 == 0 or ((m*n) % 2 == 1 and ((m - n) % 8 == 0 or (m + n) % 8 == 0))
def degenerate(m, n):
    C = m*m + n*n
    return math.isqrt(C)**2 == C or math.isqrt(2*C)**2 == 2*C
def partner(m, n):
    M, N = m + n, m - n
    if M % 2 == 0: M //= 2; N //= 2
    return M, N

def candidates(m, n):
    """Theorem E for E_08 at the ratio (m, n) (coprime, H2): the squarefree delta > 0 allowed for delta08 = sqf(mn d0 d8):
    (1) delta = sqf(2mn) w (opposite parity) or sqf(mn) w with delta = +-1 mod 8 (both odd), w a product of distinct odd
        primes = +-1 mod 8 dividing mn;
    (2) delta is +- a square modulo every odd prime q of (m^2-n^2)(m^2+n^2)."""
    assert math.gcd(m, n) == 1 and H2(m, n)
    odd = (m*n) % 2 == 1
    fm = fact(m*n)
    base = (1 if odd else (2 if fm[2] % 2 == 0 else 1)) * math.prod(p for p, e in fm.items() if p > 2 and p % 8 in (3, 5) and e % 2)
    w1 = [p for p in fm if p > 2 and p % 8 in (1, 7)]
    qs = [q for q in set(fact(m - n)) | set(fact(m + n)) | set(fact(m*m + n*n)) if q % 4 == 1]
    out = []
    for mask in itertools.product((0, 1), repeat=len(w1)):
        d = base * math.prod(p for p, e in zip(w1, mask) if e)
        if odd and d % 8 not in (1, 7): continue
        if all(leg(d, q) == 1 for q in qs): out.append(d)
    return out

_R = {}
def sprime_basis(m, n):
    """S' of E_08 at (m, n) (note2's Sprime) and a basis of it; the triple (A, C) is halved when m, n are odd."""
    if (m, n) not in _R:
        A, C = triple(m, n, '08'); SP = Sprime(A, C); B = []; span = {1}
        for b in sorted(SP, key=lambda x: (abs(x), x)):
            if b in span: continue
            B.append(b); span |= {sqf(b*s) * (1 if b*s > 0 else -1) for s in span}
        assert span == SP
        _R[(m, n)] = (A, C, SP, B)
    return _R[(m, n)]
def in_radical(m, n, d):
    A, C, SP, B = sprime_basis(m, n)
    assert d in SP, ('candidate outside S\'', m, n, d)
    return all(Theta(A, C, d, b) == 1 for b in B)

def crit_side(m, n):
    """('E' | 'G' | None, candidates, candidates in the radical) for E_08 at (m, n)."""
    c = candidates(m, n)
    if not c: return 'E', c, []
    r = [d for d in c if in_radical(m, n, d)]
    return ('G' if not r else None), c, r
def crit(m, n):
    """Theorem E / G on the ratio: its own E_08 ('08') and the E_08 of the partner ('LU', which is E_LU of the ratio)."""
    a = crit_side(m, n)[0]; b = crit_side(*partner(m, n))[0]
    return a, b

def all35(x): return all(p == 2 or p % 8 in (3, 5) for p in fact(x))
def has5(x): return any(p % 8 == 5 for p in fact(x))
def explicit(m, n):
    """The explicit corollaries for a ratio of opposite parity with 4 | mn (for odd m, n: apply to the partner).
    E1: every odd prime of mn is +-3 (8) and a prime = 5 (8) divides m^2-n^2.
    E2: every prime of m^2-n^2 is +-3 (8) and a prime = 5 (8) divides m^2+n^2.
    G1: mn = 4 (mod 8), every odd prime of mn is +-3 (8), every prime of m^2+n^2 is 1 (8)."""
    if (m*n) % 2: m, n = partner(m, n)
    if (m*n) % 4: return set()
    out = set()
    a35 = all35(m) and all35(n)
    if a35 and (has5(m - n) or has5(m + n)): out.add('E1')
    if all35(m - n) and all35(m + n) and has5(m*m + n*n): out.add('E2')
    if a35 and (m*n) % 8 == 4 and all(p % 8 == 1 for p in fact(m*m + n*n)): out.add('G1')
    return out

CL = collections.defaultdict(set)
for l in open(REPO / 'scripts' / 'census' / 'g1_full' / 'modp_classes.txt'):
    p, r = map(int, l.split()); CL[p].add(r)
def in484(m, n): return any(n % p and (m * pow(n, -1, p)) % p in CL[p] for p in CL)
def bad5(m, n): return any(q % 8 == 5 and e % 2 for q, e in fact(m*m + n*n).items())
def tierA(m, n): return in484(m, n) or bad5(m, n)
