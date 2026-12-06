"""Written by an AI model (z47), not read by a person.

Hostile check of statement 7G-E-1 (stage 1) and of the constants of 7G-E-2 on a random sample of the 400 systems of
`seven_goal_eliminations/elim_checkpoint.txt`.  For each sampled key the system is rebuilt with z47lib (own lines,
own binomials, own PARI factors, own U, V, own constant list, own Phi_r); the authors' code (elim7.factor_polys) is
used ONLY to identify which of their factors the key's index '#i' denotes (matched to the PARI factor up to sign).
Checks: same binomial data; same number of constants; with the authors' 40 primes (43 ... 499) exactly the same
survivors; with extra small primes r = 3, 7, 11, 19, 23, 31 nothing more (or less) is excluded among the survivors.
Usage: python3 -I -B z47_stage1_check.py ELIM_DIR NSAMPLE_I NSAMPLE_II NSAMPLE_III
"""
import sys, json, random, re, time, pathlib
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import z47lib as Z
ED = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ED))
import elim7                     # only factor_polys / case_data, to decode '#i' in the keys
nI, nII, nIII = map(int, sys.argv[2:5])
ck = json.loads((ED / 'elim_checkpoint.txt').read_text().split('\n', 1)[1])
rng = random.Random(47)
keys = sorted(ck)
samp = []
for typ, n in (('I', nI), ('II', nII), ('III', nIII)):
    ks = [x for x in keys if f' type {typ} ' in x]
    samp += rng.sample(ks, min(n, len(ks)))
THEIRS = Z.primes_3mod4(43, 2000)[:40]
SMALL = [3, 7, 11, 19, 23, 31]
print("Written by an AI model (z47), not read by a person.")
tot = {'systems': 0, 'const': 0, 'same_n': 0, 'same_surv': 0, 'small_extra': 0}
for key in samp:
    m = re.match(r"(2a|2b) k=(\d+) l=(\d+) \((-?\d+), (-?\d+)\) \((-?\d+), (-?\d+), (-?\d+)\) type (I+) F1#(\S+) F2#(\S+)", key)
    shape = m.group(1); k, l = int(m.group(2)), int(m.group(3)); data = (int(m.group(4)), int(m.group(5)))
    eps = tuple(int(m.group(i)) for i in (6, 7, 8)); typ = m.group(9); i1, i2 = m.group(10), m.group(11)
    lines = Z.lines_of(shape, k, l, data)
    Nq, sq, h = Z.binomial_at(k, l, lines, eps, 'q'); Np, sp, j = Z.binomial_at(k, l, lines, eps, 'p')
    (nq0, sq0, h0), (np0, sp0, j0), _, lines0 = elim7.case_data(shape, k, l, data, eps)
    same_step = (lines0 == lines and (nq0, sq0, h0) == (Nq, sq, h) and (np0, sp0, j0) == (Np, sp, j))
    def pick(N, s, idx, their):
        if idx == '-': return None, None, None
        d, L, F = their[int(idx)]
        tc = sorted((i, jj, int(c)) for (i, jj), c in F.terms())
        for dd, LL, FF in Z.factors(N, s):
            mc = sorted(Z.form_coeffs(FF, dd))
            if dd == d and mc == tc:
                return dd, LL, FF
            if dd == d and mc == sorted((i, jj, -c) for i, jj, c in tc):
                return dd, LL, -FF          # same factor; the authors' sign of the real form is used

        raise AssertionError('no matching factor')
    d1, L1, F1 = pick(Nq, sq, i1, elim7.factor_polys(nq0, sq0))
    d2, L2, F2 = pick(Np, sp, i2, elim7.factor_polys(np0, sp0))
    if typ == 'I': ex = Z.exponents('I', k, l, j, h, d1, d2)
    elif typ == 'II': ex = Z.exponents('II', k, l, j, h, d1, None)
    else: ex = Z.exponents('III', k, l, j, h, None, d2)
    A, B = ex
    ks_ = Z.constant_list(typ, A, B, L1 if L1 else 1, L2 if L2 else 1)
    allk = [s * c for c in ks_ for s in (1, -1)]
    F1c = Z.form_coeffs(F1, d1) if F1 is not None else None; F2c = Z.form_coeffs(F2, d2) if F2 is not None else None
    t0 = time.time(); alive = list(allk); first = {}
    for r in THEIRS:
        if not alive: break
        ph = Z.phi(r, k, l, lines, eps, typ, A, B, F1c, F2c, j, h)
        nxt = []
        for c in alive:
            if c % r in ph: nxt.append(c)
            else: first[c] = r
        alive = nxt
    extra = []
    for r in SMALL:
        ph = Z.phi(r, k, l, lines, eps, typ, A, B, F1c, F2c, j, h)
        extra += [(c, r) for c in alive if c % r not in ph]
    surv_t = sorted(ck[key]['survivors']); same_surv = sorted(alive) == surv_t
    tot['systems'] += 1; tot['const'] += len(allk); tot['same_n'] += (len(allk) == ck[key]['nconst']); tot['same_surv'] += same_surv
    tot['small_extra'] += len(extra)
    print(f"{key}: step data same {same_step}; (A,B)=({A},{B}); constants mine {len(allk)} theirs {ck[key]['nconst']}; "
          f"survivors mine {sorted(alive)} theirs {surv_t} same {same_surv}; max prime mine {max(first.values()) if first else 0} "
          f"theirs {ck[key]['maxprime']}; extra exclusions by r in {SMALL}: {extra}", flush=True)
    print(f"{key}: {time.time()-t0:.1f} s", file=sys.stderr, flush=True)
print("totals:", tot)
