# Written with Claude (an AI model). Driver: global 8Psi_c at quadratic points of H (2+i), compared with the claimed
# C0 values, and the archimedean part averaged over the complex embeddings of L with the reviewer's own g_oo code.
import cypari2, sys, math
pari = cypari2.Pari(); pari.allocatemem(4*10**9); pari('default(realprecision,50)')
for f in ['r_fibre.gp','r_ginf.gp','r_global.gp']: pari(f'read("./{f}")')
r, s = int(sys.argv[1]), int(sys.argv[2]); Qt = sys.argv[3]; pt = sys.argv[4]
out = pari(f'G0=gtest({r},{s}, {Qt}, {pt})')
res = out[0]; pol3 = out[1]; d = int(out[2])
print('8Psi_1 =', float(res[0]), ' 8Psi_i =', float(res[1]), ' [L:Q] =', d, flush=True)
s1=r*r-s*s; s2=2*r*s; ab=s1*s1-s2*s2; M=s1*s2; ch=s1*s1+s2*s2
pari(f'F=fib({r},{s}); n=F[5]; E=ellinit([0,0,0,4*n^2,0]); kap=[4*({M})^2,4*({M})^2*{ch}]; hG=ellheight(ellinit([0,0,0,-n^2,0]),[{ch}^2/4,{ch}*(({ab})^2-4*({M})^2)/8])/4')
hG = float(pari('hG'))
print('claimed bounds: |8Psi_1| <= 4h(G) =', 4*hG, '  |8Psi_i| <= 4 log(s1+s2) =', 4*math.log(s1+s2))
# archimedean average with own g_oo: embeddings of L
roots = pari(f'polroots({pol3})')
for cc, cname in [(1,'1'),('I','i')]:
    vals = []
    for z in roots:
        tz, Y1z, Y2z, az = [complex(pari(f'subst(lift(G0[4][{k}]), x, {z.real()}+I*({z.imag()}))')) for k in range(1,5)]
        # embedding of i is az (= +-i); g_oo uses c with I = az; if az = -i, conj everything so that i -> I
        if az.imag < 0: tz, Y1z, Y2z = tz.conjugate(), Y1z.conjugate(), Y2z.conjugate()
        sig1 = 1 if abs(Y1z - complex(pari(f'sqrt(({s1}^2-{s2}^2*({tz.real}+I*({tz.imag}))^4)/({ab}))'))) < 1e-20*max(1,abs(Y1z)) else -1
        sig2 = 1 if abs(Y2z - complex(pari(f'sqrt(({s1}^2-{s2}^2/({tz.real}+I*({tz.imag}))^4)/({ab}))'))) < 1e-20*max(1,abs(Y2z)) else -1
        v = float(pari(f'gval(F,E,kap,{tz.real}+I*({tz.imag}),{sig1},{sig2},{cc},1)'))
        vals.append(v)
    avg = sum(vals)/len(vals)
    tot = float(res[0] if cc == 1 else res[1])
    print(f'c={cname}: g_oo at the {len(vals)} embeddings', [round(v,6) for v in vals], ' average', round(avg,6),
          ' => non-arch total = 8Psi - avg =', round(tot-avg,6))
print('log c_h =', math.log(ch), ' log|ab| =', math.log(abs(ab)))
