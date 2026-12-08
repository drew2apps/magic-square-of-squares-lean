# Written with Claude (an AI model). PARI ellheight normalisation vs lim h(x(2^k P))/4^k, and absolute vs relative
# over Q(i); and Chan (2.3) on P_tri = 2Q' (E_D model) for a few fibres.
import cypari2, math
pari = cypari2.Pari(); pari.allocatemem(10**9); pari('default(realprecision,40)')
def hx(x):
    x = pari(x); return math.log(max(abs(int(pari.numerator(x))), abs(int(pari.denominator(x)))))
for (r,s) in [(2,1),(4,1),(8,3),(31,10)]:
    s1=r*r-s*s; s2=2*r*s; ab=s1*s1-s2*s2; M=s1*s2; n=abs(ab*M); c=s1*s1+s2*s2
    D = int(pari.core(n)); m = math.isqrt(n//D)
    ED = pari(f'ellinit([0,0,0,-{D}^2,0])')
    Pt = pari(f'[{c}^2/(4*{m}^2), {c}*(({ab})^2-4*({M})^2)/(8*{m}^3)]'); assert pari.ellisoncurve(ED, Pt)
    h = float(pari.ellheight(ED, Pt))
    seq = [hx(pari.ellmul(ED, Pt, 2**k)[0])/4**k for k in range(0,5)]
    # absolute vs relative over Q(i)
    nf = pari('nfinit(a^2+1)'); EK = pari.ellinit(pari(f'[0,0,0,-{D}^2,0]'), nf)
    hK = float(pari.ellheight(EK, Pt))
    print(f'{r}+{s}i D={D} m={m} ellheight={h:.6f} h(x(2^kP))/4^k={["%.5f"%v for v in seq]} over Q(i)/over Q={hK/h:.6f}'
          f'  Chan(2.3): hhat(Ptri)-h(x(Ptri))={h-2*math.log(c):.5f} in [-1.386,0.462]; hhat(G)=hhat(Ptri)/4={h/4:.5f} >= 0.5log(c/2)={0.5*math.log(c/2):.5f}')
