"""Written by an AI model, not read by a person.

Corrected copy of explore3/rank0.py (review z14, Task 4 wording: "rank0.py counts a failed pairing evaluation
(cassels returns None) as -1 ..., which ... could fake rank 0 ... the code should refuse").

How often does Sel^2 with the Cassels-Tate pairing prove rank 0 for E_A: y^2 = x(x - A^2)(x - C^2) or for
y^2 = x(x - B^2)(x - C^2)?  bound = dim Sel^2 - 2 - rank(pairing matrix on a basis of Sel^2).

Changes against explore3/rank0.py:
  1. a pairing entry that the engine does not decide (value None) makes the whole ratio "undecided"; it is never
     counted as -1 or as +1 (the old line was `G[i][j] = 0 if v == 1 else 1`).  Any value other than +1, -1, None
     raises.  A ratio where the engine raises an exception is reported as "error", separately;
  2. the two runs are fixed in the file (the old script took H, N, kind on the command line and the note did not
     record them): non-degenerate, H = 3000, 150 ratios (seed 5), and square type, H = 3000, 80 ratios (seed 5);
  3. the modules cassels.py, sel.py are loaded from explore3/ inside the repository by explicit path (the committed
     script inserted a folder outside the repository);
  4. no run time is printed, so that the output is the same on every run.

Run from the repository root:   python3 -I experiments/local_laws_and_pairings/explore_rev/rank0.py      (about 10 s)
Output: rank0.txt next to this file.  Every printed number is a count of ratios by (bound on E_A, bound on the
other curve); the bounds do not depend on the basis of Sel^2.  Last line `# matches` if (a) no ratio is undecided or
in error, (b) the non-degenerate block equals explore3/rank0.txt (37 / 34 / 62 and 36 / 47 / 41 / 26), and (c) the
square-type block equals review z14's rerun at H = 3000 (reviews/checks/z14/e3_rank0_rerun.txt: 24 / 26 / 40 and
19 / 23 / 18 / 20; the note's "38" was produced with a height that was not recorded and is not reproduced)."""
import sys, random, collections, importlib.util
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
RP = HERE.parent
_KEEP = list(sys.path)

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    sys.path[:] = _KEEP
    return mod

CS = _load('cassels', RP / 'explore3' / 'cassels.py')
SL = _load('sel', RP / 'explore3' / 'sel.py')

class Undecided(Exception):
    pass

def rank2(M):
    M = [r[:] for r in M]; rk = 0; n = len(M)
    for c in range(n):
        piv = next((i for i in range(rk, n) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(n):
            if i != rk and M[i][c]:
                M[i] = [x ^ y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def bound(e, seed):
    rng = random.Random(seed)
    S = sorted({2} | set().union(*[CS.primes_of(abs(e[i] - e[j])) for i in range(3) for j in range(i)]))
    LI = {p: SL.local_image(e, p, rng) for p in S}
    g2 = [-1] + S
    gen_pairs = [(g, 1) for g in g2] + [(1, g) for g in g2]
    def t_full(gp):
        out = [(LI[p], SL.cls2(gp[0], gp[1], p)) for p in S]
        out.append(([], 1 if gp[0] < 0 else 0))
        return out
    basis = []
    for k in SL.nullspace(gen_pairs, t_full):
        c1 = c2 = 1
        for i, gp in enumerate(gen_pairs):
            if k >> i & 1:
                c1 *= gp[0]; c2 *= gp[1]
        basis.append((CS.sqf(c1), CS.sqf(c2)))
    d = len(basis)
    G = [[0] * d for _ in range(d)]
    for i in range(d):
        for j in range(i + 1, d):
            v, info = CS.cassels(e, CS.triple(basis[i]), CS.triple(basis[j]), seed=seed)
            if v is None:
                raise Undecided('pairing entry not decided: %r' % (info,))
            if v not in (1, -1):
                raise ValueError('unexpected pairing value %r' % (v,))
            G[i][j] = G[j][i] = 0 if v == 1 else 1
    return d, d - rank2(G) - 2

def is_sq(x):
    r = isqrt(x); return r * r == x

def draw(kind, H, N):
    rng = random.Random(5); pairs = []
    if kind == 'nd':
        while len(pairs) < N:
            m = rng.randint(2, H); n = rng.randint(1, m - 1)
            if gcd(m, n) != 1 or not ((m * n) % 4 == 0 or (m - n) % 8 == 0 or (m + n) % 8 == 0):
                continue
            S = m * m + n * n
            if is_sq(S) or (S % 2 == 0 and is_sq(S // 2)):
                continue
            pairs.append((m, n))
    else:
        for a in range(2, 80):
            for b in range(1, a):
                if gcd(a, b) == 1 and (a - b) % 2 == 1:
                    m, n = max(a * a - b * b, 2 * a * b), min(a * a - b * b, 2 * a * b)
                    if (m * n) % 4 == 0 and m <= H:
                        pairs.append((m, n))
        rng.shuffle(pairs); pairs = pairs[:N]
    return pairs

def block(kind, H, N):
    pairs = draw(kind, H, N)
    out = collections.Counter(); undecided = []; errors = []
    for (m, n) in pairs:
        A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
        try:
            dA, bA = bound((0, A * A, C * C), 7); dB, bB = bound((0, B * B, C * C), 7)
        except Undecided:
            undecided.append((m, n)); continue
        except Exception:
            errors.append((m, n)); continue
        out[('bound on E_A', bA)] += 1; out[('bound on the other curve', bB)] += 1
        out[('min of the two bounds', min(bA, bB))] += 1
        out[('parity of the two bounds', (bA % 2, bB % 2))] += 1
    print(kind, 'H', H, 'ratios', len(pairs), 'distinct', len(set(pairs)), 'undecided', len(undecided), undecided,
          'error', len(errors), errors)
    for k, v in sorted(out.items()):
        print('  ', v, k)
    summary = (out[('bound on E_A', 0)], out[('bound on the other curve', 0)], out[('min of the two bounds', 0)],
               tuple(out[('parity of the two bounds', p)] for p in ((0, 0), (0, 1), (1, 0), (1, 1))))
    return summary, len(undecided) + len(errors)

s1, bad1 = block('nd', 3000, 150)
s2, bad2 = block('sq', 3000, 80)
print('non-degenerate: bound 0 on E_A / on the other / on at least one, parities (ee, eo, oe, oo):', s1)
print('square type:    bound 0 on E_A / on the other / on at least one, parities (ee, eo, oe, oo):', s2)
ok = (bad1 == 0 and bad2 == 0 and CS.STATS['partial_factor'] == 0 and s1 == (37, 34, 62, (36, 47, 41, 26)) and s2 == (24, 26, 40, (19, 23, 18, 20)))
# conductor, run 13 (review z20): a partial factorisation (cassels.primes_of's timeout branch) must not pass
print('# matches' if ok else '# DIFFERS')
