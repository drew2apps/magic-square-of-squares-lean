"""L6 (round 15): the residue tables of the sieve for an everywhere locally soluble four-form tuple at a ratio without a
trivial point (GOOD_PRIME.md section 3.3). Written by an AI model; not read by a person. Experiment (tier D), not
counted; nothing here changes the census.

For a fixed tuple tau = (d0, d8, dL, dU) with entries in {1, 2, 7, 14} and every odd prime p with 7 <= p <= PMAX, the
projective classes r = m/n (mod p) (r = p stands for n = 0 mod p) at which tau is NOT excluded by the local test at p:
  - r a bad residue of p (r = 0, +-1, r^2 = -1, r^8 + 14 r^4 + 1 = 0, or n = 0): kept (the bad prime is tested exactly
    later, l6_exact.py);
  - p = 1 (mod 4), r good: kept iff the vector of Legendre symbols of tau is in the allowed set at p
    (good_model.allowed_masks, an enumeration of P^1(F_p); checked against the repository's exact_local by
    good_direct.py on 27,266 of 27,266 cases, and here again by --check);
  - p = 3 (mod 4), r good: kept iff some point of P^1(F_p) has all four norms nonzero squares
    (good_model.all_or_nothing: at such p every tuple has the same label);
  - p = 7 also carries the support condition of tau (tuple_descent.magic: the primes of dL, dU divide 2(m - n)(m + n),
    those of d0, d8 divide 2mn): when 7 divides an entry, only the classes it allows are kept, and a good residue of 7
    is never kept (7 excludes every tuple at its good residues, good_model).
  - 3, 5 and 13 have no good residue (every residue is bad), so they are left to l6_exact.py with the other bad primes.
Output: one line per prime "p k r1 r2 ... rk" (the kept classes), written to OUT.
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_els_sieve/l6_tables.py D0,D8,DL,DU PMAX OUT [--check N]"""
import sys, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / 'experiments' / 'local_laws_and_pairings' / 'good_prime_mechanism'))
sys.path.insert(0, str(REPO / 'reviews' / 'checks' / 'z16'))
import numpy as np
from sympy import primerange
import good_model as GM


def leg(d, p): return 0 if pow(d % p, (p - 1) // 2, p) == 1 else 1


def kept(tau, p):
    good = set(int(r) for r in GM.good_residues(p))
    keep = [r for r in range(p + 1) if r not in good]                  # bad residues and r = p (n = 0)
    if p == 7:
        # support: 7 | dL or dU needs 7 | (m - n)(m + n), i.e. r = +-1; 7 | d0 or d8 needs 7 | mn, i.e. r in {0, p}
        need = set(range(p + 1))
        if tau[2] % 7 == 0 or tau[3] % 7 == 0: need &= {1, p - 1}
        if tau[0] % 7 == 0 or tau[1] % 7 == 0: need &= {0, p}
        return sorted(r for r in keep if r in need)
    if not good: return keep
    gl = sorted(good)
    if p % 4 == 1:
        code = sum(leg(d, p) << j for j, d in enumerate(tau))
        masks = np.concatenate([GM.allowed_masks(p, gl[i:i + 200]) for i in range(0, len(gl), 200)])
        keep += [r for r, mk in zip(gl, masks) if int(mk) >> code & 1]
    else:
        ok = GM.all_or_nothing(p, gl)
        keep += [r for r, o in zip(gl, ok) if o]
    return sorted(keep)


def check(tau, table, N):
    """Compare the table with the repository's exact local test at N random ratios (fixed seed)."""
    import z16_five as Z
    X = Z.X; rnd = random.Random(20261128); agree = cases = 0
    from math import gcd
    while cases < N:
        m = rnd.randrange(2, 10**6); n = rnd.randrange(1, m)
        if gcd(m, n) != 1: continue
        forms = Z.TD.magic(m, n)[0]
        for p in table:
            if p == 7 or p % 4 == 3: continue
            if n % p == 0: continue
            r = m * pow(n, -1, p) % p
            if r not in set(int(x) for x in GM.good_residues(p)): continue
            L, al = X.allowed_at(forms, p)
            ok = tuple(L.dlabel(d) for d in tau) in al
            cases += 1; agree += ok == (r in table[p])
            if cases >= N: break
    return agree, cases


def main():
    tau = tuple(int(x) for x in sys.argv[1].split(',')); PMAX = int(sys.argv[2]); OUT = sys.argv[3]
    assert len(tau) == 4 and all(d in (1, 2, 7, 14) for d in tau)
    table = {p: kept(tau, p) for p in primerange(7, PMAX + 1)}
    with open(OUT, 'w') as fo:
        fo.write('# l6_tables.py %s %d. Written by an AI model; not read by a person.\n' % (sys.argv[1], PMAX))
        for p, ks in table.items(): fo.write('%d %d %s\n' % (p, len(ks), ' '.join(map(str, ks))))
    frac = [(p, len(table[p]) / (p + 1)) for p in table]
    print('tuple %s, primes 7..%d: %d tables; kept fraction at 7: %.3f, 17: %.3f, 29: %.3f, 37: %.3f, 41: %.3f' % (
        tau, PMAX, len(table), *[f for p, f in frac if p in (7, 17, 29, 37, 41)]))
    lp = sum(np.log10(f) for p, f in frac)
    print('log10 of the product of the kept fractions (the model for the surviving share of ratios): %.2f' % lp)
    if '--check' in sys.argv:
        N = int(sys.argv[sys.argv.index('--check') + 1]); a, c = check(tau, {p: set(v) for p, v in table.items()}, N)
        print('check against exact_local.allowed_at at good p = 1 (mod 4): %d of %d (ratio, prime) cases agree' % (a, c))


if __name__ == '__main__':
    main()
