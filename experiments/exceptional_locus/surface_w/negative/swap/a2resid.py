# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC: residual of A''(sigma) = "no point of F_sigma has pair class (e, f) = (1, f), f != 1" at the level of the
# repository's proved bad-prime lemmas (Prop L, fibre_laws/lawcrit.py logic, nolaw5) plus (D1) of push2_aprime.
# A'' fails to be forced iff  T'(e = 1 passes the A-conditions)  and  (D1) passes  and  the B-system has a
# non-trivial solution f.  W is factored partially (primes < 10^6, plus the cofactor if it is a pseudoprime); all odd
# primes of W are 1 mod 4 (W = X^2 + Y^2, gcd 1), so for the A-condition an unfactored cofactor C is used through the
# Jacobi symbol (ab/C) (= -1 forces A'); for B an unfactored cofactor is dropped. So the counts are UPPER bounds.
import random, sys, math
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def pr(n):
    n = abs(int(n))
    return [] if n <= 1 else [int(q) for q in pari.factor(n)[0]]
leg = lambda a, p: pow(a % p, (p - 1)//2, p) == 1
def kdim(unk, conds):
    rows = []
    for p in conds:
        row = 0
        for j, q in enumerate(unk):
            if not leg(q, p): row |= 1 << j
        if row: rows.append(row)
    piv = {}
    for row in rows:
        for c in range(len(unk)):
            if not (row >> c) & 1: continue
            if c in piv: row ^= piv[c]
            else: piv[c] = row; break
    return len(unk) - len(piv)
random.seed(int(sys.argv[1])); NS = int(sys.argv[2])
for X in [int(x) for x in sys.argv[3:]]:
    n = cT = cTD = cB = cAll = cAllw = 0
    while n < NS:
        r = random.randrange(2, X); s = random.randrange(1, r)
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
        n += 1
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; ab = abs(a*b); N = r*r + s*s
        W = s1**8 + 14*s1**4*s2**4 + s2**8
        F = pari.factor(W, 10**6); PW = []; cof = 1
        for q, e in zip(F[0], F[1]):
            q = int(q)
            if q < 10**12 or pari.ispseudoprime(q): PW.append(q)
            else: cof *= q**int(e)
        Ps1 = pr(r - s) + pr(r + s); Ps2 = [q for q in pr(r) + pr(s) if q > 2]; Pab = pr(a) + pr(b); PN = pr(N)
        cA = {p for p in Ps1 + Ps2 + PN + PW if p % 4 == 1 and ab % p}
        T = all(leg(ab, p) for p in cA) and (cof == 1 or pari.kronecker(ab, cof) == 1)
        D1 = True
        for q in set(pr(r - s) + pr(r + s)):
            if q % 8 == 5 and (pari.valuation(s1, q) % 2): D1 = False
        uB = sorted({q for q in Ps1 + Ps2 if q % 8 in (1, 7)})
        cBp = sorted({p for p in PN + PW + Pab if p % 4 == 1})
        kB = kdim(uB, cBp)
        cT += T; cTD += T and D1; cB += kB > 0
        if T and D1 and kB > 0:
            cAll += 1
            c = 1
            for q in set(pr(2*r*s) + Ps1):
                if pari.valuation(s1*s2, q) % 2: c *= q
            if c % 8 not in (1, 2, 3): cAllw += 1
    print(f"r < {X:>6}: n={n}  T' {cT/n:.4f}  T'&(D1) {cTD/n:.4f}  B not forced {cB/n:.4f}  "
          f"A'' not forced (T'&(D1)&kB>0) {cAll}/{n} = {cAll/n:.4f}  (&w(E_m)=-1: {cAllw})", flush=True)
