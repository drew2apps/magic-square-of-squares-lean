# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# torsQ: torsion of M4a^{+-ab}(Q) on all primitive tau with r <= RMAX (closed forms from qt_box/rankstones).
import cypari2, sys, collections; from math import gcd
gp = cypari2.Pari(); RMAX = int(sys.argv[1]); c = collections.Counter(); bad = []
gp('P16(r,s) = r^16-72*r^14*s^2+124*r^12*s^4-888*r^10*s^6+1926*r^8*s^8-888*r^6*s^10+124*r^4*s^12-72*r^2*s^14+s^16')
gp('R16(r,s) = r^16+120*r^14*s^2+508*r^12*s^4-1080*r^10*s^6+1158*r^8*s^8-1080*r^6*s^10+508*r^4*s^12+120*r^2*s^14+s^16')
for R in range(2, RMAX + 1):
    for S in range(1, R):
        if gcd(R, S) != 1 or (R - S) % 2 == 0: continue
        gp(f'a = {R}^2+2*{R}*{S}-{S}^2; b = {R}^2-2*{R}*{S}-{S}^2; MA = -108*P16({R},{S})*(a*b)^2; MB = 432*(a*b)^5*R16({R},{S})')
        for sg in (1, -1):
            o = int(gp(f'elltors(ellinit([0,0,0,MA,{sg}*MB]))[1]'))
            c[o] += 1
            if o != 2: bad.append((R, S, sg, o))
print('r <=', RMAX, 'torsion orders over Q (both twists):', dict(c), 'exceptions:', bad[:10])
