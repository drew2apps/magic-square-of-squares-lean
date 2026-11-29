"""Written by an AI model, not read by a person.
Cross-check of NINE_TWO_PRIMES_ALL.md against agent N9's exact code (byte copies in n9_copy/: nine2.py, uniform.py),
on every case with k, l <= 6 (248,832 cases: support, role assignment, signs).
 - the pattern of the note (AA, BB, mixed-pi, mixed-sigma) against N9's (pattern A/B at pi and at sigma);
 - where N9 has pattern B at pi: the note's exponent n (computed from the Lemma H data: n = 2l/gcd(m, 2l) in BB,
   n = j/gcd(j, 2l) in the mirror of section 5) against N9's n; the same at sigma with n';
 - the first-step resultants, recomputed here with PARI from N9's polynomials P1, P2:
   |Res_w(P1(0,w), P2(0,w))| = (2^n +- 1)^d and |Res_z(P1(z,0), P2(z,0))| = (2^n' +- 1)^d';
 - in pattern BB the SIGN: Lemma H's congruences (1), (2) predict 2^n = delta (mod pi^{2g}) with
   delta = e1^{m/d} * (-c3 sign(kappa0))^n; the resultant must be (2^n - delta)^d exactly.
Run from the repository root:  python3 -I experiments/research-pairing/nine_two_primes_check/cross_n9.py   (about 1 min)
"""
import sys, pathlib
from math import gcd
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / 'n9_copy'))
import h_common as H
import uniform as U9
import nine2 as N9
pari, z, w = N9.pari, N9.z, N9.w
K = 6
ok = True; st = {}
def bump(key, n=1): st[key] = st.get(key, 0) + n
NPAT = {(False, False): 'AA', (True, True): 'BB', (False, True): 'mixed-pi', (True, False): 'mixed-sigma'}

def delta(d, L):
    """Sign predicted by Lemma H (1), (2) modulo pi^{2g}: 2^n == delta, n = 2L/gcd(m, 2L)  (pattern BB)."""
    dd = gcd(d['m'], 2 * L); n = 2 * L // dd
    return n, dd, d['e1']**(d['m'] // dd) * (-d['c3'] * (1 if d['k0'] > 0 else -1))**n

for k in range(1, K + 1):
    for l in range(1, K + 1):
        g1 = list(H.cases(k, l)); g2 = list(U9.cases(k, l)); assert g1 == g2 == list(N9.cases(k, l))
        for S1, S2, perm, signs in g1:
            bump('cases')
            out = U9.analyse(k, l, S1, S2, perm)
            cf = H.config(k, l, S1, S2, perm, signs); pat = H.pattern(cf)
            if NPAT[(out['piB'], out['siB'])] != pat: ok = False; bump('pattern differs')
            g = k - S2[0]; h = l - abs(S1[1]); assert (g, h) == (out['g'], out['h'])
            P1, P2 = N9.polys(k, l, perm, signs)
            eps = 1 if S2[1] == l else -1; mp = k - eps * S2[0]; m9 = l - S1[1]
            role = cf['role']
            if out['piB']:
                R = abs(int(pari.polresultant(pari.subst(P1, z, 0), pari.subst(P2, z, 0), w)))
                dd = gcd(m9, 2 * l); n9 = out['n']
                data = H.lemma_h_data(cf)
                if pat == 'BB':
                    preds = {delta(d, l) for d in data}
                    if len(preds) != 1: ok = False; bump('BB: orientations disagree')
                    n, d2, dl = next(iter(preds))
                    if n != n9 or d2 != dd: ok = False; bump('BB: n differs (pi)')
                    if R != (2**n - dl)**dd: ok = False; bump('BB: resultant or sign differs (pi)')
                    bump('BB: n, resultant and sign agree (pi)')
                else:    # mixed-sigma: mirror of section 5: j = |e(S1) - e(X_ab)|
                    e = {'X1': 0, 'S1': m9, 'X2': 2 * l}
                    xab = [nm for nm in ('X1', 'X2') if role[nm] in 'ab'][0]
                    j = abs(e['S1'] - e[xab]); n = j // gcd(j, 2 * l)
                    if n != n9 or R not in ((2**n - 1)**dd, (2**n + 1)**dd): ok = False; bump('mixed-sigma: differs (pi)')
                    bump('mixed-sigma: n and resultant agree (pi)')
            if out['siB']:
                R = abs(int(pari.polresultant(pari.subst(P1, w, 0), pari.subst(P2, w, 0), z)))
                dd = gcd(mp, 2 * k); n9 = out['n2']
                if pat == 'BB':
                    preds = {delta(d, k) for d in H.lemma_h_data(H.mirror(cf))}
                    if len(preds) != 1: ok = False; bump('BB: orientations disagree')
                    n, d2, dl = next(iter(preds))
                    if n != n9 or d2 != dd: ok = False; bump('BB: n differs (sigma)')
                    if R != (2**n - dl)**dd: ok = False; bump('BB: resultant or sign differs (sigma)')
                    bump('BB: n, resultant and sign agree (sigma)')
                else:    # mixed-pi, section 5: j = |f(S2) - f(X_ab)|, n' = j / gcd(j, 2k)
                    f = {'X1': 0, 'S2': mp, 'X2': 2 * k}
                    xab = [nm for nm in ('X1', 'X2') if role[nm] in 'ab'][0]
                    j = abs(f['S2'] - f[xab]); n = j // gcd(j, 2 * k)
                    if n != n9 or R not in ((2**n - 1)**dd, (2**n + 1)**dd): ok = False; bump('mixed-pi: differs (sigma)')
                    if not 1 <= n <= 2 * k - 1: ok = False; bump('mixed-pi: n out of range')
                    bump('mixed-pi: n and resultant agree (sigma)')
            if pat == 'AA':
                if out['verdict'] != 'A': ok = False; bump('AA verdict differs')
                bump('AA: closed by both')
            bump('N9 verdict ' + out['verdict'])
for key in sorted(st): print('%s: %d' % (key, st[key]))
ok &= not [key for key in st if 'differ' in key or 'disagree' in key or 'out of range' in key]
print('# matches' if ok else '# DIFFERS')
