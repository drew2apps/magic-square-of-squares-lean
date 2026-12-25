# Written with Claude (an AI model) for this project: program of the separate AI review REV_HALF, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# Written with Claude (an AI model)
# REV_HALF: recompute closures on the 80 orbits (list read as data from rev_sq/rq_survivors_80.json)
import json, sys, time
from fractions import Fraction as Fr
sys.path.insert(0, '<workspace>/rev_half')
import rh_core as C

S80 = json.load(open('<workspace>/rev_sq/rq_survivors_80.json'))
S26 = json.load(open('<workspace>/rev_sq/rq_half_survivors_26.json'))
C54 = json.load(open('<workspace>/rev_sq/rq_half_closed_54_certificates.json'))
key = lambda K: json.dumps(K)
their_open = {key(o['K']) for o in S26}
their_closed = {key(o['K']) for o in C54}
assert len(their_open) == 26 and len(their_closed) == 54 and not (their_open & their_closed)
assert {key(o['K']) for o in S80} == their_open | their_closed

def run(name, **kw):
    t0 = time.time()
    res = []
    for o in S80:
        K = o['K']
        try:
            ineqs, lbs = C.orbit_system(K, **kw)
        except C.Contradiction as e:
            res.append(dict(mu=o['mu'], coset=o['coset'], K=K, verdict='closed', reason='contradiction: ' + str(e)))
            continue
        cert = C.find_certificate(ineqs, lbs)
        if cert is None:
            res.append(dict(mu=o['mu'], coset=o['coset'], K=K, verdict='open', lbs=lbs,
                            feasible_point_logs=C.feasible_point(ineqs, lbs)))
        elif cert[0] == 'FLOAT-ONLY':
            res.append(dict(mu=o['mu'], coset=o['coset'], K=K, verdict='open', note='float LP infeasible but no exact certificate found', lbs=lbs))
        else:
            idx, ys = cert
            used = [ineqs[k] for k in idx]
            assert C.check_certificate(used, ys, lbs)
            res.append(dict(mu=o['mu'], coset=o['coset'], K=K, verdict='closed', lbs=lbs,
                            certificate=[dict(row=q['row'] + 1, tag=q['tag'], m=q['m'], kappa=q['kappa'], level=q['level'],
                                              kind=q['kind'], weight=str(y)) for q, y in zip(used, ys)]))
    closed = [r for r in res if r['verdict'] == 'closed']
    opn = [r for r in res if r['verdict'] == 'open']
    cls = {}
    for r in opn:
        k = (tuple(r['mu']), r['coset'])
        cls[k] = cls.get(k, 0) + 1
    print(f'{name}: closed {len(closed)}  open {len(opn)}  in {len(cls)} classes  ({time.time()-t0:.1f}s)')
    print('   open classes:', {f'{k[0]}{"+" if k[1]==1 else "-" if k[1]==-1 else ""}': v for k, v in sorted(cls.items())})
    return res

out = {}
out['Zp_only'] = run("Z' only (binomials mod p^2), lb 5", use_half=False, use_level4=False, mod8=False)
r1 = run("Z' + half mod p^2, lb 5 everywhere", use_half=True, use_level4=False, mod8=False)
r2 = run("Z' + half mod p^2, p_j >= 17 at edge-zero rows", use_half=True, use_level4=False, mod8=True)
r3 = run("Z' + half mod p only, lb 5", use_half=True, use_level4=False, mod8=False, half_level=1)
out['half_lb5'] = r1; out['half_lb17'] = r2; out['half_modp'] = r3
for nm, r in (('half_lb5', r1), ('half_lb17', r2)):
    mine_closed = {key(x['K']) for x in r if x['verdict'] == 'closed'}
    print(f'   {nm}: compare with REV_SQ: closed by both {len(mine_closed & their_closed)}, mine only {len(mine_closed - their_closed)}, theirs only {len(their_closed - mine_closed)}')
r4 = run("UNREVIEWED: Z' + half + level-4 relations (prod4, quart4), lb 5", use_half=True, use_level4=True, mod8=False)
r5 = run("UNREVIEWED: Z' + half + level-4 relations, p_j >= 17 at edge zeros", use_half=True, use_level4=True, mod8=True)
r6 = run("UNREVIEWED: Z' + level-4 relations, NO half", use_half=False, use_level4=True, mod8=False)
out['level4_lb5'] = r4; out['level4_lb17'] = r5; out['level4_nohalf'] = r6
json.dump(out, open('<workspace>/rev_half/rh_close.json', 'w'), indent=0, default=str)
