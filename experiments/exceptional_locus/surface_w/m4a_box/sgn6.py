# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# sgn6: M6 genus-1 quadruple A' = {1,2,3,3b}, B' = {1,2,4,4b} (X -> -X), C'' = {1b,2b,4,4b} (X -> 1/X),
# D'' = {1b,2b,3,3b} (X -> -1/X; the real-structure partner of A'). Signs deciding whether the product term
# Psi6 = B_{A'C''} + B_{B'D''} (genus-3 connector) is bounded: Psi6 o g' = Psi6 automatically, so its class lies in
# E_{1/X}; it is torsion iff s = e1 e2 lam = +1 for g = (X -> -X). Also: K-isomorphism of the pieces to M6^{+-2ab},
# 2-divisibility of the degenerate image over K. Written with Claude (an AI model), agent B3BOX. Tier D.
import sys; sys.path.insert(0, '.')
from b3lib import *
PIECES.update({'A6': [1, 2, 5, 7], 'B6': [1, 2, 6, 8], 'C6': [3, 4, 6, 8], 'D6': [3, 4, 5, 7]})
def setup6(R, S, sg):
    setup(R, S)
    C = curves(R, S); Ep = C[('M6', sg)]; Em = C[('M6', -sg)]
    gp(f'MA = {Ep[3]}; MB = {Ep[4]}; MQ = ellinit([0,0,0,MA,MB]); MQm = ellinit([0,0,0,MA,-MB]); MK = ellinit([0,0,0,MA,MB], KK)')
    gp('MKg = ellinit([0,0,0,MA,MB]*Mod(1,w^2+1))')
def psi_gen(n, X, y):
    ph = gp('[0]') if (X == 1 and str(y) == '1') else gp(f'fwd_{n}({X} - 1, {y})')
    return gp(f'toM_{n}(ellsub(E_{n}, ellmul(E_{n}, {ph}, 2), P_{n}))')
def sign_of(P, Q):
    if gp(f'{P} == {Q}'): return 1
    if gp(f'{P} == ellneg(MKg, {Q})'): return -1
    return 0
def run(R, S):
    out = dict(r=R, s=S)
    for sg in (1, -1):
        setup6(R, S, sg)
        ok = True
        for n in ('A6', 'B6', 'C6', 'D6'):
            piece(n)
            try: ok = ok and iso_to_M(n)
            except AssertionError: ok = False
        if ok: break
    out['model_sign'] = sg if ok else None
    if not ok: return out
    g1 = lambda n: gp(f'prod(j=1,4, Lv({PIECES[n]}[j], 1))')
    m2 = gp(f'-{g1("B6")}/{g1("A6")}'); m2p = gp(f'-{g1("D6")}/{g1("C6")}')
    lam2 = gp(f'{m2}*{m2p}'); out['lam2'] = str(lam2)
    if issq(m2): gp(f'mu6 = Mod(nfroots(KK, x^2 - lift({m2}))[1], w^2+1)')
    else: gp(f'mu6 = Mod(zz, zz^2 - lift({m2}))')
    out['mu_in_K'] = issq(m2)
    e1 = sign_of(psi_gen('A6', -1, gp('mu6')), psi_gen('B6', 1, 1))
    e2 = sign_of(psi_gen('C6', -1, gp('1/mu6')), psi_gen('D6', 1, 1))
    out['e1e2'] = (e1, e2); out['sgn'] = e1 * e2
    # degenerate image 2-divisible over K?  (P on the model, Weierstrass image)
    gp('PM6 = toM_A6(P_A6)')
    out['P_half'] = bool(gp('ellisdivisible(MK, lift(PM6), 2)'))
    return out
if __name__ == '__main__':
    from math import gcd
    fs = [(R, S) for R in range(2, 16) for S in range(1, R) if gcd(R, S) == 1 and (R - S) % 2][:int(sys.argv[1])]
    for R, S in fs: print(run(R, S), flush=True)
