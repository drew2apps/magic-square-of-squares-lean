# Written with Claude (an AI model). Reviewer A (rev010). Containment test of push3_certify's / push4_harden's BALL
# enclosures (their eval_cf on boxes, imported read-only) against MY independent evaluator (my_ginf.py) at random points.
# usage: python3 -I contain_test.py fibre r s N   |   python3 -I contain_test.py rho lo hi N
import sys, math, random, cmath, json
sys.dont_write_bytecode = True
sys.path.insert(0, '<workspace>/r010_dummy')
sys.path.insert(0, '.')
from my_ginf import G
sys.path.insert(1, '../../../experiments/exceptional_locus/surface_w/degenerate_dm/certify')
sys.path.insert(1, '../../../experiments/exceptional_locus/surface_w/degenerate_dm/harden/rho')
from cert import Fib, Fail, acb, arb
mode = sys.argv[1]; N = int(sys.argv[4]); rnd = random.Random(12345)
if mode == 'fibre':
    r, s = int(sys.argv[2]), int(sys.argv[3]); F = Fib(r, s); s1, s2 = r*r - s*s, 2*r*s
    R = s2/s1; lo = hi = None
    Gs = {None: G(f'{s2}/{s1}')}
    rhob = math.sqrt(min(s1, s2)/max(s1, s2)); aT = 1 if s1 < s2 else 2; aS = 1 if s2 < s1 else 2
    bsT = [acb(arb(min(s1, s2))/arb(max(s1, s2))).sqrt()*u for u in (acb(1), acb(0, 1), acb(-1), acb(0, -1))]
    bsS = bsT
else:
    from rho2 import FibRho2
    lo, hi = float(sys.argv[2]), float(sys.argv[3]); F = FibRho2(lo, hi)
    rhob = math.sqrt(hi); aT, aS = 2, 1
    bsT = [acb(F.rho.sqrt())*u for u in (acb(1), acb(0, 1), acb(-1), acb(0, -1))]; bsS = bsT
    Gs = {}
delta = 1 - rhob; rhoB = min(delta/3, 0.25*rhob)

def mine(t, rho):
    if mode == 'fibre': return Gs[None].g(t)
    key = round(rho, 12)
    if key not in Gs: Gs[key] = G(repr(rho) if False else rho)
    return Gs[key].g(t)

def rand_box():
    k = rnd.random(); h = rnd.choice([1/32, 1/128, 1/512, 1/2048])
    base = rnd.choice(['T', 'S'])
    if k < 0.45:
        while True:
            pc = complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1))
            if abs(pc) < 1: break
        return (base, None), pc, h
    if k < 0.75:   # near t0 = +-1, +-i
        t0 = rnd.choice([1, -1, 1j, -1j]); d = rnd.uniform(0.02, 0.3)*min(1, 3*delta/0.3 + 0.01); a = rnd.uniform(0, 2*math.pi)
        pc = t0 + d*cmath.exp(1j*a)
        if abs(pc) > 1: pc = pc/abs(pc)**2
        return (base, None), pc, h
    # branch chart
    k2 = rnd.randrange(4); b = (bsT if base == 'T' else bsS)[k2]; a = aT if base == 'T' else aS
    rs = math.sqrt(rhoB)
    sc = complex(rnd.uniform(-rs, rs), rnd.uniform(-rs, rs))*0.7
    return (base, (a, b)), sc, min(h, rs/8)

n = miss = fails = 0; worst_rel = 0; npow = [0, 0]
recs = []
while n < N:
    chart, pc, h = rand_box()
    try:
        e = F.eval_cf(chart, pc, h)
    except Fail:
        fails += 1; continue
    base, br = chart
    for j in range(2):
        q = complex(pc.real + h*rnd.uniform(-1, 1), pc.imag + h*rnd.uniform(-1, 1))
        rho = rnd.uniform(lo, hi) if mode == 'rho' else None
        if br is None: p = q
        else:
            bt = complex(float(br[1].real.mid()), float(br[1].imag.mid()))
            if mode == 'rho':
                bt = bt/abs(bt)*math.sqrt(rho)
            p = bt + q*q
        t = p if base == 'T' else 1/p
        if abs(t) < 1e-12 or abs(t) > 1e12: continue
        v = mine(t, rho)
        for c in e:
            n += 1
            ball = e[c]; x = v[c]
            ok = ball.overlaps(arb(x, 1e-12)) or ball.overlaps(arb(-x, 1e-12))
            if not ok:
                miss += 1; print('MISS', chart if br is None else (base, br[0]), pc, h, t, rho, c, ball, x, flush=True)
            recs.append((c, float(ball.mid()), float(ball.rad()), x))
        # power check: my value at a point shifted OUTSIDE the box by 3h (must usually miss if the ball is tight)
        if br is None:
            q2 = q + 3*h*(1 if j == 0 else 1j)
            t2 = q2 if base == 'T' else 1/q2
            if 1e-6 < abs(t2) < 1e6 and (abs(q2) <= 1 or True):
                v2 = mine(t2, rho)
                for c in e:
                    npow[0] += 1
                    if not (e[c].overlaps(arb(v2[c], 1e-12)) or e[c].overlaps(arb(-v2[c], 1e-12))): npow[1] += 1
import statistics
rads = [r[2] for r in recs]
print(mode, sys.argv[2:4], 'checks', n, 'misses', miss, 'box fails', fails,
      '| ball radius median %.3g, 90%% %.3g, max %.3g' % (statistics.median(rads), sorted(rads)[int(0.9*len(rads))], max(rads)),
      '| power: shifted-point values outside the ball', npow[1], 'of', npow[0], flush=True)
