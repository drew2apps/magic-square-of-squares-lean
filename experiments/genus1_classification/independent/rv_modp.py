"""Written by an AI model (REV25-A), not read by a person.

REV25-A's own computation of the upper-bound side of Lemma LC / Lemma GL on one integer line y = c1 x + c0:
the minors M_0, M_1, M_2 of rv_lower.py reduced modulo p as polynomials in (x, u), the bivariate resultants
R_0j = Res_u(M_0, M_j) by flint's nmod_mpoly.resultant (a different algorithm from g1e's evaluation / interpolation),
the homogeneous gcd degree D_p of R_01^h, R_02^h (formal x-degree 33086), and the multiplicity of the gcd at each
special point (mod p) and at infinity; the rest of the gcd (non-special part) must have degree 0.

Formal degree: flint's resultant uses the actual u-degree over F_p[x]; the script checks that the u^71 coefficient
of each reduced minor is non-zero, so the actual degree is the formal degree 71 and Res_u = Res^(71,71).

Usage: python3 rv_modp.py TENSORFILE c1 c0 [p]
"""
import sys
import time
from fractions import Fraction as Fr

from flint import nmod_mpoly_ctx, nmod_poly, fmpz

sys.path.insert(0, __import__('os').path.dirname(__file__))
import rv_lower as RL   # noqa: E402

XF = 2 * 71 * 233       # 33086


def to_nmod(M, ctx, p):
    terms = {}
    for m, poly in M.items():
        for a, c in enumerate(poly.coeffs()):
            if c != 0:
                assert c.q == 1
                terms[(a, m)] = int(c.p) % p
    return ctx.from_dict({k: v for k, v in terms.items() if v})


def main():
    T = RL.load(sys.argv[1])
    c1, c0 = int(sys.argv[2]), int(sys.argv[3])
    p = int(sys.argv[4]) if len(sys.argv) > 4 else 67108763
    t0 = time.time()
    Ms = RL.minors(T, RL.Line(c1, c0))
    ctx = nmod_mpoly_ctx.get(('x', 'u'), modulus=p)
    P = [to_nmod(M, ctx, p) for M in Ms]
    for j, M in enumerate(Ms):
        top = M.get(71)
        assert top is not None and any(int(c.p) % p for c in top.coeffs()), 'u-degree drops mod p'
    print('minors mod p: %.1f s' % (time.time() - t0), flush=True)
    R = []
    for j in (1, 2):
        r = P[0].resultant(P[j], 'u')
        d = r.to_dict()
        assert all(k[1] == 0 for k in d)
        coeffs = [0] * (max(k[0] for k in d) + 1)
        for k, v in d.items():
            coeffs[k[0]] = int(v)
        R.append(nmod_poly(coeffs, p))
        print('R_0%d: degree %d (%.1f s)' % (j, R[-1].degree(), time.time() - t0), flush=True)
    G = R[0].gcd(R[1])
    zinf = min(XF - R[0].degree(), XF - R[1].degree())
    Dp = G.degree() + zinf
    print('affine gcd degree %d, z-power %d, homogeneous gcd degree D_p = %d' % (G.degree(), zinf, Dp))
    # multiplicities at the special points
    lay = RL.special_layout(Fr(c1), Fr(c0))
    rest = G
    tot = 0
    for name, s, _ in lay:
        sp = (s.numerator * pow(s.denominator, -1, p)) % p
        lin = nmod_poly([(-sp) % p, 1], p)
        mu = 0
        while True:
            q, r = divmod(rest, lin)
            if r != 0:
                break
            rest, mu = q, mu + 1
        tot += mu
        print('  %-12s s = %-12s multiplicity %d' % (name, s, mu))
    print('  %-12s multiplicity %d' % ('inf', zinf))
    tot += zinf
    print('sum of special multiplicities %d; non-special part of the gcd: degree %d' % (tot, rest.degree()))
    print('VERDICT_UPPER: D_p = %d, non-special degree %d, time %.1f s' % (Dp, rest.degree(), time.time() - t0))


if __name__ == '__main__':
    main()
