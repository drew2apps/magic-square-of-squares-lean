# Written with Claude (an AI model). Sign of 4h(G) - 2 log c_h = hhat(P_tri) - h(x(P_tri)) (= the claimed c = 1
# archimedean sup up to sign) over all primitive tau with r <= RMAX, any rank. If negative, C0(1) = h(G)/2 fails as an
# equality and the bound becomes (4 log c_h - 4h(G))/8.
import cypari2, math, sys
pari = cypari2.Pari(); pari.allocatemem(10**9)
RMAX = int(sys.argv[1]); neg = []; cnt = 0; mn = (9, None); ratio_max = (0, None)
for r in range(2, RMAX+1):
    for s in range(1, r):
        if (r-s) % 2 == 0 or math.gcd(r,s) != 1: continue
        s1=r*r-s*s; s2=2*r*s; ab=s1*s1-s2*s2; M=s1*s2; n=abs(ab*M); ch=s1*s1+s2*s2
        E = pari(f'ellinit([0,0,0,-{n}^2,0])'); Pt = pari(f'[{ch}^2/4, {ch}*(({ab})^2-4*({M})^2)/8]')
        hP = float(pari.ellheight(E, Pt)); hG = hP/4
        dlt = hP - 2*math.log(ch); cnt += 1
        if dlt < mn[0]: mn = (dlt, (r,s))
        C1 = (abs(dlt) + 2*math.log(ch))/8; Ci = 0.5*math.log(s1+s2); rat = math.sqrt(C1**2 + Ci**2)/hG
        if rat > ratio_max[0]: ratio_max = (rat, (r,s))
        if dlt < 0: neg.append(((r,s), round(dlt,4), round(C1/hG,4)))
print('tau scanned', cnt, ' min(4h(G) - 2 log c_h) =', mn, ' #negative =', len(neg))
print('first negatives:', neg[:15])
print('max over scan of [sqrt(C1^2+Ci^2)/h(G)] with C1 = (|4h-2log c_h| + 2 log c_h)/8, Ci = log(s1+s2)/2:', ratio_max)
