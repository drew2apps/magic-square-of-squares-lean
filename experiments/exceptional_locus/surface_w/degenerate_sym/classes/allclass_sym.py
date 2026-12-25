# Written with Claude (an AI model). Tier D. c0sym_fix task 2: the 575 rank-one classes of push4_allclass with the
# all-rho closed-form archimedean bound (Lemmas SR / G / LR of c0sym, v2 code) in place of Theorem 108-rho's certified
# rho-intervals. Same test as reviews/checks/rev010a/allclass_U.py (read-only copy of its logic): a class is closed if the
# box actually tested, radius Rtest = max(bounds), contains N(gamma) hhat(B) <= 2 C0*_sym with
# C0*_sym = sqrt(((X1 + 2 log c_h)/8)^2 + ((Xi + 2 log|ab|)/8)^2), X1, Xi upper ends of arb balls.
import sys, json, math
sys.path.insert(0, '..')
from flint import arb
import smallrho as S, largerho as L, general as G
from fractions import Fraction

def Xsym(s1, s2):
    rho = arb(min(s1, s2))/arb(max(s1, s2))
    if (s1, s2) == (3, 4):   # 2+i: one-circle certificate (R) at r = 0.7, rev_c0sym mycert.py point 3/4 0.7 256 (v2/logs/two_plus_i_onecircle.log)
        return arb('7.297914268129895'), arb('9.937375452471021'), 'one-circle'
    rf = min(s1, s2)/max(s1, s2)
    if rf <= 0.1:
        b = S.bounds(rho); return b['1']['Bball'], b['i']['Bball'], 'SR'
    if rf >= 0.891125:
        b = L.bounds(rho, 0.25); return b['1'], b['i'], 'LR'
    best = None
    for r in (0.08, 0.1, 0.13, 0.18, 0.25):
        try:
            b = G.bounds(rho, r)
        except (AssertionError, ValueError):
            continue
        best = (b['1'], b['i']) if best is None else (best[0].min(b['1']), best[1].min(b['i']))
    return best[0], best[1], 'G'

rows = []
for f in ('box_known.jsonl', 'box_other.jsonl', 'box_hunted.jsonl'):
    for l in open(f):
        o = json.loads(l)
        if 'tau' not in o: continue
        r, s = o['tau']; s1, s2 = abs(r*r - s*s), 2*r*s; ab = s1*s1 - s2*s2; ch = s1*s1 + s2*s2
        rho = min(s1, s2)/max(s1, s2)
        X1, Xi, how = Xsym(s1, s2)
        C0 = (((X1 + 2*arb(ch).log())/8)**2 + ((Xi + 2*arb(abs(ab)).log())/8)**2).sqrt()
        R2 = float((2*C0).upper())
        Rtest = max(o['bounds'].values())
        rows.append({'tau': o['tau'], 'd': o['d'], 'rho': rho, 'lemma': how, 'X1': float(X1.upper()), 'Xi': float(Xi.upper()),
                     '2C0sym': R2, 'Rtest': Rtest, 'hhat_min': o['hhat_min'], 'covered': Rtest >= R2,
                     'empty': o['hhat_min'] > R2, 'inI': 0.06 <= rho <= 0.891125, 'file': f})
json.dump(rows, open('allclass_sym_rows.json', 'w'))
print('classes', len(rows))
for grp, sel in (('rho* in [0.06, 0.891125]', lambda x: x['inI']), ('rho* outside (the 108)', lambda x: not x['inI'])):
    sub = [x for x in rows if sel(x)]
    cov = [x for x in sub if x['covered']]
    emp = [x for x in sub if not x['covered'] and x['empty']]
    print(grp, ':', len(sub), '| tested box contains the box of 2 C0*_sym:', len(cov),
          '| not contained but box empty (hhat(B) > 2 C0*_sym, no gamma != 0):', len(emp),
          '| neither:', len(sub) - len(cov) - len(emp))
bad = [x for x in rows if not x['covered'] and not x['empty']]
print('worst ratios 2C0sym/Rtest among the not covered:')
for x in sorted(bad, key=lambda x: -x['2C0sym']/x['Rtest'])[:8]:
    print('  ', x['tau'], x['d'], 'rho %.4f' % x['rho'], x['lemma'], '2C0sym %.3f Rtest %.3f hhat(B) %.3f' % (x['2C0sym'], x['Rtest'], x['hhat_min']))
