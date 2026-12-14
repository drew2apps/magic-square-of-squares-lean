# Written with Claude (an AI model). Tier D. Unit part of the level-2 local image at an odd prime l != p, on V^(T),
# T = (p,1,1,1) exact, by enumerating F_l-points of V with e = 1 in Lucas coordinates:
#   z1^2 = 1+s_d, z9^2 = 1-s_d, z3^2 = 1+s_e, z7^2 = 1-s_e, z8^2 = 1+s_a, z2^2 = 1-s_a, z6^2 = 1+s_b, z4^2 = 1-s_b,
#   s_a = s_d + s_e, s_b = s_d - s_e  (rows 1+s_d, 1-s_a, 1+s_e / 1-s_b, 1, 1+s_b / 1-s_e, 1+s_a, 1-s_d: all 8 sums 3).
# A point with all eight values 1 +- s_k nonzero is smooth (etale over the (s_d, s_e)-plane) and lifts by Hensel to an
# l-adic point with unit roots and the same reductions. Classes c_k = 2 + x + y and u_k (lev2.py conventions) are read
# mod l when nonzero; variants (x, y), (-x, y) of each pair are both points of V^(T) when 2 is a square mod l.
# Returns the set of unit Legendre tuples (chi(u_a), chi(u_b), chi(u_d), chi(u_e)) with witnesses (s_d, s_e, signs).
import sys

def tables(l):
    sq = {}
    for x in range(1, l):
        sq.setdefault(x*x % l, x)
    return sq

def unit_image(l, p, XY, want=None):
    X, Y = XY
    sq = tables(l)
    def chi(a):
        a %= l
        return 0 if a == 0 else (1 if a in sq else -1)
    pinv = pow(p, l-2, l); inv2 = pow(2, l-2, l)
    two_sq = chi(2) == 1
    tp = p % l
    img = {}
    for sd in range(l):
        for se in range(l):
            sa, sb = (sd + se) % l, (sd - se) % l
            vals = [(1+sd) % l, (1-sd) % l, (1+se) % l, (1-se) % l, (1+sa) % l, (1-sa) % l, (1+sb) % l, (1-sb) % l]
            if any(v == 0 or v not in sq for v in vals): continue
            z1, z9, z3, z7, z8, z2, z6, z4 = [sq[v] for v in vals]
            pairs = [(z2, z8), (z4, z6), (z9, z1), (z7, z3)]
            per = []
            ok = True
            for k, (x, y) in enumerate(pairs):
                opts = set()
                for (xx, yy) in ((x, y), (l - x, y)):
                    c = (2 + xx + yy) % l
                    if c == 0: continue
                    t = tp if k == 0 else 1
                    if chi(c * pow(t, l-2, l)) != 1: continue
                    if k == 0:
                        Re = (xx + yy) * inv2 % l; Im = (yy - xx) * inv2 % l
                        cp = (2 + 2 * (Re * (X*X - Y*Y) + 2 * Im * X * Y) * pinv) % l
                        if cp == 0 or cp not in sq: continue
                        w = sq[cp]
                    else:
                        w = sq[c]
                    u = (2 + w) % l
                    if u == 0: u = (2 - w) % l
                    if u == 0: continue
                    opts.add(chi(u) if two_sq else 1)
                if not opts: ok = False; break
                per.append(sorted(opts))
            if not ok: continue
            for a in per[0]:
                for b in per[1]:
                    for d in per[2]:
                        for e in per[3]:
                            key = (a, b, d, e)
                            if key not in img: img[key] = (sd, se)
            if want is not None and want in img: return img
    return img

if __name__ == '__main__':
    sys.path.insert(0, '.')
    from lev2 import two_sqrt_pi
    from sympy import primerange, legendre_symbol
    p = int(sys.argv[1]); B = int(sys.argv[2])
    XY = two_sqrt_pi(p)
    for l in primerange(3, B + 1):
        if l == p or l % 8 not in (1, 7): continue
        img = unit_image(l, p, XY)
        print(l, l % 8, '(p/l) =', legendre_symbol(p % l, l), 'unit tuples found:', len(img),
              'missing:', [k for k in [(a, b, d, e) for a in (1, -1) for b in (1, -1) for d in (1, -1) for e in (1, -1)] if k not in img] if len(img) < 16 else '', flush=True)
