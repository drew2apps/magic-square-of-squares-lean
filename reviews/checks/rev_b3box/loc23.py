# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# loc23: Kodaira type and Tamagawa number at 2 and 3 of M4a^{+-ab} over Q, by (r, s) classes; for an odd-torsion argument.
import cypari2, collections; from math import gcd
gp = cypari2.Pari()
gp('P16(r,s) = r^16-72*r^14*s^2+124*r^12*s^4-888*r^10*s^6+1926*r^8*s^8-888*r^6*s^10+124*r^4*s^12-72*r^2*s^14+s^16')
gp('R16(r,s) = r^16+120*r^14*s^2+508*r^12*s^4-1080*r^10*s^6+1158*r^8*s^8-1080*r^6*s^10+508*r^4*s^12+120*r^2*s^14+s^16')
C = {2: collections.Counter(), 3: collections.Counter()}
for R in range(2, 81):
    for S in range(1, R):
        if gcd(R, S) != 1 or (R - S) % 2 == 0: continue
        gp(f'a = {R}^2+2*{R}*{S}-{S}^2; b = {R}^2-2*{R}*{S}-{S}^2; MA = -108*P16({R},{S})*(a*b)^2; MB = 432*(a*b)^5*R16({R},{S})')
        for sg in (1, -1):
            E = gp(f'ellinit([0,0,0,MA,{sg}*MB])')
            for p in (2, 3):
                lr = gp.elllocalred(E, p)
                key = (int(lr[1]), int(lr[3]), 'v2(rs)=%d' % min(4, (gp.valuation(R*S, 2))) if p == 2 else 'r%%3,s%%3=%d,%d' % (R % 3, S % 3))
                C[p][key] += 1
for p in (2, 3):
    print('p =', p, '(kodaira code, c_p, class): count')
    for k, v in sorted(C[p].items(), key=lambda x: str(x[0])): print('   ', k, v)
