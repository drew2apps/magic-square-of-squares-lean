# Written with Claude (an AI model). Reviewer A (rev010). INDEPENDENT evaluator of g_oo^(c) (not using push3/push4 code).
# Curve over C: s1 = 1, s2 = R (R = s2/s1), D: v^2 = 1 - R^2 t^4, base point O = (1, vO).
# Abel-Jacobi via MY OWN quartic->Weierstrass map with base (X, V) = (0, 1): X = sqrt(R) t, V = v, V^2 = 1 - X^4,
#   phi(X, V) = (2(V+1)/X^2, 4(V+1)/X^3) on E_W: Y^2 = X^3 + 4X (checked symbolically in __main__), then PARI ellpointtoz.
# Neron function (PARI normalisation, up to a constant): lam(z) = -2 log|sigma(z)| + Re(z eta(z)), eta R-linear.
# g = sum_tau chi lam(Q_tau) + log|F_c|, Q_tau = R1^tau + c R2^tau, F_1 = (w-P)/(w+P), F_i = (w - ab t^2)/(w + ab t^2),
# w = v1 v2 t^2, P = (ch^2 t^2 - 2 M^2 (1 + t^4))/ab, M = R, ab = 1 - R^2, ch = 1 + R^2. All in PARI at 40 digits.
import sys, math
import cypari2
pari = cypari2.Pari()
pari.set_real_precision(40)
pari('E=ellinit([0,0,0,4,0]); [W1,W2]=E.omega; [ETA1,ETA2]=elleta(E); DET=imag(conj(W1)*W2);')
assert abs(abs(complex(pari('W1*ETA2 - W2*ETA1'))) - 2*math.pi) < 1e-12
pari('ptoz(X,V) = if(abs(X)<1e-35, if(abs(V-1)<1e-6, 0, ellpointtoz(E,[0,0])), ellpointtoz(E,[2*(V+1)/X^2, 4*(V+1)/X^3]))')
pari('lam(z) = my(a=imag(conj(z)*W2)/DET, b=imag(conj(W1)*z)/DET, zr); a-=round(a); b-=round(b); zr=a*W1+b*W2; -2*log(abs(ellsigma(E,zr))) + real(zr*(a*ETA1+b*ETA2))')
pari('redz(d) = my(a=imag(conj(d)*W2)/DET, b=imag(conj(W1)*d)/DET); [a-round(a), b-round(b)]')
# g(t): returns [g1, gi]
pari('''ginit(R, sO) = my(sq=sqrt(R), vO=sO*sqrt(1-R^2), zO, zk1, zk2, t=0.3+0.2*I, v); zO=ptoz(sq,vO);
  zk1 = ptoz(0,1) + ptoz(0,-1) - 2*zO; v=sqrt(1-R^2*t^4); zk2 = ptoz(sq*t, v) + ptoz(sq*t, -v) - 2*zO;
  if(normlp(redz(zk1-zk2)) > 1e-20, error("kappa mismatch"));
  [R, sq, zO, zk1]''')
pari('''gev(Gd, t) = my(R=Gd[1], sq=Gd[2], zO=Gd[3], zk=Gd[4], v1, v2, z1, z2, w, ab=1-R^2, ch=1+R^2, M=R, res=vector(2), cc, q, s, P, K, Ef, lF);
  v1 = sqrt(1-R^2*t^4); v2 = sqrt(1-R^2/t^4);
  z1 = ptoz(sq*t, v1) - zO; z2 = ptoz(sq/t, v2) - zO; w = v1*v2*t^2;
  for(k=1,2, cc = if(k==1,1,I);
    s = lam(z1+cc*z2) - lam(z1+cc*(zk-z2)) - lam((zk-z1)+cc*z2) + lam((zk-z1)+cc*(zk-z2));
    if(k==1, P=(ch^2*t^2-2*M^2*(1+t^4))/ab; K=-(M*ch/ab)^2; Ef=(t^2-1)^4, P=ab*t^2; K=-M^2; Ef=(t^4-1)^2);
    if(abs(w-P) < abs(w+P), lF = log(abs(K)) + log(abs(Ef)) - 2*log(abs(w+P)), lF = 2*log(abs(w-P)) - log(abs(K)) - log(abs(Ef)));
    res[k] = s + lF);
  res''')


# g on H: given (t, w_n) with w_n^2 = (1 - R^2 t^4)(t^4 - R^2) (w_n = w/s1^2), and c in {1, I, -I}
pari('''gevw(Gd, t, wn, c) = my(R=Gd[1], sq=Gd[2], zO=Gd[3], zk=Gd[4], v1, v2, z1, z2, ab=1-R^2, ch=1+R^2, M=R, s, P, K, Ef, lF);
  v1 = sqrt(1-R^2*t^4); v2 = wn/(v1*t^2);
  if(abs(v2^2 - (1-R^2/t^4)) > 1e-25*(1+abs(v2)^2), error("w not on H"));
  z1 = ptoz(sq*t, v1) - zO; z2 = ptoz(sq/t, v2) - zO;
  s = lam(z1+c*z2) - lam(z1+c*(zk-z2)) - lam((zk-z1)+c*z2) + lam((zk-z1)+c*(zk-z2));
  if(c==1, P=(ch^2*t^2-2*M^2*(1+t^4))/ab; K=-(M*ch/ab)^2; Ef=(t^2-1)^4, P=ab*t^2; K=-M^2; Ef=(t^4-1)^2);
  if(abs(wn-P) < abs(wn+P), lF = log(abs(K)) + log(abs(Ef)) - 2*log(abs(wn+P)), lF = 2*log(abs(wn-P)) - log(abs(K)) - log(abs(Ef)));
  s + lF''')

class G:
    def __init__(self, R, sO=+1):
        self.R = R
        from fractions import Fraction
        fr = Fraction(R).limit_denominator(10**15) if not isinstance(R, str) else Fraction(R)
        self.Gd = pari('ginit')(pari(f'{fr.numerator}/{fr.denominator}'), sO)
    def g(self, t):
        t = complex(t)
        r = pari('gev')(self.Gd, pari(f'({t.real!r}) + ({t.imag!r})*I'))
        return {'1': float(r[0]), 'i': float(r[1])}

if __name__ == '__main__':
    import sympy as sp
    X, V = sp.symbols('X V')
    xw = 2*(V + 1)/X**2; yw = 4*(V + 1)/X**3
    print('map check (should be 0):', sp.expand(sp.expand((yw**2 - xw**3 - 4*xw)*X**6).subs(X**4, 1 - V**2)))
    for sO in (+1, -1):
        Gf = G(0.75, sO)
        print('rho=3/4 sO', sO, 'near t=1:', Gf.g(1 + 1e-5j), 'near t=-1:', Gf.g(-1 + 1e-5), 'near t=i:', Gf.g(1j + 1e-5),
              't=1e-6:', Gf.g(1e-6), 't=0.5+0.1i', Gf.g(0.5+0.1j))
    print('expected 2+i: |g1(+-1)| = 0.208077, |gi(0)| = 2 log 7 =', 2*math.log(7))
