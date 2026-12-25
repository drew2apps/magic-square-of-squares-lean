# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# sgn: is the class of Psi_AD = B_AD - B_BC (A+D connector, genus 3) torsion?  The involutions g = (X -> -X) and
# g' = (X -> 1/X) of the arrangement act on Psi_AD by -e e' (computed signs) and on C_AD: y^2 = F8(X)/F8(1) by
# (X, y) -> (-X, lam y), (1/X, lam' y / X^4). With s = (sign on Psi_AD-part) as derived in the report, the class can
# survive only in one elliptic factor of Jac(C_AD) unless (s, s') = (-1, -1), in which case it is torsion.
# Written with Claude (an AI model), agent B3BOX, 23 Dec 2026. Tier D (exact PARI over Q(i)).
import sys
sys.path.insert(0, '.')
from b3lib import *
def psi_at(n, X, y):
    """centred image 2 phi_n((X, y)) - P_n on M (j_n), for a K-point (X, y) of C_n."""
    if X == 1:
        ph = gp('[0]') if y == 1 else gp(f'P_{n}')
    else:
        ph = gp(f'fwd_{n}({X} - 1, {y})')
    return gp(f'toM_{n}(ellsub(E_{n}, ellmul(E_{n}, {ph}, 2), P_{n}))')
def sign_of(P, Q):
    if gp(f'{P} == {Q}'): return 1
    if gp(f'{P} == ellneg(MKg, {Q})'): return -1
    return 0
def run(R, S):
    setup(R, S)
    for n in 'ABCD': piece(n); assert iso_to_M(n)
    g1 = lambda n: gp(f'prod(j=1,4, Lv({PIECES[n]}[j], 1))')
    sq = lambda z: gp('Mod(nfroots(KK, x^2 - lift(%s))[1], w^2+1)' % z)
    mu = sq(gp(f'{g1("B")}/{g1("A")}')); mup = sq(gp(f'{g1("D")}/{g1("C")}'))
    nu = sq(gp(f'{g1("C")}/{g1("A")}')); nup = sq(gp(f'{g1("D")}/{g1("B")}'))
    # g: C_B -> C_A (X,y) -> (-X, mu y); C_C -> C_D (X,y) -> (-X, y/mup)
    e1 = sign_of(psi_at('A', -1, mu), psi_at('B', 1, 1)); e2 = sign_of(psi_at('D', -1, gp(f'1/{mup}')), psi_at('C', 1, 1))
    lam = gp(f'{mu}/{mup}')
    # g': C_C -> C_A (X,y) -> (1/X, nu y/X^2); C_B -> C_D (X,y) -> (1/X, y/(nup X^2)); at X = 1
    e1p = sign_of(psi_at('A', 1, nu), psi_at('C', 1, 1)); e2p = sign_of(psi_at('D', 1, gp(f'1/{nup}')), psi_at('B', 1, 1))
    lamp = gp(f'{nu}/{nup}')
    lam = int(gp(f'lift({lam})')); lamp = int(gp(f'lift({lamp})'))
    s = e1 * e2 * lam; sp = e1p * e2p * lamp
    # real structure at the degenerate real point x0 = (X = 1; y = 1, 1, 1, 1): psi_D = eA conj(psi_A), psi_C = eB conj(psi_B)
    cj = lambda P: gp('[subst(lift(%s[1]), w, -w), subst(lift(%s[2]), w, -w)]*Mod(1, w^2+1)' % (P, P))
    eA = sign_of(psi_at('D', 1, 1), cj(psi_at('A', 1, 1))); eB = sign_of(psi_at('C', 1, 1), cj(psi_at('B', 1, 1)))
    return dict(r=R, s=S, e=(e1, e2, lam), ep=(e1p, e2p, lamp), sign=(s, sp), eAB=(eA, eB))
if __name__ == '__main__':
    from math import gcd
    fs = [(R, S) for R in range(2, 30) for S in range(1, R) if gcd(R, S) == 1 and (R - S) % 2][:int(sys.argv[1])]
    from collections import Counter
    c = Counter()
    for R, S in fs:
        o = run(R, S); c[(o['sign'], o['eAB'])] += 1
        if len(c) > 1 or R < 6: print(o, flush=True)
    print('sign pattern counts (s, s\'):', dict(c))
