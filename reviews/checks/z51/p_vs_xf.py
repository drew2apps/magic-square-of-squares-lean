# Written by an AI model (z51), not read by a person.
"""Review z51, task 1: X8's Theorem P (variables (r, s), r > s > 0) against XF-4 (variables (r', s'), r' odd, s'
even, signed a', b') on the same curves, with k = r^2 + s^2 prime = 5 (mod 8) (and, as a control, = 1 (mod 8)).

For every coprime r > s > 0 of opposite parity with a = r^2 + 2rs - s^2, b = |r^2 - 2rs - s^2|, k all prime:
  side E : y^2 = x(x + a^2)(x - b^2)      (X8's E)         P applies iff s odd and (b/k) = +1
  side T : y^2 = x(x + b^2)(x - a^2)      (X8's E^(-1))    P applies iff b = 7 (mod 8) and (a/k) = +1
For each curve y^2 = x(x + beta^2)(x - alpha^2) the normalised XF pair (r', s') with |a'| = alpha, |b'| = beta is found
by trying (r, +-s), (s, +-r); XF-4 applies iff every prime of beta is 7 (mod 8) (here beta prime), alpha prime, k prime.
Predictions of the pairing value on Sel^2/E[2] (dimension 2 when (k/alpha) = +1):
  P_cong : X8's congruence law (E: (r+s) mod 16 in {7,9,11,13}; T: X mod 16 in {7,9,11,13}, X = r-s (s odd), r+s (s even))
  P_sym  : X8's symbol form (E: (b/k)_4 (k/a)^[(b/a)=-1]; T: (a/k)_4 (k/b)^[(a/b)=-1]), with true quartic symbols
  XF     : XF-3's product t_2 t_p prod t_q, own code from EXCEPTIONAL_FAMILY.md section 4
  XF_pqk : XF-4's prime-triple form (k = 1 mod 8: -1 iff p = 15, 17 mod 32; k = 5 mod 8: t_p (p/q))
Compared with PARI ellrank (R + s = 2 expected; s = 2 iff pairing -1) and, for the first NEXACT curves of each
(k mod 8, side) with dim Sel^2/E[2] = 2, with the repository's exact Cassels-Tate code scripts/census/g1_full/rank_second.py
(as used by exceptional_rank/ct_check.py: bound = dim Sel^2 - 2 - rank of the pairing matrix); NEXACT per side for
k = 5 (mod 8), NEXACT // 4 per side for k = 1 (mod 8).
usage: python3 -I p_vs_xf.py RMAX NEXACT  (from any directory; exits 1 on any disagreement)"""
import sys, json, random, time
import os as _os, pathlib as _pl
_HERE = _pl.Path(__file__).resolve().parent
_ROOT = _HERE.parents[2] if (_HERE.parent.name == 'checks') else _pl.Path(_os.environ.get('MSS_REPO', '<workspace>/pub16/repo'))
from math import gcd
sys.path.insert(0, str(_ROOT / 'scripts' / 'census' / 'g1_full'))
import rank_second as RS
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
from sympy import isprime, factorint

def leg(x, p): return 1 if pow(x % p, (p - 1) // 2, p) == 1 else -1
def q4(x, p):
    v = pow(x % p, (p - 1) // 4, p)
    assert v in (1, p - 1), (x, p)
    return 1 if v == 1 else -1

def exact_bound(es, seed):
    bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(seed))
    Ds = [RS.DFull(es, s_) for s_ in sel]
    Mx = [[Ds[i].pairing(b_)[0] for b_ in sel] for i in range(len(sel))]
    for i in range(len(sel)):
        assert Mx[i][i] == 1
        for j in range(len(sel)): assert Mx[i][j] == Mx[j][i]
    rho = len(RS.f2_span([sum((0 if v == 1 else 1) << j for j, v in enumerate(r)) for r in Mx]))
    return len(sel), rho

def xf_pair(alpha, beta, r, s):
    for (r1, s1) in ((r, s), (r, -s), (s, r), (s, -r)):
        if r1 % 2 == 0: continue
        a1 = r1*r1 - 2*r1*s1 - s1*s1; b1 = r1*r1 + 2*r1*s1 - s1*s1
        if abs(a1) == alpha and abs(b1) == beta: return r1, s1, a1, b1
    raise ValueError((alpha, beta, r, s))

def xf_value(r1, s1, a1, b1, k):
    p = abs(a1); t = -1 if (s1 % 4 == 0 and a1 < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in factorint(abs(b1)).items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t

def xf_pqk(p, q, k):
    if k % 8 == 1: return -1 if p % 32 in (15, 17) else 1
    return (1 if p % 32 in (1, 15) else -1) * leg(p, q)

RMAX = int(sys.argv[1]); NEXACT = int(sys.argv[2])
print("Written by an AI model (z51), not read by a person.")
t0 = time.time()
stats = {}; nexact = {}; rows = []
def bump(key):
    stats[key] = stats.get(key, 0) + 1
for r in range(2, RMAX):
    for s in range(1, r):
        if (r - s) % 2 == 0 or gcd(r, s) != 1: continue
        a = r*r + 2*r*s - s*s; b0 = r*r - 2*r*s - s*s; b = abs(b0); k = r*r + s*s
        if b < 2 or not (isprime(a) and isprime(b) and isprime(k)): continue
        for side in ('E', 'T'):
            if side == 'E':
                alpha, beta = b, a
                P_app = (s % 2 == 1)
                X = r + s
            else:
                alpha, beta = a, b
                P_app = (b % 8 == 7)
                X = r - s if s % 2 else r + s
            XF_app = (beta % 8 == 7)
            if P_app != XF_app: bump(('hyp_mismatch', side)); continue
            if not P_app: continue
            kmod = k % 8
            minimal = leg(k, alpha) == -1          # (k/alpha) = -1: Sel^2 = E[2]
            # X8's 2-Selmer condition: E side (b/k), twist (a/k); same as (k/alpha) by reciprocity
            assert minimal == (leg(alpha, k) == -1)
            E = pari.ellinit([0, beta*beta - alpha*alpha, 0, -alpha*alpha*beta*beta, 0])
            R = pari.ellrank(E); lo, hi, sh = int(R[0]), int(R[1]), int(R[2])
            rec = dict(r=r, s=s, side=side, a=a, b=b, b0sign=1 if b0 > 0 else -1, k=k, kmod8=kmod, alpha=alpha, beta=beta,
                       minimal=minimal, pari=[lo, hi, sh])
            if minimal:
                bump(('minimal', kmod, side, 'pari_ok' if (hi, sh) == (0, 0) else 'PARI_BAD'))
                rows.append(rec); continue
            Pc = -1 if (X % 16) in (7, 9, 11, 13) else 1
            if side == 'E': Ps = q4(b, k) * (leg(k, a) if leg(b, a) == -1 else 1)
            else: Ps = q4(a, k) * (leg(k, b) if leg(a, b) == -1 else 1)
            r1, s1, a1, b1 = xf_pair(alpha, beta, r, s)
            assert (a1 % 16 == 1) and (r1*r1 + s1*s1 == k)
            XFv = xf_value(r1, s1, a1, b1, k)
            XFp = xf_pqk(abs(a1), abs(b1), k)
            pari_val = -1 if (hi + sh == 2 and sh == 2) else (1 if hi + sh == 2 else 0)
            rec.update(P_cong=Pc, P_sym=Ps, XF=XFv, XF_pqk=XFp, pari_val=pari_val, xf_rs=[r1, s1, a1, b1])
            ex = None
            key = (kmod, side)
            if nexact.get(key, 0) < (NEXACT if kmod == 5 else NEXACT // 4):
                es = sorted([0, -beta*beta, alpha*alpha])
                try:
                    res = {exact_bound(es, sd) for sd in (1, 2)}
                    assert len(res) == 1, res
                    (dim, rho), = res
                    bd = dim - 2 - rho
                    ex = -1 if bd == 0 else (1 if bd == 2 else 0)
                    rec['exact'] = [dim, rho, bd]
                except AssertionError as e:
                    rec['exact'] = 'refused: %s' % e
                nexact[key] = nexact.get(key, 0) + 1
            rec['exact_val'] = ex
            vals = [Pc, Ps, XFv, XFp, pari_val] + ([ex] if ex is not None else [])
            agree = len(set(vals)) == 1
            bump(('pairing', kmod, side, 'all_agree' if agree else 'DISAGREE'))
            if ex is not None: bump(('exact_run', kmod, side, 'agree' if ex == Pc else 'EXACT_DIFF'))
            if isinstance(rec.get('exact'), str): bump(('exact_refused', kmod, side))
            if not agree: print('DISAGREE', json.dumps(rec), flush=True)
            rows.append(rec)
if _HERE.parent.name != 'checks':            # rows are written only outside the repository
    with open(str(_HERE / ('p_vs_xf_rows_%d.jsonl' % RMAX)), 'w') as f:
        for rec in rows: f.write(json.dumps(rec) + '\n')
for k_ in sorted(stats, key=str): print(k_, stats[k_])
print('run time %.0f s' % (time.time() - t0))
bad = [k_ for k_ in stats if 'DISAGREE' in k_ or 'PARI_BAD' in k_ or 'EXACT_DIFF' in k_ or 'hyp_mismatch' in k_]
print('# matches' if not bad else '# DIFFERS')
sys.exit(1 if bad else 0)
