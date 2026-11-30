#!/usr/bin/env python3
"""X9: a full 2-descent on y^2 = x(x - e2)(x - e3) in exactly the semantics of lean_rank's RankZeroGen.Cert
(Cert.check: every class (d1, d2), d1 over signed products of S1 = primes(e2 e3), d2 over signed products of
S2 = primes(e2 (e2 - e3)), is in `good`, or `realExcluded`, or `excludedAt` some prime power M), and, if at most four
classes survive, the certificate data and a Lean snippet modelled on lean_rank/scripts/gen_rank_zero_certs.py.

Written by an AI model (X9), not read by a person.  Untrusted generator: Lean re-checks (decide +kernel).
The exclusion test is the definition of `excludedAt` (RankZeroGen.lean, `pass`) evaluated with numpy:
  pass(s, q) <=> not (p | d1 s and p | q) and (d1 s - e2 q) mod M in {d2 r mod M : r in L}
                 and (d1 d2 (d1 s - e3 q)) mod M in L,          L = squares mod M,  s, q in L.
`excludedAt` is true iff no pair (s, q) passes.  Cross-checked against a literal transcription (`--selftest`).

usage: python3 lean_cert.py e2 e3 [--maxM N] [--lean OUT.lean NAME]
"""
import sys, itertools, json, time
from fractions import Fraction
from math import isqrt
import numpy as np
from sympy import factorint

def classes(S):
    out = []
    for k in range(len(S) + 1):
        for c in itertools.combinations(S, k):
            d = 1
            for p in c:
                d *= p
            out.append(d)
    return out + [-d for d in out]

def sqs(M):
    return sorted({r * r % M for r in range(M)})

def real_excluded(e2, e3, d1, d2):
    # literal transcription of RankZeroGen.realExcluded as used by gen_rank_zero_certs.py
    c = [(0, d1 > 0), (e2, d2 > 0), (e3, d1 * d2 > 0)]
    return any(u[1] and (not v[1]) and v[0] <= u[0] for u in c for v in c)

class Table:
    def __init__(self, p, M):
        self.p, self.M = p, M
        self.L = np.array(sqs(M), dtype=object if M > 3 * 10**9 else np.int64)
        self.isq = np.zeros(M, dtype=bool); self.isq[self.L] = True
        self.cost = len(self.L) ** 3

    def excluded(self, e2, e3, d1, d2):
        M, p, L = self.M, self.p, self.L
        s = L[:, None]; q = L[None, :]
        A = (d1 % M * s - e2 % M * q) % M
        B = ((d1 * d2) % M * ((d1 % M * s - e3 % M * q) % M)) % M
        V2 = np.zeros(M, dtype=bool); V2[(d2 % M * L) % M] = True
        prim = ~(((d1 * s) % p == 0) & (q % p == 0))
        ok = prim & V2[A] & self.isq[B]
        return not ok.any()

def excluded_literal(e2, e3, d1, d2, p, M):
    L = sqs(M)
    for s in L:
        for q in L:
            if (d1 * s) % p == 0 and q % p == 0:
                continue
            if not any((d1 * s - e2 * q - d2 * r) % M == 0 for r in L):
                continue
            if not any((d1 * d2 * (d1 * s - e3 * q) - r) % M == 0 for r in L):
                continue
            return False
    return True

def sqfree(q):
    q = Fraction(q); z = q.numerator * q.denominator
    s = -1 if z < 0 else 1; d = 1
    for p, e in factorint(abs(z)).items():
        if e % 2: d *= p
    return s * d

def sqrt_frac(q):
    q = Fraction(q); a, b = isqrt(q.numerator), isqrt(q.denominator)
    assert a * a == q.numerator and b * b == q.denominator
    return Fraction(a, b)

def descent(e2, e3, maxM=1000, maxdepth={2: 7, 3: 3}, verbose=True):
    F1 = factorint(abs(e2 * e3)); F2 = factorint(abs(e2 * (e2 - e3)))
    S1, S2 = sorted(F1), sorted(F2)
    primes = sorted(set(S1) | set(S2))
    tabs = []
    for p in primes:
        for k in range(1, maxdepth.get(p, 2) + 1):
            if p ** k <= maxM or k == 1:
                tabs.append(Table(p, p ** k))
    tabs.sort(key=lambda T: T.cost)
    good, used, n = [], {}, 0
    t0 = time.time()
    for d1 in classes(S1):
        for d2 in classes(S2):
            n += 1
            if real_excluded(e2, e3, d1, d2):
                used['real'] = used.get('real', 0) + 1
                continue
            hit = None
            for T in tabs:
                if T.excluded(e2, e3, d1, d2):
                    hit = (T.p, T.M); break
            if hit is None:
                good.append((d1, d2))
            else:
                used[hit] = used.get(hit, 0) + 1
    if verbose:
        print('classes %d, surviving %d: %s; exclusions by modulus: %s; %.1fs' % (n, len(good), good if len(good) < 40 else str(good[:40]) + '...', used, time.time() - t0), flush=True)
    return dict(e2=e2, e3=e3, S1=S1, S2=S2, F1=F1, F2=F2, good=good, used={str(k): v for k, v in used.items()}, tabs=sorted([k for k in used if k != 'real'], key=lambda t: len(sqs(t[1])) ** 3))

def torsion_witnesses(e2, e3, good):
    def wit(v1, v2, v3):
        d1, d2 = sqfree(v1), sqfree(v2)
        assert (d1, d2) in good, (v1, v2, v3, d1, d2, good)
        return (d1, d2), (sqrt_frac(Fraction(v1) / d1), sqrt_frac(Fraction(v2) / d2), sqrt_frac(Fraction(v3) / (d1 * d2)))
    return [wit(e2 * e3, -e2, -e3), wit(e2, e2 * (e2 - e3), e2 - e3), wit(e3, e3 - e2, e3 * (e3 - e2))]

def lean_q(q):
    q = Fraction(q)
    return f"({q.numerator} / {q.denominator} : ℚ)" if q.denominator != 1 else f"({q.numerator} : ℚ)"

def emit(c, tag, comment):
    e2, e3 = c['e2'], c['e3']
    def flist(F):
        return [p for p, e in sorted(F.items()) for _ in range(e)]
    out = []
    for (p, M) in c['tabs']:
        out.append(f"/-- The squares modulo `{M}`. -/\ndef sq{M}_{tag} : List ℤ := {sqs(M)}\n\n")
    tables = ", ".join(f"({p}, {M}, sq{M}_{tag})" for (p, M) in c['tabs'])
    good = ", ".join(f"({a}, {b})" for a, b in c['good'])
    out.append(f"/-! ### {comment}: `y² = x(x − ({e2}))(x − ({e3}))` -/\n\n")
    out.append(f"def c_{tag} : Cert where\n  e₂ := {e2}\n  e₃ := {e3}\n  S₁ := {c['S1']}\n  S₂ := {c['S2']}\n"
               f"  good := [{good}]\n  tables := [{tables}]\n\n")
    out.append(f"theorem c_{tag}_check : c_{tag}.check = true := by decide +kernel\n\n")
    lines = [f"theorem c_{tag}_tables : c_{tag}.TablesOK := by", "  intro T hT",
             f"  simp only [c_{tag}, List.mem_cons, List.not_mem_nil, or_false] at hT",
             "  rcases hT with " + " | ".join(["rfl"] * len(c['tabs']))]
    for (p, M) in c['tabs']:
        lines.append(f"  · exact ⟨by simpa using int_prime {p} (by norm_num), by norm_num, by norm_num, by decide +kernel⟩")
    out.append("\n".join(lines) + "\n\n")
    def witness(t):
        (d1, d2), ws = t
        wss = ", ".join(lean_q(w) for w in ws)
        return (f"⟨({d1}, {d2}), by decide, {wss}, by norm_num, by norm_num, by norm_num,\n"
                f"      by norm_num [c_{tag}], by norm_num [c_{tag}], by norm_num [c_{tag}]⟩")
    tw = c['tors']
    out.append(f"theorem finrank_{tag} : Module.finrank ℤ (curve ({e2}) ({e3})).Point = 0 :=\n"
               f"  finrank_eq_zero_of c_{tag} (by decide) (by decide) (by decide)\n"
               f"    (by norm_num [c_{tag}]) (by norm_num [c_{tag}])\n"
               f"    (cover_of_factor (F := {flist(c['F1'])}) (by norm_num) (by decide) (by decide))\n"
               f"    (cover_of_factor (F := {flist(c['F2'])}) (by norm_num) (by decide) (by decide))\n"
               f"    c_{tag}_check c_{tag}_tables (by decide) (by decide)\n"
               f"    {witness(tw[0])}\n    {witness(tw[1])}\n    {witness(tw[2])}\n\n")
    return "".join(out)

def selftest():
    import random
    random.seed(1)
    bad = 0; n = 0
    for _ in range(300):
        e2 = random.randint(-200, 200); e3 = random.randint(-200, 200)
        if e2 == 0 or e3 == 0 or e2 == e3: continue
        d1 = random.choice([1, -1, 2, -2, 3, -3, 5, 6, -10]); d2 = random.choice([1, -1, 2, -3, 7, -6])
        for (p, M) in [(2, 8), (2, 16), (3, 9), (5, 5), (7, 7), (3, 3)]:
            n += 1
            if Table(p, M).excluded(e2, e3, d1, d2) != excluded_literal(e2, e3, d1, d2, p, M):
                bad += 1
    print('selftest: %d comparisons with the literal excludedAt, %d disagreements' % (n, bad))
    return bad == 0

if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        sys.exit(0 if selftest() else 1)
    e2, e3 = int(sys.argv[1]), int(sys.argv[2])
    maxM = 1000
    if '--maxM' in sys.argv:
        maxM = int(sys.argv[sys.argv.index('--maxM') + 1])
    md = {2: 7, 3: 3}
    if '--depth' in sys.argv:
        md = json.loads(sys.argv[sys.argv.index('--depth') + 1]); md = {int(k): v for k, v in md.items()}
    c = descent(e2, e3, maxM, md, verbose='--quiet' not in sys.argv)
    if len(c['good']) <= 4 and (1, 1) in c['good']:
        c['tors'] = torsion_witnesses(e2, e3, c['good'])
        print('CERT OK: good classes', c['good'], 'tables', c['tabs'])
        if '--lean' in sys.argv:
            i = sys.argv.index('--lean')
            open(sys.argv[i + 1], 'w').write(emit(c, sys.argv[i + 2], sys.argv[i + 2]))
    else:
        print('REFUSED: %d classes survive' % len(c['good']))
    print(json.dumps({k: (v if k not in ('F1', 'F2') else {str(a): b for a, b in v.items()}) for k, v in c.items() if k != 'tors'}, default=str))
