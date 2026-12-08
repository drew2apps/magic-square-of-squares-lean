# Written with Claude (an AI model). push4_allclass step 2, supplement 3: one point of H of degree 4 over Q(i)
# (residual quartic of w - p(t), p through the Q(i)-points over t = 0, 1, -1, oo, free coefficient lam = 1),
# lifted to Y_d over a field of degree 16; Psi^(d) for d = e0 and one other class. Tier D.
import cypari2, sys, time
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,50)')
pari('read("killtest.gp")')
r, s, ds = int(sys.argv[1]), int(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')]; LAM = sys.argv[4] if len(sys.argv) > 4 else '1'
s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; M = s1*s2
pari(f'M={M}; ab={ab}; F8=-M^2*x^8+({s1}^4+{s2}^4)*x^4-M^2; nf=nfinit(a^2+1); c4=a*M; c0=a*M; lam={LAM}; '
     f'c2=(ab+ab)/2-c4-c0; c1=(ab-ab)/2-lam; p=c4*x^4+lam*x^3+c2*x^2+c1*x+c0; R=lift(Mod(p^2-F8,a^2+1)); fa=nffactor(nf,R)')
print('factor degrees', pari('vector(#fa~,k,poldegree(fa[k,1]))'), flush=True)
q = pari('my(k=select(k->poldegree(fa[k,1])==4, [1..#fa~])); if(#k, fa[k[1],1], 0)')
if q == 0: print('no quartic factor'); sys.exit()
pari(f'Q4=fa[select(k->poldegree(fa[k,1])==4, [1..#fa~])[1],1]; Q4=Q4/pollead(Q4)')
for d in ds:
    t = time.time()
    try:
        v = pari(f'alarm(400, psid({r},{s},{d},Q4,p))')
        print(f'd={d}: 8Psi_1 = {float(v[0]):+.12f}  8Psi_i = {float(v[1]):+.12f}  [L:Q] = {v[2]}  {time.time()-t:.0f}s', flush=True)
    except BaseException as e:
        print(f'd={d}: failed/timeout {repr(e)[:100]} {time.time()-t:.0f}s', flush=True)
