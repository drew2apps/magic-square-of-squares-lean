# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Exact box over Q(i)(t) for a "Theorem 108-M4a" (s = 1, r = t): R = m G+ + n G-' + T, |m|, |n| <= KB, T in E[2](K).
# For each R and each of the two T-roots, X(R) in Q(i)(t); report whether N(X) = 1 identically, and otherwise the
# rational roots t of the numerator of N(X) - 1 (a non-degenerate candidate needs a rational t > 1).
# Written with Claude (an AI model), agent RANKSTONES, 23 Dec 2026. Tier D (exact PARI arithmetic).
import sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(3*10**9)
pari('Kw = nfinit(w^2+1)')          # creates w before t: polmods in w over Q(t) are legal
pari('t')
KB = int(sys.argv[1]); t0 = time.time()
gp = pari
gp("ii = Mod(w, w^2+1); r = t; s = 1; a = r^2+2*r*s-s^2; b = r^2-2*r*s-s^2; s1 = r^2-s^2; s2 = 2*r*s; NN = r^2+s^2")
gp("P16 = r^16-72*r^14*s^2+124*r^12*s^4-888*r^10*s^6+1926*r^8*s^8-888*r^6*s^10+124*r^4*s^12-72*r^2*s^14+s^16")
gp("R16 = r^16+120*r^14*s^2+508*r^12*s^4-1080*r^10*s^6+1158*r^8*s^8-1080*r^6*s^10+508*r^4*s^12+120*r^2*s^14+s^16")
gp("A = -108*P16*(a*b)^2; B = 432*(a*b)^2*R16*(a*b)^3")
gp("E = ellinit([0,0,0,A,B])")
gp("Gp = [24*(r^4+s^4)*(a*b)^2, 108*(r^2-s^2)*NN^4*(a*b)^2]")
gp("Gm = [-12*(a*b)^2*(r^4+6*r^2*s^2+s^4), ii*216*r*s*NN^4*(a*b)^2]")   # G-' = image of G- in E(K)
assert gp("ellisoncurve(E, Gp)") and gp("ellisoncurve(E, Gm)")
gp("e0 = -12*(a*b)^3; e1 = 6*r^12+72*ii*r^11*s-108*r^10*s^2-360*ii*r^9*s^3+666*r^8*s^4-432*ii*r^7*s^5-1512*r^6*s^6+432*ii*r^5*s^7+666*r^4*s^8+360*ii*r^3*s^9-108*r^2*s^10-72*ii*r*s^11+6*s^12; e2 = -e0-e1")
gp("TT = [[0], [e0, 0], [e1, 0], [e2, 0]]")
assert all(gp(f"ellisoncurve(E, TT[{k}])") for k in (2, 3, 4))
# the piece: L-forms (alpha + beta X), h(T) = T^4 g(1 + 1/T), cubic in Z
gp("LF = [[s1, s2], [s1, -s2], [s2, s1], [-s2, s1], [(1+ii)*(-ii*b), (1+ii)*a], [(1-ii)*(ii*a), (1-ii)*b], [(1+ii)*(-ii*a), (1+ii)*b], [(1-ii)*(ii*b), (1-ii)*a]]")
gp("hT = prod(j=1, 4, my(k = [1,2,5,6][j]); ((LF[k][1]+LF[k][2])*x + LF[k][2])/(LF[k][1]+LF[k][2]))")
gp("c1 = polcoef(hT, 3, x); c2 = polcoef(hT, 2, x); c3 = polcoef(hT, 1, x); c4 = polcoef(hT, 0, x)")
gp("Fz = (c3 - c1*y)^2 - 4*(c2 - c1^2/4 - 2*y)*(c4 - y^2); a2 = polcoef(Fz, 2, y)/4")
assert gp("polcoef(Fz, 3, y)") == -8
gp("mu = 6*(r + ii)^2*a*b")
gp("conjK(z) = subst(lift(z), w, -w)")
gp("""Xof(R, sg) = my(u, Wv, Zv, Aq, Bq, d); if(#R == 1, return(1)); u = R[1]/mu^2 - a2/3; Wv = R[2]/mu^3; Zv = -u/2;
      Aq = c2 - c1^2/4 - 2*Zv; Bq = c3 - c1*Zv; if(Aq == 0, return(1)); d = sg*Wv - Bq; if(d == 0, return(0)); 1 + 2*Aq/d""")
print('setup', round(time.time()-t0, 1), 's', flush=True)
ident = []; cand = []; cnt = 0
for m in range(-KB, KB + 1):
    gp(f"Am = ellmul(E, Gp, {m})")
    for n in range(-KB, KB + 1):
        gp(f"Bn = elladd(E, Am, ellmul(E, Gm, {n}))")
        for k in range(1, 5):
            gp(f"Rr = elladd(E, Bn, TT[{k}])")
            for sg in (1, -1):
                gp(f"XX = Xof(Rr, {sg})")
                if gp("XX == 0"): continue
                gp("nm = lift(Mod(lift(XX) * conjK(XX), w^2+1)) - 1")
                gp("nm = numerator(simplify(nm)); if(variables(nm) != [] && variables(nm) != [t], error(\"w left\"))")
                cnt += 1
                if gp("nm == 0"):
                    ident.append((m, n, k - 1, sg, str(gp("lift(XX)"))[:12])); continue
                roots = gp("nfroots(, nm)")
                rr = [str(x) for x in roots]
                if rr: cand.append((m, n, k - 1, sg, rr))
    print('m =', m, 'done', round(time.time()-t0, 1), 's', flush=True)
print('cases', cnt, '| N(X) = 1 identically:', ident)
print('rational roots t of N(X) - 1 (by case):', cand)
