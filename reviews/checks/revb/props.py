# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Internal consistency of my pairing: symmetric, <a,a> = 1, torsion images pair trivially,
# local terms point-independent; and the same tests for wrong assignments (should fail).
import sys, random, time, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import *
seed = int(sys.argv[1]); count = int(sys.argv[2]); mmax = int(sys.argv[3])
rng = random.Random(seed)
assigns = {'right': (0, 1, 2), 'swap12': (1, 0, 2), 'cyc': (1, 2, 0)}
stats = {k: {'pairs': 0, 'asym': 0, 'diag': 0, 'tors': 0, 'incons': 0} for k in assigns}
done = 0
while done < count:
    m = rng.randrange(3, mmax); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1: continue
    th = Eprime(m, n)
    try:
        sel, S = selmer2(th, rng)
    except RuntimeError as e:
        print('selmer fail', m, n, e); continue
    if len(sel) < 3 or len(sel) > 6: continue
    done += 1
    tors = []
    for i in range(3):
        full = [ (th[i]-th[0])*(th[i]-th[2]) if 0 == i else th[i]-th[0],
                 (th[i]-th[0])*(th[i]-th[2]) if False else 0, 0]
    # torsion images
    tors = []
    for i in range(3):
        comp = []
        for j in range(3):
            if j == i:
                o = [k for k in range(3) if k != i]
                comp.append(sqf((th[i]-th[o[0]])*(th[i]-th[o[1]])))
            else:
                comp.append(sqf(th[i]-th[j]))
        tors.append(tuple(comp))
    for name, asg in assigns.items():
        st = stats[name]
        M = {}
        for i, a in enumerate(sel):
            for j, bcl in enumerate(sel):
                val, info = pairing(th, a, bcl, rng, assign=asg)
                if val is None:
                    print('fail', m, n, a, bcl, info); continue
                M[(i, j)] = val
                st['pairs'] += 1
                if not info['consistent']: st['incons'] += 1
        for i in range(len(sel)):
            if M.get((i, i)) == -1: st['diag'] += 1
            for j in range(i+1, len(sel)):
                if (i, j) in M and (j, i) in M and M[(i, j)] != M[(j, i)]: st['asym'] += 1
        for t in tors:
            if t == (1, 1, 1): continue
            for bcl in sel[:3]:
                val, info = pairing(th, t, bcl, rng, assign=asg)
                if val == -1: st['tors'] += 1
    print(m, n, 'dimSel', len(sel), {k: dict(v) for k, v in stats.items()}, flush=True)
print('FINAL', stats)
