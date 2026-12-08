# Written with Claude (an AI model). High-precision version: global 8Psi_c at a quadratic point of H, archimedean
# average with the reviewer's g_oo evaluated at the exact complex embeddings (realprecision 80), and lindep of the
# non-archimedean remainder against log 2, log 3, log 5, log 7, ... (the bad primes of the fibre).
import cypari2, sys, math
pari = cypari2.Pari(); pari.allocatemem(14*10**8); pari('default(realprecision,80)')
for f in ['r_fibre.gp','r_ginf.gp','r_global.gp']: pari(f'read("../../../../../../reviews/checks/r3c/{f}")')
r, s = int(sys.argv[1]), int(sys.argv[2]); Qt = sys.argv[3]; pt = sys.argv[4]
s1=r*r-s*s; s2=2*r*s; ab=s1*s1-s2*s2; M=s1*s2; ch=s1*s1+s2*s2
pari(f'G0=gtest({r},{s}, {Qt}, {pt}); F=fib({r},{s}); n=F[5]; E=ellinit([0,0,0,4*n^2,0]); kap=[4*({M})^2,4*({M})^2*{ch}]')
pari(f'hG=ellheight(ellinit([0,0,0,-n^2,0]),[{ch}^2/4,{ch}*(({ab})^2-4*({M})^2)/8])/4')
pari('read("../../../../../../reviews/checks/r3c/r_global2.gp")')

bad = sorted(set(abs(int(p)) for p in pari(f'factor(2*{s1}*{s2}*{ab}*{ch})[,1]')) - {1})
print('bad primes', bad, ' 4h(G) =', float(pari('4*hG')), ' 4log(s1+s2) =', 4*math.log(s1+s2), ' 2log c_h =', 2*math.log(ch), ' 2log|ab| =', 2*math.log(abs(ab)))
for cc, nm in [(1,'1'),('I','i')]:
    tot = pari(f'G0[1][{1 if cc==1 else 2}]'); avg = pari(f'gavg({cc})')
    rem = tot - avg
    vec = pari('[' + ','.join([str(rem)] + [f'log({p})' for p in bad]) + ']')
    ld = pari.lindep(vec)
    print(f'c={nm}: 8Psi = {float(tot):.12f}  avg g_oo = {float(avg):.12f}  non-arch = {float(rem):.12f}  lindep [rem, log p..] = {ld}')
