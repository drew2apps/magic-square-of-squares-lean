# Written with Claude (an AI model). Tier D. (a) PARI's ellheight normalisation; (b) h(G) vs the Bremner-Silverman-
# Tzanakis bound h(P) >= (1/4) log D - (1/2) log 2 for E_D: y^2 = x^3 - D^2 x, D squarefree, with h = lim h(x(nP))/n^2.
import cypari2, json, math
P = cypari2.Pari(); P.allocatemem(10**9)
E = P.ellinit([0, 0, 1, -1, 0]); pt = [0, 0]
hP = float(P.ellheight(E, pt))
# naive: h(x(nP))/n^2 for n = 2^k
Q = pt; vals = []
for k in range(1, 9):
    Q = P.elladd(E, Q, Q)
    x = Q[0]; hx = math.log(max(abs(int(P.numerator(x))), abs(int(P.denominator(x)))))
    vals.append(hx / 4**k)
print('37a: PARI ellheight =', hP, ' lim h(x(2^k P))/4^k ->', vals[-3:])
rows = json.load(open('step1_r40.json'))
out = []
for r in rows:
    D = r['core_n']; En = P.ellinit([0, 0, 0, -D*D, 0])
    # generator of E_D(Q): transport not needed; compute rank-1 generator directly
    R = P.ellrank(En, 1); G = P.ellsaturation(En, [R[3][0]], 200)[0]
    h = float(P.ellheight(En, G))
    bst = 0.25*math.log(D) - 0.5*math.log(2)
    out.append((r['tau'], D, h, bst, h/bst))
mn = min(out, key=lambda z: z[4])
print('fibres', len(out), 'min ratio h_PARI(G)/BST =', round(mn[4], 3), 'at', mn[0], 'max', round(max(z[4] for z in out), 3))
print('h_PARI(G)/log D: min %.3f max %.3f' % (min(z[2]/math.log(z[1]) for z in out), max(z[2]/math.log(z[1]) for z in out)))
json.dump(out, open('check_bst.json', 'w'))
