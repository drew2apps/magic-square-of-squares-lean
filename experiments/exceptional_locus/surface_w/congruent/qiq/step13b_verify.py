# Written with Claude (an AI model). Tier D. Independently verify the explicit points returned by Simon for the kill
# test: on the curve over Q(i) (ellisoncurve) and of infinite order (ellorder = 0); also the E_12 / E_34 points via ellrank.
import sys, json, glob
sys.path.insert(0, '.')
from qiq_lib import *
r, s, p, q = map(int, sys.argv[1:5])
nf = nfK()
recs = [json.loads(l) for f in sorted(glob.glob(f'kt_{r}_{s}_{p}_{q}_w*.jsonl')) for l in open(f)]
for d in recs:
    base = tuple(d['base']); S = tuple(d['S']); c = d['c']
    _, (A, B) = curve_jk(base, S[0], S[1], c)
    E = pari.ellinit([0, A, 0, B, 0], nf)
    good = 0
    for P in (d['pts'] or []):
        Pg = pari(P.replace('y', 'y'))
        Pg = [pari.Mod(pari.lift(x), pari('y^2+1')) if pari.type(x) != 't_INT' else x for x in Pg] if len(Pg) == 2 else Pg
        try:
            on = int(pari.ellisoncurve(E, Pg)); ordr = int(pari.ellorder(E, Pg))
        except Exception as ex:
            on, ordr = 'err', str(ex)[:40]
        if on == 1 and ordr == 0: good += 1
        print(base, S, c, 'point', str(Pg)[:80], 'on curve', on, 'order', ordr)
    print('=>', base, S, c, 'explicit non-torsion points:', good, flush=True)
