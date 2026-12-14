# Written with Claude (an AI model). Reviewer's own sampler for g_oo on Y(C). Validates lam by the duplication law,
# fixes the sign of log|F_c| by boundedness near the degenerate pairs, then samples |t| in [1e-3,1e3], 4 sheets,
# plus local maximisation (own Nelder-Mead in log-polar coordinates).
import cypari2, sys, json, math, random
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
pari('default(realprecision, 50)')
pari('read("r_fibre.gp")')
pari('read("r_ginf.gp")')
def setup(r, s):
    pari(f'F=fib({r},{s}); n=F[5]; ch=F[6]; ab=F[3]; M=F[4]; s1=F[1]; s2=F[2]; E=ellinit([0,0,0,4*n^2,0]); kap=[4*M^2,4*M^2*ch]')
    pari('Pt=[ch^2/4, ch*(ab^2-4*M^2)/8]; En=ellinit([0,0,0,-n^2,0]); hG=ellheight(En,Pt)/4')
    return dict(s1=int(pari('s1')), s2=int(pari('s2')), ab=int(pari('ab')), ch=int(pari('ch')), hG=float(pari('hG')))
def g(t, e1, e2, c, sg):
    return float(pari(f'gval(F,E,kap,{t.real}+I*({t.imag}),{e1},{e2},{c},{sg})'))
def validate():
    # duplication law lam(2P) = 4 lam(P) - 2 log|2y|, at random complex points
    errs = []
    for _ in range(5):
        z = complex(random.uniform(0.1,0.9), random.uniform(0.1,0.9))
        e = pari(f'P=ellztopoint(E, {z.real}*E.omega[1]+{z.imag}*E.omega[2]); lam(E,elladd(E,P,P)) - 4*lam(E,P) + 2*log(abs(2*P[2]))')
        errs.append(abs(float(e)))
        e2 = pari(f'lamz(E, ellpointtoz(E,P)+E.omega[1]) - lam(E,P)')
        errs.append(abs(float(e2)))
    return max(errs)
def sign_fix(c):
    # near the degenerate pairs (t -> +-1, +-i), the right sign keeps g bounded
    best = {}
    for sg in (1, -1):
        m = 0
        for t0 in ([1, -1] if c == 1 else [1, -1, 1j, -1j]):
            for d in (1e-6, 1e-9):
                for e1 in (1,-1):
                    for e2 in (1,-1):
                        m = max(m, abs(g(complex(t0)*(1+d*complex(0.6,0.8)), e1, e2, c, sg)))
        best[sg] = m
    return best
def nm_max(f, x0, steps=150, scale=0.3):
    # Nelder-Mead maximisation of f over R^2
    pts = [x0, (x0[0]+scale, x0[1]), (x0[0], x0[1]+scale)]
    vals = [f(p) for p in pts]
    for _ in range(steps):
        order = sorted(range(3), key=lambda k: -vals[k]); pts = [pts[k] for k in order]; vals = [vals[k] for k in order]
        cx = ((pts[0][0]+pts[1][0])/2, (pts[0][1]+pts[1][1])/2)
        xr = (2*cx[0]-pts[2][0], 2*cx[1]-pts[2][1]); fr = f(xr)
        if fr > vals[0]:
            xe = (3*cx[0]-2*pts[2][0], 3*cx[1]-2*pts[2][1]); fe = f(xe)
            pts[2], vals[2] = (xe, fe) if fe > fr else (xr, fr)
        elif fr > vals[1]: pts[2], vals[2] = xr, fr
        else:
            xc = ((cx[0]+pts[2][0])/2, (cx[1]+pts[2][1])/2); fc = f(xc)
            if fc > vals[2]: pts[2], vals[2] = xc, fc
            else:
                pts = [pts[0], ((pts[0][0]+pts[1][0])/2,(pts[0][1]+pts[1][1])/2), ((pts[0][0]+pts[2][0])/2,(pts[0][1]+pts[2][1])/2)]
                vals = [vals[0], f(pts[1]), f(pts[2])]
    k = max(range(3), key=lambda k: vals[k]); return pts[k], vals[k]
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2]); NR = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    info = setup(r, s); random.seed(r*1000+s)
    info['dup_err'] = validate()
    res = {'info': info}
    for c in (1, 'I'):
        sf = sign_fix(c); sg = min(sf, key=sf.get)
        samples = []
        for j in range(NR):
            rho = 10**(-3 + 6*(j+0.5)/NR)
            for k in range(NR):
                th = 2*math.pi*(k+0.37)/NR
                t = rho*complex(math.cos(th), math.sin(th))
                for e1 in (1,-1):
                    for e2 in (1,-1):
                        try: v = g(t, e1, e2, c, sg)
                        except Exception: continue
                        samples.append((abs(v), v, math.log10(rho), th, e1, e2))
        samples.sort(reverse=True)
        # local maximisation from the 6 best
        opt = []
        for (_, v, lr, th, e1, e2) in samples[:6]:
            def f(p, e1=e1, e2=e2):
                t = 10**p[0]*complex(math.cos(p[1]), math.sin(p[1]))
                try: return abs(g(t, e1, e2, c, sg))
                except Exception: return -1
            p, val = nm_max(f, (lr, th))
            opt.append((val, p[0], p[1], e1, e2))
        opt.sort(reverse=True)
        claim = abs(4*info['hG'] - 2*math.log(info['ch'])) if c == 1 else 2*math.log((info['s1']+info['s2'])/abs(info['s1']-info['s2']))
        res[str(c)] = dict(sign=sg, sign_test=sf, n=len(samples), grid_max=samples[0][:4], opt_max=opt[0], claimed_sup=claim)
        print(r, s, 'c=', c, 'sign', sg, 'signtest', {k: round(v,3) for k,v in sf.items()}, 'grid max', round(samples[0][0],6),
              'opt max', round(opt[0][0],6), 'at log10|t|,arg', round(opt[0][1],4), round(opt[0][2],4), 'claimed', round(claim,6), flush=True)
    json.dump(res, open(f'ginf_{r}_{s}.json','w'), indent=1, default=str)
    print(info)
