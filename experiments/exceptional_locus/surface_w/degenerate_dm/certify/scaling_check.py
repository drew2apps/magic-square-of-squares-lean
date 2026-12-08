# Written with Claude (an AI model). Tier D. Numerical check of the scaling invariance g_oo(t; s1, s2) = g_oo(t; l s1, l s2)
# (the reduction of task 4 to the single parameter rho = s2/s1): build the fibre data directly from (s1, s2).
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import fibre, cert
orig_build = fibre.build
def build_s(s1, s2):
    # same as fibre.build but with (s1, s2) given directly
    def b(r, s):
        return None
    import cypari2
    P = fibre.P; W = fibre.W; nf = fibre.nf
    ab = s1*s1 - s2*s2
    e0 = int(P.core(abs(ab))); k = int(math.isqrt(abs(ab)//e0)); assert k*k*e0 == abs(ab)
    eps = 1 if ab > 0 else -1
    ap = -e0*s2*s2; B_, C, D = 4*ap, 6*ap, 4*ap
    q = P(e0*k) if eps == 1 else e0*k*W
    a1 = P(D)/q; a2 = C - P(D)**2/(4*q**2); a3 = 2*q*B_; a4 = -4*q**2*ap; a6 = a2*a4
    EW = P.ellinit([a1, a2, a3, a4, a6], nf)
    b2 = a1**2 + 4*a2; rr = -b2/12; ss = -a1/2; tt = -(a3 + rr*a1)/2
    chg = [1, rr, ss, tt]; S = P.ellchangecurve(EW, chg)
    kap = P.ellchangepoint([-a2, a1*a2 - a3], chg)
    return dict(s1=s1, s2=s2, ab=ab, e0=e0, k=k, eps=eps, q=q, C=C, D=D, a=[a1, a2, a3, a4, a6], chg=chg,
                A=S[3], kap=kap, EW=EW, S=S)
res = []
for (s1, s2), lam in [((3, 4), 2), ((3, 4), 3), ((119, 120), 2), ((15, 8), 2)]:
    vals = []
    for scale in (1, lam):
        cert.build = lambda r, s, a=s1*scale, b=s2*scale: build_s(a, b)
        F = cert.Fib(0, 0)
        assert F.s1 == s1*scale and F.s2 == s2*scale, (F.s1, F.s2)
        row = []
        for t in [0.31 + 0.22j, -0.6 + 0.45j, 0.05 - 0.9j]:
            v = F.eval_box(('T', None), t, 0.0)
            row.append((abs(float(v['1'].mid())), abs(float(v['i'].mid()))))
        vals.append(row)
    d = max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(*vals))
    print(f'(s1,s2) = ({s1},{s2}) vs x{lam} (A = {F.A.str(5)}): max difference of |g^(1)|, |g^(i)| at 3 points = {d:.2e}', flush=True)
