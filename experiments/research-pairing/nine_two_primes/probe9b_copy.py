# Written by an AI model, not read by a person. Conductor's feasibility probe (run 14), tier D, exact (sympy).
# Nine squares with centre root e = p^k q^l (two primes = 1 mod 4).  Signed deviations x = s_x e^2 sin(t_x),
# t_x = alpha_x*theta + beta_x*phi; z = e^{i theta} = (pi/pibar)^2, w = e^{i phi} = (sigma/sigmabar)^2.
# c = a + b, d = a - b.  Step U on the four triples leaves supports {(k,l),(k,-l),(k,beta),(alpha,+-l)}.
# For each support / assignment / sign class: G = gcd(P1, P2); factors of G on torsion cosets are discarded
# (z^a w^b is never a root of unity there); a factor not of that kind is reported as CURVE.  Then the resultant
# of P1/G, P2/G in w; a solution needs a root z0 = xi/xibar in Q(i), i.e. a factor z^2 - c z + 1 (|c| < 2, c with
# denominator > 1) or a linear factor with root not in {0, 1, -1}.  Reported as CAND.
import itertools, sys, sympy as sp
z, w = sp.symbols('z w')
def T(v, K, L):
    a, b = v
    return z**(K+a)*w**(L+b) - z**(K-a)*w**(L-b)
def torsion_factor(F):
    P = sp.Poly(F, z, w); mons = P.monoms()
    if len(mons) == 1: return True
    e0 = mons[0]; d = [(m[0]-e0[0], m[1]-e0[1]) for m in mons[1:]]
    if any(d[0][0]*x[1] - d[0][1]*x[0] for x in d): return False   # support not on a line
    # univariate in a monomial: check every root is a root of unity via cyclotomicity of a 1-variable restriction
    g = sp.gcd(d[0][0], d[0][1]); a1, b1 = d[0][0]//g, d[0][1]//g
    t = sp.Symbol('t'); coeffs = {}
    for m, c in zip(mons, P.coeffs()):
        n = (m[0]-e0[0])//a1 if a1 else (m[1]-e0[1])//b1
        coeffs[n] = coeffs.get(n, 0) + c
    lo = min(coeffs); f = sum(c*t**(n-lo) for n, c in coeffs.items())
    for fac, _ in sp.factor_list(f)[1]:
        if sp.degree(fac, t) == 0: continue
        if not sp.Poly(fac, t).is_cyclotomic: return False
    return True
def run(kmax, lmax, kmin=1, lmin=1):
    st = dict(cases=0, gcd1=0, torsion=0, curve=0, cand=0)
    for k in range(kmin, kmax+1):
        for l in range(lmin, lmax+1):
            X1, X2 = (k, l), (k, -l)
            S1s = [(k, b) for b in range(-l+1, l)]
            S2s = [(a, l) for a in range(0, k)] + [(a, -l) for a in range(1, k)]
            for S1 in S1s:
                for S2 in S2s:
                    for perm in itertools.permutations([X1, X2, S1, S2]):
                        va, vb, vc, vd = perm
                        for sb, sc, sd in itertools.product((1, -1), repeat=3):
                            st['cases'] += 1
                            P1 = sp.expand(sc*T(vc,k,l) - T(va,k,l) - sb*T(vb,k,l))
                            P2 = sp.expand(sd*T(vd,k,l) - T(va,k,l) + sb*T(vb,k,l))
                            G = sp.gcd(P1, P2)
                            if sp.Poly(G, z, w).total_degree() > 0:
                                bad = [F for F, _ in sp.factor_list(G)[1] if not torsion_factor(F)]
                                if bad:
                                    st['curve'] += 1; print('CURVE', k, l, perm, (sb, sc, sd), bad, flush=True); continue
                                st['torsion'] += 1
                                P1 = sp.quo(P1, G); P2 = sp.quo(P2, G)
                            else: st['gcd1'] += 1
                            R = sp.resultant(P1, P2, w)
                            if R == 0: print('ZERO?', k, l, perm); continue
                            for F, _ in sp.factor_list(R)[1]:
                                Pz = sp.Poly(F, z); dg = Pz.degree()
                                if dg == 1:
                                    r = -Pz.coeff_monomial(1)/Pz.coeff_monomial(z)
                                    if r not in (0, 1, -1): st['cand'] += 1; print('CAND1', k, l, perm, (sb,sc,sd), F, flush=True)
                                elif dg == 2 and Pz.coeff_monomial(1) == Pz.coeff_monomial(z**2):
                                    c = -sp.Rational(Pz.coeff_monomial(z), Pz.coeff_monomial(z**2))
                                    if abs(c) < 2 and sp.denom(c) > 1:
                                        st['cand'] += 1; print('CAND2', k, l, perm, (sb,sc,sd), F, 'den', sp.factorint(sp.denom(c)), flush=True)
            print('# k, l =', k, l, st, flush=True)
    return st
if __name__ == '__main__':
    a = [int(x) for x in sys.argv[1:]]
    print(run(*a))
