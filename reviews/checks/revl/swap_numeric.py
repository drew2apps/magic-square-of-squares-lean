# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REV-L (own code): partner swap on many classes. For odd-odd m:n (both odd, coprime) and R:S = ((m+n)/2, (m-n)/2):
#  (1) E08(R:S) == ELU(m:n) and E08(m:n) == ELU(R:S) over Q (ellisisom, exact);
#  (2) E'(R:S) isogenous to E''(m:n), and E'(m:n) to E''(R:S): a curve of ellisomat(E''(.)) is Q-isomorphic to E'(.)
#      (ellisomat lists the Q-isogeny class with degrees; exact);
#  (3) controls: E'(m:n) vs E''(m:n) (expected not isogenous in general).
#  (4) for a few classes: hyperellcharpoly of y^2 = L U F4 (m,n) mod p equals (T^2 - a_p T + p)^2 with a_p of E''(m:n).
# Curves from the repository definitions (G1Full.lean); X = t^2 for the even sextics.
import sys, random, math, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
pari('F0(m,n)=m^2+n^2*t^2'); pari('F8(m,n)=n^2+m^2*t^2'); pari('F4(m,n)=(m^2+n^2)*(t^2+1)/2')
pari('LL(m,n)=F4(m,n)-2*m*n*t'); pari('UU(m,n)=F4(m,n)+2*m*n*t')
pari('ev(f)=substpol(f,t^2,X)')
pari('jac(q)=ellinit(ellfromeqn(y^2-q))')
pari('Ep(m,n)=jac(ev(F0(m,n)*F8(m,n)*F4(m,n)))')          # E' : y^2 = F0 F8 F4 in X = t^2
pari('Epp(m,n)=jac(ev(LL(m,n)*UU(m,n)*F4(m,n)))')         # E'': y^2 = L U F4 in X = t^2
pari('E08(m,n)=jac(subst(F0(m,n)*F8(m,n),t,X))')          # Jacobian of y^2 = F0 F8 (quartic in t)
pari('ELU(m,n)=jac(subst(LL(m,n)*UU(m,n),t,X))')
def iso(E, F): return pari.ellisisom(E, F) != 0
def isog(E, F):
    """exact: is F Q-isomorphic to a curve Q-isogenous to E? returns degree or None"""
    L = pari.ellisomat(E)
    curves, M = L[0], L[1]
    for i in range(len(curves)):
        Ci = pari.ellinit(curves[i][0])
        if iso(Ci, F): return int(M[0, i])
    return None
seed = int(sys.argv[1]); count = int(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed); rows = []
f = open(out, 'w')
done = 0
while done < count:
    m = rng.randrange(5, 4000) | 1; n = rng.randrange(1, m) | 1
    if math.gcd(m, n) != 1 or m == n: continue
    R, S = (m + n)//2, (m - n)//2
    if math.isqrt((m*m + n*n)//2)**2 == (m*m + n*n)//2: continue
    c = {}
    for tag, (a, b) in (('odd', (m, n)), ('op', (R, S))):
        for nm in ('Ep', 'Epp', 'E08', 'ELU'):
            c[tag + nm] = pari('%s(%d,%d)' % (nm, a, b))
    r = {'m': m, 'n': n, 'R': R, 'S': S,
         'E08op~ELUodd': iso(c['opE08'], c['oddELU']), 'E08odd~ELUop': iso(c['oddE08'], c['opELU']),
         'deg(Epp_odd->Ep_op)': isog(c['oddEpp'], c['opEp']), 'deg(Epp_op->Ep_odd)': isog(c['opEpp'], c['oddEp']),
         'ctrl deg(Ep_odd->Epp_odd)': isog(c['oddEp'], c['oddEpp'])}
    if done < 6:
        # (4) genus-2 L-polynomial check at small good primes
        ok = []
        fpol = pari('subst(LL(%d,%d)*UU(%d,%d)*F4(%d,%d),t,x)' % (m, n, m, n, m, n))
        disc = abs(int(pari.poldisc(fpol * 4)))
        for p in [int(q) for q in pari.primes(40)][3:]:
            if disc % p == 0: continue
            cp = pari.hyperellcharpoly(pari.Mod(1, p) * fpol)
            ap = int(pari.ellap(c['oddEpp'], p))
            X_ = pari('x'); ok.append(bool(cp == (X_**2 - ap*X_ + p)**2))
        r['charpoly_square'] = (sum(ok), len(ok))
    f.write(json.dumps(r) + '\n'); f.flush(); done += 1
    print(r, flush=True)
