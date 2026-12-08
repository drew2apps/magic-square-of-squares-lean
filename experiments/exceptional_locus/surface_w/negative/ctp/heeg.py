# Written with Claude (an AI model). Tier D. Rank-1 quotients without a known generator: Heegner point (PARI
# ellheegner, which presumes analytic rank 1; the point it returns is checked to be on the curve and of infinite
# order, so case (i)/(ii) decided from it is rigorous once rank = 1 is known (ellrank r2 = 1 gives rank <= 1).
import sys, time, json
sys.path.insert(0, '.'); sys.dont_write_bytecode = True
from ctplib import params, curve, pari, kummer, span, primes_of
for item in sys.argv[1:]:
    r, s, w, d = item.split(',')
    P = params(int(r), int(s)); E = curve(P, w)
    t = time.time()
    try:
        Q = pari.ellheegner(E)
    except Exception as ex:
        print(item, 'heegner failed', ex); continue
    ok = bool(pari.ellisoncurve(E, Q)) and not pari.ellorder(E, Q)
    L = list(pari.ellsaturation(E, [Q], 3))
    T = pari.elltors(E)
    I = span([kummer(E, w, P, g) for g in T[2]] + [kummer(E, w, P, g) for g in L])
    c = frozenset(primes_of(int(d)))
    print(item, 'point ok', ok, 'height %.2f' % float(pari.ellheight(E, Q)), 'image', sorted(sorted(x) for x in I),
          'case', 'i' if c in I else 'ii', '%.1fs' % (time.time() - t), flush=True)
