# Written by an AI model (ms), not read by a person.
# Round 10, item 3: robustness of the two closures to errors in the (floating-point) height bounds.  The enumeration of
# DM1 is linear in the bound: a_max = floor((B_lo + B_up + C)/hhat(G)).  Here the enumeration is pushed to a = A_EXT
# (exact rational arithmetic, PARI), far beyond a_max = 31 / 34 (Sage) and 53 / 54 (census): if no new rational t appears,
# the conclusion survives any error in the height bounds up to the factor A_EXT / a_max.
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
A_EXT = int(sys.argv[1]) if len(sys.argv) > 1 else 150
rows = {(12201, 7360): ([0, -8696976402693666349180776, 0, -582323876588038275889770300450967419543380322662208,
                         300184951834770972629568943829115598904450683294790814678008829196002972672512],
                        [66957049165693760616816008, 722764503001784541801308912720833116736]),
        (13348, 3795): ([0, 108140219988614930387685336, 0, 6178040705843279612326884202423081626454290930724032,
                         186462091029305080938275618982961696819922425874491764055519092500138117001728],
                        [57129906953154964729437512, 1038665472331621762952298146619139007168])}
for (m, n), (a, G) in rows.items():
    E = pari.ellinit(a); c3 = G[0]
    tors = pari.elltors(E)
    T = [pari('[0]')] + [g for g in tors[2]]
    found = set(); P = pari('[0]')
    for k in range(0, A_EXT + 1):
        for Tp in T:
            Q = pari.elladd(E, P, Tp)
            if len(Q) == 2:
                w = Q[0] / c3
                if pari.issquare(w):
                    nu, de = int(pari.numerator(w)), int(pari.denominator(w))
                    import math; found.add('%d/%d' % (math.isqrt(nu), math.isqrt(de)))
        P = pari.elladd(E, P, G)
    print((m, n), "a <= %d, torsion %d: |t| with X/c3 = t^2 a rational square:" % (A_EXT, len(T)), sorted(found), flush=True)
