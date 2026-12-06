# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person.
T2 of THEOREM_E_LEAN_READY.md s5 with MY Cand (my_cand.cand_prose) and my own sqf/partner; the residual tuples from
the repository's oracle referee_z16/z16_five.residual (four forms, every bad prime). Population a: every coprime
ratio m <= 150; b: theorem_e.py's tier-A filter (population definition reused, not under review)."""
import sys, math, collections, importlib.util
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from my_cand import cand_prose, H2, partner
from sympy import factorint
REPO = __import__('os').path.normpath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, REPO + '/reviews/checks/z16')
import z16_five as Z
def sqf(x): return math.prod(p for p, e in factorint(x).items() if e % 2)
def deg(m, n):
    C = m*m + n*n; return math.isqrt(C)**2 == C or math.isqrt(2*C)**2 == 2*C
which = sys.argv[1]
if which == 'a':
    pairs = [(m, n) for m in range(2, 151) for n in range(1, m) if math.gcd(m, n) == 1]
else:
    spec = importlib.util.spec_from_file_location('te', REPO + '/experiments/local_laws_and_pairings/good_prime_mechanism/theorem_e.py')
    TE = importlib.util.module_from_spec(spec); spec.loader.exec_module(TE)
    import collections as C2
    CL = C2.defaultdict(set)
    for l in open(REPO + '/scripts/census/g1_full/modp_classes.txt'):
        p, r = map(int, l.split()); CL[p].add(r)
    def tierA(m, n): return any(n % p and (m*pow(n, -1, p)) % p in CL[p] for p in CL) or any(q % 8 == 5 and e % 2 for q, e in factorint(m*m + n*n).items())
    pairs = [(m, n) for m in range(2, 2001) for n in range(1, m) if math.gcd(m, n) == 1 and not deg(m, n) and not tierA(m, n)]
c = collections.Counter(); ok = True; bad = []
for m, n in pairs:
    c['ratios'] += 1; h = H2(m, n); c['with H2'] += h
    M, N = partner(m, n); c1 = cand_prose(m, n); c2 = cand_prose(M, N)
    e = (not c1) or (not c2)
    c['H2 and Cand empty on a side'] += h and e
    T = Z.residual(m, n, five=False)
    c['ratios with a residual tuple'] += bool(T); c['residual tuples'] += len(T); c['degenerate with a tuple'] += bool(T) and deg(m, n)
    if T and (not h or e): ok = False; bad.append((m, n, 'tuple but Cand empty or no H2'))
    for d0, d8, dL, dU in T:
        a = sqf(m*n*d0*d8) in c1; b = sqf((m*m - n*n)*dL*dU) in c2       # (m^2-n^2) = MN up to the square 4
        c['delta08 in Cand'] += a; c['deltaLU in Cand(partner)'] += b
        if not (a and b): ok = False; bad.append((m, n, (d0, d8, dL, dU)))
print(which, dict(c), bad[:5])
print('# matches' if ok else '# DIFFERS')
