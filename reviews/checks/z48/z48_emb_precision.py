"""Written by an AI model (z48), not read by a person.
z48_emb_precision.py: the precision defect of scripts/census/g1_full/rank_fisher_theta4_norm.py, shown on a unit, and the
proposed regression test.  emb_rows(K, wts, nblk) returns the rows of M with |M x|^2 = sum_sigma w_sigma |sigma(x)|^2;
for x = the coordinates of a unit eps^k of L = Q(sqrt D0), sigma_2(x) = +-1/sigma_1(x) is tiny, and computing it
as the row (sigma(1), sigma(w)) times the integer coordinates cancels about log10|sigma_1| digits.  The rows come out
of emb_rows at mpmath's global precision (15 digits by default: emb() works at its own precision, but the products
sqrt(w) * sigma(.) in emb_rows are taken outside any workdps), so the small embedding is lost as soon as the
coordinates exceed about 15 digits.
Test: for D0 = 5820647 ((945,248), where the finder worked) and D0 = 521266 (the last pair, where it failed), and
k = 1, 2: log10 of |row_2 . coords(eps^k)| at the module's precision, against the exact value -k log10|sigma_1(eps)|,
then the same with the rows built inside mpmath.workdps(P), P = 50 + 2 * (digits of the coordinates).
The module is imported from a copy of the repository (no file of the tree is written)."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, time
sys.path.insert(0, str(_REPO / 'scripts/census/g1_full'))
sys.argv = [sys.argv[0]]
import mpmath
import rank_fisher_theta4_norm as N
pari = N.pari
t0 = time.time()
def emb_rows_fixed(K, wts, nblk, dps):
    """the proposed fix: the embeddings of the integral basis (1, w) computed at dps digits (w = a0 + a1 sqrt(D0)),
    all products inside workdps(dps); dps chosen by the caller from the size of the lattice coordinates."""
    from fractions import Fraction as Fr
    wl = pari.lift(K.w); a0 = Fr(str(pari.polcoef(wl, 0, 'y'))); a1 = Fr(str(pari.polcoef(wl, 1, 'y')))
    with mpmath.workdps(dps):
        f = lambda q: mpmath.mpf(q.numerator) / q.denominator
        s = mpmath.sqrt(abs(K.D0))
        if K.real:
            w0 = [mpmath.mpf(1), mpmath.mpf(1)]; ww = [f(a0) + f(a1) * s, f(a0) - f(a1) * s]
        else:
            w0 = [mpmath.mpc(1)]; ww = [mpmath.mpc(f(a0), f(a1) * s)]
        rows = []
        for s_ in range(len(w0)):
            for blk in range(nblk):
                sw = mpmath.sqrt(mpmath.mpf(wts[blk][s_]))
                if K.real:
                    r = [mpmath.mpf(0)] * (2 * nblk); r[2 * blk] = sw * w0[s_]; r[2 * blk + 1] = sw * ww[s_]; rows.append(r)
                else:
                    rr = [mpmath.mpf(0)] * (2 * nblk); ri = [mpmath.mpf(0)] * (2 * nblk)
                    for i, b_ in enumerate((w0[s_], ww[s_])):
                        rr[2 * blk + i] = sw * mpmath.sqrt(2) * mpmath.re(b_); ri[2 * blk + i] = sw * mpmath.sqrt(2) * mpmath.im(b_)
                    rows.append(rr); rows.append(ri)
    return rows
ok = True
for D0 in (5820647, 521266):
    K = N.Fld(D0)
    eps = pari.Mod(pari.lift(K.bnf.bnf_get_fu()[0]) if hasattr(K.bnf, 'bnf_get_fu') else pari.lift(pari('bnfinit(y^2-(%d),1).fu[1]' % D0)), K.pol)
    reg = float(pari('bnfinit(y^2-(%d),1).reg' % D0))
    for k in (1, 2):
        z = eps ** k
        c = K.coords(z)
        dig = max(len(str(abs(x))) for x in c)
        exact_small = -k * reg / mpmath.log(10)     # log10 of the small embedding |sigma_2(eps^k)| = exp(-k R)
        rows = N.emb_rows(K, [[1, 1]], 1)              # as the module builds them (global mpmath precision)
        with mpmath.workdps(dig + 60):
            vals = [abs(sum(r[j] * c[j] for j in range(2))) for r in rows]
            got = min(vals)
            lg = float(mpmath.log10(got)) if got != 0 else float('-inf')
        P = 50 + 2 * dig
        with mpmath.workdps(P):
            rows_hp = emb_rows_fixed(K, [[1, 1]], 1, P)
            vals_hp = [abs(sum(r[j] * c[j] for j in range(2))) for r in rows_hp]
            lg_hp = float(mpmath.log10(min(vals_hp)))
        with mpmath.workdps(P):
            rows_mod = N.emb_rows(K, [[1, 1]], 1)       # the module's function called inside workdps(P): emb() still
            vals_mod = [abs(sum(r[j] * c[j] for j in range(2))) for r in rows_mod]   # drops to its own 50 digits
            lg_mod = float(mpmath.log10(min(vals_mod)))
        good_hp = abs(lg_hp - float(exact_small)) < 1e-6
        ok &= good_hp
        print('D0 = %d, regulator %.3f, eps^%d: coordinates of %d digits; log10 small embedding: exact %.3f; module rows '
              '(global dps %d) %.3f; module rows inside workdps(%d) %.3f; fixed rows (sigma(w) at %d digits) %.3f%s'
              % (D0, reg, k, dig, float(exact_small), mpmath.mp.dps, lg, P, lg_mod, P, lg_hp, '' if good_hp else '  FIX WRONG'))
print('time %.1f s' % (time.time() - t0))
print('# matches' if ok else '# DIFFERS')
