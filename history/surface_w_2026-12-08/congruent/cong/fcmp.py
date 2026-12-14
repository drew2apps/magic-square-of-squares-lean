# Written with Claude (an AI model). Tier D. push3_cong: F_sigma vs round 2's E12(sigma), E34(sigma): j-invariants and a_p of the twists by +-1, +-2 (not isogenous); ellrank timing of F^(+-g).
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(10**9)
def curve(e1, e2): # y^2 = x(x - e1)(x - e2)
    return pari.ellinit([0, -(e1 + e2), 0, e1*e2, 0])
for (pp, qq) in [(2,1), (5,2), (468,379), (552,91)]:
    t1, t2 = pp*pp-qq*qq, 2*pp*qq; a, b = t1+t2, t1-t2; A, B, C = t1*t1-t2*t2, 2*t1*t2, t1*t1+t2*t2
    F = curve(b*b, -a*a); E12 = curve(-A*A, -C*C); E34 = curve(B*B, -A*A)
    print((pp,qq), 'j(F)', F[12] == E12[12], F[12] == E34[12], 'cond F', pari.ellglobalred(F)[0] if pp < 10 else '', 'isogenous to E12/E34 (ellisisom over Q of twists)?')
    for tw in [1, -1, 2, -2]:
        Ft = curve(tw*b*b, -tw*a*a)
        same12 = all(pari.ellap(Ft, P) == pari.ellap(E12, P) for P in [101, 103, 107, 109, 113, 127, 131, 137, 139, 149] if (a*b*A*B*C) % P)
        same34 = all(pari.ellap(Ft, P) == pari.ellap(E34, P) for P in [101, 103, 107, 109, 113, 127, 131, 137, 139, 149] if (a*b*A*B*C) % P)
        print('   twist', tw, 'a_p = E12:', same12, ' a_p = E34:', same34)
t = time.time()
g = 17; pp, qq = 468, 379; t1, t2 = pp*pp-qq*qq, 2*pp*qq; a, b = t1+t2, t1-t2
for gg in [g, -g]:
    E = pari.ellinit([0, gg*(a*a - b*b), 0, -gg*gg*a*a*b*b, 0])
    print('F^(%d) at sigma=468+379i ellrank' % gg, pari.ellrank(E)[:3], 'tors', pari.elltors(E)[1], round(time.time()-t, 2))
