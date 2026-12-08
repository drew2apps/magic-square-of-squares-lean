# Written with Claude (an AI model). Tier D.
# Per-fibre context for the rank-two degenerate class: Z[i]-basis of S(Q(i))/tors (2-power saturation of
# Z[i]Q1 + Z[i]Q2 by (1+i)-division), coordinates in Q(i)^2 w.r.t. (Q1, Q2), g (G = g.Q + T), C0* estimate.
# Release 0.9.2 (R092): the context of a rank-2 fibre (generators, heights, the matrix M). Supports the LEDGER row
# "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, math
sys.path.insert(0, '.')
from r2core import *
from step1_struct import fibre_struct

I_ = P('I')

def gauss(c):  # python complex-ish pair -> PARI t_COMPLEX/t_INT
    return P(c[0]) + P(c[1])*I_

def apply_coeff(S, pt, c):
    """[c] pt for c a Gaussian integer given as PARI number."""
    a = int(P.real(c)); b = int(P.imag(c))
    return gmul(S, pt, a, b)

def saturate(S, Q, T):
    """Return basis points Rb[0..1], coordinate matrix Cm (columns = coords of Rb_j in Q(i)^2 w.r.t. Q)."""
    Rb = [Q[0], Q[1]]
    Cm = [[P(1), P(0)], [P(0), P(1)]]   # Cm[j] = coords of Rb[j]
    changed = True; steps = []
    while changed:
        changed = False
        for eps in [(1, 0), (0, 1), (1, 1)]:
            X0 = [0]
            for j in range(2):
                if eps[j]: X0 = add(S, X0, Rb[j])
            for t in T:
                X = add(S, X0, t)
                Y = add(S, X, neg(S, iS(X)))
                d = P.ellisdivisible(S, Y, 2)
                if d:
                    Rnew = nfify(d[1]) if isinstance(d, list) or (hasattr(d, '__len__') and len(d) == 2) else None
                    # PARI returns 1/0 for ellisdivisible(E,P,n) unless a variable is given; recompute with the 3-arg form
                    Z = P('0')
                    ok = P.ellisdivisible(S, Y, 2)
                    break
            else:
                continue
            # find R' with 2R' = Y via the 4-argument form (gp only): use ellisdivisible(E,P,n,&Q) through gp string
            P('Sglob = %s;' % str(S[:5]))
            Rp = P('my(E=ellinit(Sglob, nfinit(w^2+1)), Q); if(ellisdivisible(E, %s, 2, &Q), Q, 0)' % str(Y))
            Rp = nfify(Rp)
            newc = [sum((Cm[j][k]*eps[j] for j in range(2)), P(0))/(1 + I_) for k in range(2)]
            # replace the basis vector j with eps[j] = 1 (largest index) by Rp
            jr = 1 if eps[1] else 0
            Rb[jr] = Rp; Cm[jr] = newc
            steps.append(dict(eps=eps, T=str(t)))
            changed = True
            break
    return Rb, Cm, steps

def context(r, s, verbose=False):
    out, ctx = fibre_struct(r, s, verbose=verbose)
    if 'M' not in out: return out, None
    S, Q, T = ctx['S'], ctx['Q'], ctx['T']
    Rb, Cm, steps = saturate(S, Q, T)
    B = ctx['B']
    hG = out['hG']; ch = B['s1']**2 + B['s2']**2
    delta = 4*hG - 2*math.log(ch)
    C01 = hG/2 + max(0.0, -delta)/4
    C0i = 0.5*math.log(B['s1'] + B['s2'])
    C0s = math.sqrt(C01**2 + C0i**2)
    out.update(dict(sat_steps=steps, Cm=[[str(c) for c in col] for col in Cm], C01=C01, C0i=C0i, C0star=C0s,
                    C0star_over_hG=C0s/hG))
    ctx.update(dict(Rb=Rb, Cm=Cm))
    return out, ctx

if __name__ == '__main__':
    for a in sys.argv[1:]:
        r, s = map(int, a.split(','))
        out, ctx = context(r, s)
        print(json.dumps({k: out[k] for k in out if k not in ('basis', 'one_plus_i_extra')}), flush=True)
