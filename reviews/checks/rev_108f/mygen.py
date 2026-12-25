# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_108f. INT094 added this line and made the machine paths relative; nothing else changed.
# rev_108f: own check of Theorem 108-f's generator hypothesis E_e0(Q(i)) = Z[i] G_f + E[2] on chosen fibres.
# Steps: (a) PARI ellrank = [1,1]; (b) E(Q) = Z G_Q + E[2]: ellsaturation of [G_Q] at primes <= max(kmax, 60), kmax from the
# BST bound (1/4) log D - (1/2) log 2 (and, separately, from the smallest generator height observed, see bstcheck);
# (c) no element of G_f + E[2] is (1+i)-divisible: H with 2H = (1-i) G_Q (so H in G_f + E[2]); for each T in E[2],
# (1-i)(H + T) not in 2E(Q(i)); (d) elltors over Q(i) = E[2] (order 4).  Written with Claude (an AI model), rev_108f.
import sys, math, json
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
K = pari.nfinit('w^2+1'); w = pari('Mod(w, w^2+1)')
def run(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; ch = N*N
    ab = abs(a*b); D = int(pari.core(ab)); m = math.isqrt(ab//D); assert m*m*D == ab
    E = pari.ellinit([0, 0, 0, -D*D, 0]); GQ = [pari(ch)/m**2, pari(2*N*s1*s2)/m**3]; assert pari.ellisoncurve(E, GQ)
    rk = [int(x) for x in pari.ellrank(E)[:2]]
    hQ = float(pari.ellheight(E, GQ)); lb = 0.25*math.log(D) - 0.5*math.log(2)
    kmax = int(math.sqrt(hQ/lb)) + 1
    sat = pari.ellsaturation(E, [GQ], max(kmax, 60)); idx2 = float(pari.ellheight(E, GQ)/pari.ellheight(E, sat[0]))
    EK = pari.ellinit([0, 0, 0, -D*D, 0], K)
    mI = lambda P: P if len(P) == 1 else [-P[0], w*P[1]]
    add = lambda P, Q: list(pari.elladd(EK, P, Q)); neg = lambda P: list(pari.ellneg(EK, P))
    om = add(GQ, neg(mI(GQ)))                    # (1 - i) G_Q = 2 G_f
    d = pari.ellisdivisible(EK, om, 2)
    H = None
    if d:
        # recover a half: ellisdivisible(E, P, n, &Q) is GP syntax; in cypari2 use ellisdivisible returning Q via flag
        H = list(pari('(E,P)->my(Q); if(ellisdivisible(E,P,2,&Q), Q, 0)')(EK, om))
        assert add(H, H) == om
    Ts = [[0], [0, 0], [D, 0], [-D, 0]]
    divis = []
    for T in Ts:
        Z = add(H, T); P = add(Z, neg(mI(Z)))   # (1 - i)(H + T)
        divis.append(bool(pari.ellisdivisible(EK, P, 2)))
    tors = pari.elltors(EK)
    # sanity: (1+i)H in G_Q + E[2]
    oneI = add(H, mI(H)); dd = add(oneI, neg(GQ)); is2tors = (len(dd) == 1) or (dd[1] == 0)
    return dict(tau=[r, s], D=D, rank=rk, kmax=kmax, index_sq_after_sat60=round(idx2, 9), half_exists=bool(d),
                oneplusi_H_minus_GQ_in_E2=bool(is2tors), H_plus_T_oneplusi_divisible=divis, tors_QI=str(tors[1]))
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        r, s = map(int, arg.split(','))
        print(json.dumps(run(r, s)), flush=True)
