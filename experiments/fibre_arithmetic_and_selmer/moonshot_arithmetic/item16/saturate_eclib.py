# Written by an AI model (ms), not read by a person.
# Round 10, item 3: full saturation of the two Demjanenko-Manin generators with eclib (Cremona's mwrank library, via
# passagemath's sage.libs.eclib.interface).  mwrank_MordellWeil.saturate(max_prime=-1) computes an upper bound for the
# primes at which <G> may fail to be saturated and saturates at all primes up to it; ok = True means saturated at ALL
# primes.  Positive control: start from 2G (and 3G) and check that eclib returns index 2 (3) and recovers G's height.
import re, json
import cypari2
pari = cypari2.Pari()
from sage.libs.eclib.interface import mwrank_EllipticCurve, mwrank_MordellWeil
src = open(__import__('pathlib').Path(__file__).resolve().parents[1] / 'item15' / 'ms_9.m').read()
curves = re.findall(r"EllipticCurve\(\[([0-9,\-]+)\]\); G := E!\[([0-9,\-]+)\]", src)
labels = ['12201 7360', '13348 3795']
for lab, (a, g) in zip(labels, curves):
    ainvs = [int(v) for v in a.split(',')]; xg, yg = [int(v) for v in g.split(',')]
    E = mwrank_EllipticCurve(ainvs)
    for mult, pt in [(1, None), (2, None), (3, None)]:
        EQ = mwrank_MordellWeil(E, verbose=False)
        P = pari.ellmul(pari.ellinit(ainvs), [xg, yg], mult)
        X, Y = P[0], P[1]; z = int(pari.denominator(Y))
        EQ.process([[int(X * z), int(Y * z), z]])
        ok, index, unsat = EQ.saturate(max_prime=-1)
        print(json.dumps(dict(curve=lab, start='%dG' % mult, ok=bool(ok), index=int(index), unsat=str(unsat),
                              basis=str(EQ.points())[:120])), flush=True)
