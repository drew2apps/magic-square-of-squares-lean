# Written with Claude (an AI model). push4_harden B: quantitative check of the skeleton of Theorem 3 (edge length v log p,
# vertex values +-2 v log p, retraction). For the informative cubic point (t in K = Q(i)(t), [K:Q] = 6, w = p(t)) the
# predicted average of g_p over the 12 embeddings of L is (1/6) sum_P e_P f_P sgn_P max(0, 2v - 2a_P) log p, where
# a_P = v_P(t^4 - mu0^{+-2}) / e_P (depth into the annulus A_k), sgn_P = +1 if w/(s1^2 - s2^2 t^4) = +1 (resp. +i for
# p | ab) mod P (component C+), -1 if = -1 (resp. -i). Compared with the lindep values of global2.py.
import cypari2, sys, re
pari = cypari2.Pari(); pari.allocatemem(8*10**8)
def run(r, s, logf):
    line = [l for l in open(logf) if 'Qt=' in l][0]
    Qt = line.split('Qt=')[1].split('|')[0].strip(); pt = line.split('p=')[1].split('|')[0].strip()
    s1 = r*r - s*s; s2 = 2*r*s; ab = s1*s1 - s2*s2; ch = s1*s1 + s2*s2
    pari(f'Ql = lift({Qt}); R = rnfequation(nfinit(a^2+1), Ql, 1); pol = subst(R[1], x, y); Kc = nfinit(pol); if(type(Kc)=="t_VEC" && #Kc==2 && type(Kc[2])=="t_POLMOD", K = Kc[1]; cc = lift(Kc[2]), K = Kc; cc = y)')
    pari('cv(E) = Mod(subst(lift(E), y, cc), K.pol)')
    pari('aK = cv(Mod(subst(lift(R[2]), x, y), pol))')
    pari('tK = cv(Mod(y, pol) - R[3]*Mod(subst(lift(R[2]), x, y), pol))')
    pari('ev(P, av, xv) = sum(k=0, poldegree(P,x), subst(polcoef(P,k,x), a, av)*xv^k)')
    assert pari('aK^2 + 1') == 0
    assert pari('ev(Ql, aK, tK)') == 0, 'root'
    pari(f'wK = ev(lift({pt}), aK, tK); D1 = {s1}^2 - {s2}^2*tK^4')
    out = {}
    for (c, N, mu2) in (('1', ch, f'{s1}^2/{s2}^2'), ('i', abs(ab), f'{s1}^2/{s2}^2')):
        for p in [int(q) for q in pari(f'factor({N})[,1]')]:
            v = int(pari(f'valuation({N},{p})'))
            tot = 0; detail = []
            for P in pari(f'idealprimedec(K,{p})'):
                e = int(P[2]); f = int(P[3])
                pari.setvar if False else None
                pari(f'P0 = idealprimedec(K,{p})[{len(detail)+1}]')
                a1 = pari(f'nfeltval(K, lift(tK^4 - {mu2}), P0)'); a2 = pari(f'nfeltval(K, lift(tK^4 - 1/({mu2})), P0)')
                aP = max(int(a1), int(a2))/e
                ratio = pari('lift(wK/D1)')
                target = 1 if c == '1' else pari('lift(aK)')
                vp = int(pari(f'nfeltval(K, {ratio} - ({target}), P0)')); vm = int(pari(f'nfeltval(K, {ratio} + ({target}), P0)'))
                sgn = 1 if vp > 0 else (-1 if vm > 0 else 0)
                val = max(0, 2*v - 2*min(aP, v))
                if val and sgn == 0: sgn = None
                tot += e*f*(sgn or 0)*val
                detail.append((e, f, aP, sgn))
            out[(c, p)] = (tot/6, v, detail)
    return out
for (r, s, f) in [(8, 3, 'cubic_8_3.log'), (16, 1, 'cubic_16_1.log'), (4, 3, 'cubic_4_3.log')]:
    res = run(r, s, f)
    print(f'{r}+{s}i:')
    for k, (val, v, det) in res.items():
        print(f'   c={k[0]} p={k[1]} v={v}: predicted avg g_p = {val} log {k[1]}   primes (e, f, depth a, sheet sign): {det}')
    for l in open(f):
        if l.startswith('c='): print('   global2:', l.strip()[:150])
