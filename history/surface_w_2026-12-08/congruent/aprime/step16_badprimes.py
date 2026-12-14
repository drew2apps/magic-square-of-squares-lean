# Written with Claude (an AI model). Tier D. p-adic local solubility of the descent curve D (sigma-coordinates:
# Z1(sigma), Z2(sigma) squares in Q_p (x) Q(i)) at the BAD primes p = 1 mod 4 (dividing s1 s2 a b N W), for the fibres
# left open by the good-prime test. Recursive search over residue discs of P^1(Z_p) up to depth K; a disc is decided
# when every component's valuation is < depth; undecided discs at depth K count as 'maybe' (so 'no points' is claimed
# only when every disc is decided negatively). Components: Z1p = a t1 + io b t2, Z1m = a t1 - io b t2,
# Z2p = b t1 + io a t2, Z2m = b t1 - io a t2, t1 = u^2 - v^2, t2 = 2uv, io = sqrt(-1) in Z_p.
import sys
sys.dont_write_bytecode = True
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def val(x, p):
    if x == 0: return 10**9
    k = 0
    while x % p == 0: x //= p; k += 1
    return k
def qr(x, p): return pow(x % p, (p - 1)//2, p) == 1
def solvable(r, s, p, K=7):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    M = p**(K + 2)
    io = int(pari(f"truncate(sqrt(-1+O({p}^{K + 2})))")) % M
    def comps(u, v):
        t1, t2 = (u*u - v*v) % M, (2*u*v) % M
        return [(a*t1 + io*b*t2) % M, (a*t1 - io*b*t2) % M, (b*t1 + io*a*t2) % M, (b*t1 - io*a*t2) % M]
    maybe = False
    # discs: (u0, v0, k) meaning sigma = (u0 + p^k x : v0 + p^k y) with (u0:v0) a lift; charts v = 1 and u = 1, v in pZ_p
    stack = [((z, 1), 1) for z in range(p)] + [((1, p*z), 1) for z in range(1)]  # v=1 chart all u; u=1 chart v=0 mod p
    stack = [((z, 1), 1) for z in range(p)] + [((1, 0), 1)]
    while stack:
        (u0, v0), k = stack.pop()
        cs = comps(u0, v0)
        vs = [val(c, p) for c in cs]
        if all(v_ < k for v_ in vs):
            if all(v_ % 2 == 0 and qr(c // p**v_, p) for c, v_ in zip(cs, vs)):
                return True, maybe
            continue
        # if some component is already a determined non-square, the disc is dead
        if any(v_ < k and not (v_ % 2 == 0 and qr(c // p**v_, p)) for c, v_ in zip(cs, vs)): continue
        if k >= K: maybe = True; continue
        if v0 == 1 or (v0 % p != 0 and u0 % p == 0 and False):
            for z in range(p): stack.append(((u0 + p**k * z, v0), k + 1))
        else:   # chart u = 1, v = v0 + p^k z
            for z in range(p): stack.append(((u0, v0 + p**k * z), k + 1))
    return False, maybe
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        r, s = map(int, arg.split(','))
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
        W = s1**8 + 14*s1**4*s2**4 + s2**8
        bad = sorted({int(q) for n in (s1, s2, a, b, N, W) for q in pari.factor(abs(n))[0] if int(q) % 4 == 1})
        out = []
        for p in bad:
            if p > 20000: out.append((p, 'skipped (large)')); continue
            ok, maybe = solvable(r, s, p, K=6 if p < 200 else 4)
            out.append((p, 'points' if ok else ('undecided' if maybe else 'NO POINTS')))
        print((r, s), out, flush=True)
