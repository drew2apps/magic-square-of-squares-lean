# Written with Claude (an AI model). Tier D.
# *** INVALID (03:30): the local test below evaluates the single forms Z1, Z2 (degree 1 in t) at fixed
# representatives (z,1) of P^1(F_p); 'Z1 in d Q(i)^2' is not invariant under rescaling t, so the obstructions it
# reports are spurious. In t-coordinates D_d is birational to S2 itself. Superseded by step13b_cover_descent_sigma.py,
# which works in sigma-coordinates (t = sigma^2, Z_j quadratic in sigma, invariant under sigma -> mu sigma). ***
# Original description: A 2-cover descent on S2 (the e = 1 curve), using the gcd form:
# at a point of S2 with (t1, t2) primitive, gcd(ab, t1 t2) is a square, hence (gcd(a,b) = gcd(t1,t2) = 1) each of
# gcd(a,t1), gcd(a,t2), gcd(b,t1), gcd(b,t2) is a square, so kappa(Z1) = kappa(Z2) = 1 if t1 is odd, = 2 if t1 is even
# (kappa(x+iy) = core gcd(x,y) * (2 if x/gcd even)). Hence S2(Q) = D_1(Q) u D_2(Q) with
#   D_d = {Z1 in d Q(i)^2, Z2 in d Q(i)^2, Wt square}   (genus 17; (Z/2)^5-cover of P^1_t, 6 branch points).
# Test: for each d in {1, 2}, the first good prime p = 1 mod 4 (< PMAX) with D_d(F_p) empty (smooth model; at a zero of
# one linear factor only the characters not containing it are tested). If both D_1 and D_2 fail somewhere, S2(Q) = {}.
import sys, json, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from step5_certs import sqtab, pari
def has_pts_tw(p, L, gens, tab):
    """gens: list of (names, const): the cover is defined by const * prod(L[names]) being squares; all products of
    subsets of gens are tested (characters), skipping at a zero of one factor those containing it to odd power."""
    chars = []
    for n in range(1, len(gens) + 1):
        for c in itertools.combinations(gens, n):
            cnt = {}; const = 1
            for names, k in c:
                const = const * k % p
                for nm in names: cnt[nm] = cnt.get(nm, 0) ^ 1
            chars.append((tuple(sorted(nm for nm, v in cnt.items() if v)), const))
    for (t1, t2) in [(1, 0)] + [(z, 1) for z in range(p)]:
        val = {k: (c1 * t1 + c2 * t2) % p for k, (c1, c2) in L.items()}
        zero = [k for k, v in val.items() if v == 0]
        if len(zero) > 1: return None
        ok = True
        for names, const in chars:
            if zero and zero[0] in names: continue
            v = const
            for nm in names: v = v * val[nm] % p
            if not tab[v]: ok = False; break
        if ok: return True
    return False
def run(r, s, PMAX):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    bad = 2*s1*s2*a*b*N*(s1**8 + 14*s1**4*s2**4 + s2**8)
    res = {1: None, 2: None}
    for p in range(5, PMAX, 4):
        if not pari.isprime(p) or bad % p == 0: continue
        io = int(pari.sqrt(pari.Mod(-1, p)).lift()); tab = sqtab(p)
        L = {'Z1p': (a, b*io), 'Z1m': (a, -b*io), 'Z2p': (b, a*io), 'Z2m': (b, -a*io), 'wp': (1, io), 'wm': (1, -io)}
        for d in (1, 2):
            if res[d] is not None: continue
            gens = [(('Z1p',), d), (('Z1m',), d), (('Z2p',), d), (('Z2m',), d), (('wp', 'wm'), 1)]
            h = has_pts_tw(p, L, gens, tab)
            if h is None: raise RuntimeError(('bad', r, s, p))
            if h is False: res[d] = p
        if res[1] and res[2]: break
    return res
if __name__ == '__main__':
    PMAX = int(sys.argv[1]); C = json.load(open('step5_certs_300.json'))
    which = sys.argv[2] if len(sys.argv) > 2 else 'hard'
    keys = [k for k, v in C.items() if (which == 'all') or (not v['proved'] and k != '148,117')]
    closed = 0; open_ = []
    for k in keys:
        r, s = map(int, k.split(','))
        res = run(r, s, PMAX)
        ok = bool(res[1] and res[2]); closed += ok
        if not ok: open_.append(k)
        print((r, s), 'D_1 fails at', res[1], ' D_2 fails at', res[2], ' => S2(Q) empty' if ok else '', flush=True)
    print(f'{closed} of {len(keys)} closed by the cover descent (p < {PMAX}); open: {open_}')
