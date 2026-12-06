"""Written by an AI model, not read by a person.

GOOD_PRIME.md, item 2, direct test with the repository's local code.  For a fixed sample of the ratios of
experiments/census_extended/stress_test_and_degenerate_types/g2/g2_15000_need_good.txt (every 7th line: 120 ratios) the residual four-form tuples (those
allowed at every bad prime; reviews/checks/z16/z16_five.residual, which uses g1/exact_local.py) are computed,
and for every good prime p = 1 (mod 4) below 300 the repository's allowed set at p (exact_local.allowed_at) decides
which residual tuples p kills.  Compared with s_p of good_model.py (an independent enumeration of P^1(F_p),
averaged over all good residues): per prime the fraction of (tuple, prime) cases killed against 1 - s_p, and the
number of tuples that survive every good prime up to x against the sum over tuples of the product of s_p.
Also: for each (ratio, good prime) the repository's allowed set must equal good_model's (asserted through the
kill decisions of every residual tuple).
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/good_direct.py"""
import sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parent.parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'reviews' / 'checks' / 'z16'))
import numpy as np
from sympy import primerange
import good_model as GM
import z16_five as Z
X = Z.X

PR = [p for p in primerange(17, 300) if p % 4 == 1]
S = {}
for p in PR:
    res = GM.good_residues(p); masks = np.concatenate([GM.allowed_masks(p, res[i:i + 200]) for i in range(0, len(res), 200)])
    S[p] = (float(np.mean([bin(int(x)).count('1') for x in masks]))/16, dict(zip((int(r) for r in res), (int(x) for x in masks))))

lines = [l.split()[0] for l in open(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g2' / 'g2_15000_need_good.txt') if l.strip()]
pairs = [tuple(int(x) for x in l.split(',')) for l in lines[::7]]
stat = {p: [0, 0] for p in PR}; ntup = 0; agree = cases = 0
cuts = [29, 41, 61, 101, 181, 293]; surv = {c: 0 for c in cuts}; pred = {c: 0.0 for c in cuts}; first = {}
for m, n in pairs:
    T = Z.residual(m, n, five=False); forms = Z.TD.magic(m, n)[0]; bad = set(Z.bad_primes(m, n)); ntup += len(T)
    alive = {t: True for t in T}; pr = 1.0; ci = 0
    for p in PR:
        if p not in bad:
            L, al = X.allowed_at(forms, p); mask = S[p][1][(m*pow(n, -1, p)) % p]
            for t in T:
                lab = tuple(L.dlabel(d) for d in t); ok = lab in al
                code = sum(l[1] << j for j, l in enumerate(lab)); ok2 = bool(mask >> code & 1)     # labels (0, e_j) at a good prime
                assert all(l[0] == 0 for l in lab)
                cases += 1; agree += ok == ok2
                stat[p][0] += 1; stat[p][1] += not ok
                if alive[t] and not ok: alive[t] = False; first[p] = first.get(p, 0) + 1
            pr *= S[p][0]
        while ci < len(cuts) and p >= max(q for q in PR if q <= cuts[ci]):
            surv[cuts[ci]] += sum(alive.values()); pred[cuts[ci]] += pr*len(T); ci += 1
print('%d ratios (every 7th of the 836), %d residual four-form tuples; good primes p = 1 (mod 4), 17 <= p < 300' % (len(pairs), ntup))
print('kill decisions, repository (exact_local.allowed_at) against good_model.allowed_masks: %d of %d (tuple, prime) cases agree' % (agree, cases))
print('    p  cases  killed  fraction  1-s_p(all residues)')
for p in PR:
    if stat[p][0]: print('%5d  %5d  %5d  %.3f  %.3f' % (p, stat[p][0], stat[p][1], stat[p][1]/stat[p][0], 1 - S[p][0]))
tot = sum(v[0] for v in stat.values()); kil = sum(v[1] for v in stat.values()); exp = sum(v[0]*(1 - S[p][0]) for p, v in stat.items())
print('all primes: killed %d of %d cases; the model expects %.0f' % (kil, tot, exp))
print('tuples that survive every good prime p = 1 (4) up to x (computed; model = sum over tuples of the product of s_p over the good primes of the ratio):')
for c in cuts: print('  x = %3d: %4d   model %.2f' % (c, surv[c], pred[c]))
print('first good prime that kills a tuple (primes taken in increasing order): %s' % ' '.join('%d:%d' % kv for kv in sorted(first.items())))
ok = agree == cases and surv[293] == 0
print('# matches' if ok else '# DIFFERS')
