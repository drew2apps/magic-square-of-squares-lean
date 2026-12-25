# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S4(i): index of the degenerate image in M4a^{+-}(Q) on fibres where the twist has proved rank 1 (wildA's sel data),
# via ellsaturation; and a Heegner-point comparison where the conductor is small. Written with Claude (an AI model). Tier D.
import sys, json, pickle, math, time, signal
import sympy as sp
sys.path.insert(0, 'inputs')
from cf46 import curves, pari
r_, s_ = sp.symbols('r s')
st3 = pickle.load(open('s2_m4a_stage3.pkl', 'rb'))
fx = {k: (sp.lambdify((r_, s_), n, 'math'), sp.Poly(n, r_, s_), sp.Poly(dn, r_, s_)) for k, (n, dn) in st3.items()}
def ev(P, R, S): return sum(int(c) * R**i * S**j for (i, j), c in P.terms())
class TO(Exception): pass
def h(a, b): raise TO()
signal.signal(signal.SIGALRM, h)
rows = [json.loads(l) for l in open('inputs/sel_r40.jsonl')]
res = []; t0 = time.time()
for d in rows:
    if time.time() - t0 > float(sys.argv[1]): break
    R, S = d['r'], d['s']; o = d['o']
    C = curves(R, S)
    for key, nm in (((('M4a', 1)), 'plus'), ((('M4a', -1)), 'minus')):
        tag = 'M4a+' if key[1] == 1 else 'M4a-'
        if not (o[tag]['lo'] == o[tag]['hi'] == 1): continue
        E = C[key]; _, Pn, Pd = fx[nm]
        x = pari(ev(Pn, R, S)) / pari(ev(Pd, R, S))
        if nm == 'minus': pass   # already the x-coordinate on M4a^{-ab}
        ys = pari.ellordinate(E, x)
        if len(ys) == 0: res.append((R, S, tag, 'NOT ON CURVE')); continue
        P = [x, ys[0]]
        signal.alarm(60)
        try:
            sat = pari.ellsaturation(E, [P], 200)
            hP = pari.ellheight(E, P); hS = pari.ellheight(E, sat[0])
            idx = int(round(float((hP / hS) ** 0.5)))
            res.append((R, S, tag, idx))
        except TO: res.append((R, S, tag, 'timeout'))
        finally: signal.alarm(0)
from collections import Counter
print('fibres scanned', len(set((a, b) for a, b, *_ in res)), 'index counts:', Counter(x[3] for x in res))
print([x for x in res if x[3] not in (1,)][:30])
