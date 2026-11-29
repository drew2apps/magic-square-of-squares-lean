"""Written by an AI model (z34), not read by a person. hdata(): Lemma H data at pi, extracted verbatim from z34_formal.py."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from z34_gauss import relation_on

def hdata(cf):
    """Lemma H data at pi, from my own derivation; [] if the hypotheses fail."""
    k, l, vec, s = cf['k'], cf['l'], cf['vec'], cf['s']
    RU, cu = relation_on(cf, ('X1', 'X2', 'S2')); RT, ct = relation_on(cf, ('X1', 'X2', 'S1'))
    if any(abs(c) != 1 for c in cu.values()) or abs(ct['S1']) != 1: return []
    al, be2 = vec['S2']; g = k - al; be = vec['S1'][1]; h = l - abs(be)
    # monomials of U: name -> ((a, b), coef) for coef * pi^a pibar^b
    mono = {}
    for n in ('X1', 'X2', 'S2'):
        a_, b_ = vec[n]; c = cu[n] * s[n]
        mono[n] = (((2*(k + a_), 2*(k - a_)), c) if b_ == -l else ((2*(k - a_), 2*(k + a_)), -c))
    assert mono['X1'][0] == (0, 4*k) and mono['X2'][0] == (4*k, 0)
    out = []
    for orient in ('U', 'Ubar'):
        M = {n: ((ab if orient == 'U' else (ab[1], ab[0])), c) for n, (ab, c) in mono.items()}
        if M['S2'][0][0] != 4*k - 2*g: continue           # third monomial must have pi-valuation 4k - 2g
        assert M['S2'][0] == (4*k - 2*g, 2*g)
        Bn = [c for n, (ab, c) in M.items() if ab == (0, 4*k)][0]
        e1 = Bn * [c for n, (ab, c) in M.items() if ab == (4*k, 0)][0]
        e2 = Bn * M['S2'][1]
        sig1 = 'sigmabar' if orient == 'U' else 'sigma'
        ex = {n: (l - vec[n][1] if sig1 == 'sigma' else l + vec[n][1]) for n in ('X1', 'X2', 'S1')}
        tc = {n: ct[n] * s[n] for n in ct}
        c1 = [tc[n] for n in ('X1', 'X2') if ex[n] == 2*l][0]
        c2 = [tc[n] for n in ('X1', 'X2') if ex[n] == 0][0]
        c3 = tc['S1']; m = ex['S1']
        out.append(dict(orient=orient, sig1=sig1, B=Bn, e1=e1, e2=e2, c1=c1, c2=c2, c3=c3, m=m, ex=ex,
                        k0=c1*e1 + c2, k1=c1*e2, g=g, h=h, RU=RU, RT=RT, cu=cu, ct=ct))
    return out

