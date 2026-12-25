# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# bcheck: B_AB(w) = <psi_A(w), psi_B(w)> at K-points of C_AB on a fibre where Jac(C_AB) has positive K-rank
# (4+1: rank 2 over Q on one Q-twist). Bounded values expected (class c_AB is 2-torsion by the X -> -X argument).
# Written with Claude (an AI model), agent B3BOX. Tier D.
import sys, time; sys.path.insert(0, '.')
from conn import *
R, S, conn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
X0, Y0, common = CONN[conn]
setup(R, S)
for n in 'ABC': piece(n); iso_to_M(n)
piece(conn); qmodel(conn)
for tag, E in (('q', f'Eq_{conn}'), ('qm', f'Eqm_{conn}')):
    gp(f'RK = ellrank(ellminimalmodel({E}, &chg), 1); PTS_{tag} = ellchangepointinv(RK[4], chg)')
    print(tag, 'rank', gp('RK[1..2]'), flush=True)
gens_ = []
for tag in ('q', 'qm'):
    for j in range(int(gp(f'#PTS_{tag}'))):
        if tag == 'q': gp(f'P0 = PTS_q[{j+1}]*Mod(1, w^2+1)')
        else: gp(f'P0 = [-PTS_qm[{j+1}][1], -ii*PTS_qm[{j+1}][2]]*Mod(1, w^2+1)')
        gens_.append(gp(f'fromq_{conn}(P0)'))
print('K-generators found:', len(gens_), flush=True)
import itertools
combos = [c for c in itertools.product(range(-2, 3), repeat=len(gens_)) if any(c)][:40]
combos.sort(key=lambda c: sum(x*x for x in c))
for c in combos:
    gp('Qk = [0]')
    for ci, g in zip(c, gens_): gp('Qk = elladd(E_%s, Qk, ellmul(E_%s, %s, %d))' % (conn, conn, g, ci))
    if gp('#Qk == 1'): continue
    XX = gp(f'Xof_{conn}(Qk)'); yc = gp(f'yof_{conn}(Qk)')
    if str(gp.type(XX)) == 't_INFINITY': continue
    t0 = time.time()
    gp('alarm(60)')
    try:
        pr, hA, hB = cross(X0, Y0, common, XX, yc)
        print(c, 'B =', round(pr, 4), 'h(psiA) =', round(hA, 2), 'h(psiB) =', round(hB, 2), round(time.time()-t0, 1), 's', flush=True)
    except Exception as e: print(c, 'fail/timeout', str(e)[:60], flush=True)
    gp('alarm(0)')
