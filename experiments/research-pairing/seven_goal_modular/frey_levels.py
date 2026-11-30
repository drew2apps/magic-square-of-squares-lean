"""Written by an AI model, not read by a person.

The Frey curve of the ternary form (T1) of MODULAR.md and what blocks the modular method.

(T1), family a = +1 (the only one left after 7G-M-1):   A + B = C  in Z[i],
      A = 2 r pi^{4k-2},  r = Re(pi^2) = a0^2 - b0^2,     B = pibar^{4k},     C = U = 3 sigmabar^{4l}.
Frey curve  E_{A,B}:  Y^2 = X (X - A)(X + B)   over Q(i)   (discriminant 16 (A B C)^2).

Parts (PARI through cypari2; only conductors, reduction types, traces and dimensions are printed):
 1. The trivial point pi = pibar = sigmabar = 1 (2 + 1 = 3): the curve E0: Y^2 = X(X - 2)(X + 1) over Q and Q(i).
 2. Weight-2 newforms of levels 6, 12, 24, 48, 96 (trivial character); the two forms of level 96 and E0.
 3. "Elimination" at split auxiliary primes: the trace of E0 is always among the traces of the Frey curves of
    the residue classes allowed by (T1), so the form of E0 can never be eliminated.
 4. On Gaussian primes pi above p = 1 (mod 24), p < 3000, with even coordinate divisible by 4 (the necessary
    conditions of 7G-M-1/7G-M-2): reduction of E_{A,B} at (1+i), at pi, pibar and at the primes dividing r.
 5. For how many such p < 10^6 is |r| a perfect l-th power (l = 3, 5, 11), i.e. the primes of r would disappear
    from the level after level lowering modulo l.

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_modular/frey_levels.py
Deterministic.  Last line: # matches / # DIFFERS.
"""
import sys
from math import gcd, isqrt
from pathlib import Path

import cypari2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hourglass_long_shots"))
import lslib  # noqa: E402

pari = cypari2.Pari()
pari.allocatemem(10 ** 9, silent=True)
print("Written by an AI model, not read by a person.  Output of frey_levels.py")
ok = True
nf = pari("nfinit(y^2+1)")
pr2 = pari.idealprimedec(nf, 2)[0]

# ---- part 1 ----
print("part 1: the trivial point 2 + 1 = 3")
for name, a2 in (("Y^2 = X(X-2)(X+1)", -1), ("its twist by -1", 1)):
    E = pari.ellinit([0, a2, 0, -2, 0])
    N = int(pari.ellglobalred(E)[0])
    j = pari.ellinit([0, a2, 0, -2, 0]).getattr("j") if False else pari("ellinit([0,%d,0,-2,0]).j" % a2)
    print(f"  {name}: conductor over Q = {N}; j = {j}; j integral: {pari.denominator(j) == 1}")
    ok &= (N == 96 and str(j) == "21952/9")
E0 = pari.ellinit([0, -1, 0, -2, 0], nf)
g = pari.ellglobalred(E0)
fa = pari.idealfactor(nf, g[0])
facs = sorted((int(pari.idealnorm(nf, fa[i, 0])), int(fa[i, 1])) for i in range(int(pari.matsize(fa)[0])))
print(f"  over Q(i): conductor norm = {int(pari.idealnorm(nf, g[0]))}; (norm of prime, exponent): {facs}")
ok &= (facs == [(2, 6), (9, 1)])
print("  j is not integral, so E0 has no complex multiplication (potentially multiplicative at 3).")
c18 = sorted(int(pari.ellglobalred(pari.ellinit([0, t * 7, 0, -8, 0]))[0]) for t in (1, -1))
print(f"  trivial point 1 + 8 = 9 of the rational form (N1): Y^2 = X(X-1)(X+8) and its twist by -1: conductors {c18}")
ok &= (c18 == [24, 48])

# ---- part 2 ----
print("part 2: weight 2 newforms, trivial character")
forms96 = []
for N in (6, 12, 24, 48, 96):
    mf = pari.mfinit([N, 2], 0)
    d = int(pari.mfdim(mf))
    line = f"  level {N}: dimension of the new space = {d}"
    if d:
        B = pari.mfeigenbasis(mf)
        degs = [int(pari.poldegree(pari.mfparams(f)[3])) for f in B]
        line += f"; newforms (degrees of coefficient fields): {degs}"
        if N == 96:
            forms96 = [[int(c) for c in pari.mfcoefs(f, 100)] for f in B]
    print(line)
ok &= (len(forms96) == 2)
Eq = pari.ellinit([0, -1, 0, -2, 0])
rs = [r for r in range(5, 100) if pari.isprime(r)]
apE = {r: int(pari.ellap(Eq, r)) for r in rs}
match = [all(f[r] == apE[r] for r in rs) for f in forms96]
print(f"  E0 is the newform number {match.index(True) + 1} of 2 at level 96 (a_r compared for the {len(rs)} primes 5 <= r < 100)")
tw = all(forms96[0][r] == (forms96[1][r] if r % 4 == 1 else -forms96[1][r]) for r in rs)
print(f"  the two forms of level 96 are twists of each other by the character of Q(i): {tw} (same base change to Q(i))")
ok &= (sum(match) == 1 and tw)

# ---- part 3 ----
print("part 3: auxiliary split primes r (residue field F_r at a prime of Z[i] above r); residues x = pi, y = pibar, s = sigmabar")
for k in (5, 6):
    for r in (5, 13, 17, 29, 37, 41):
        traces = set()
        nadm = 0
        fourth = {pow(s, 4, r) for s in range(1, r)}          # l = 1: 4th powers; larger l: a subset containing 1
        for x in range(1, r):
            for y in range(1, r):
                A = (x * x + y * y) * pow(x, 4 * k - 2, r) % r
                Bv = pow(y, 4 * k, r)
                C = (A + Bv) % r
                if A == 0 or C == 0:
                    continue
                if (C * pow(3, -1, r)) % r not in fourth:
                    continue
                nadm += 1
                E = pari.ellinit([pari.Mod(0, r), pari.Mod(Bv - A, r), pari.Mod(0, r), pari.Mod(-A * Bv, r), pari.Mod(0, r)])
                traces.add(int(pari.ellap(E)))
        a0 = apE[r]
        # x = y = 1 is admissible for every l (C = 3 = 3 * 1^{4l}) and gives E0 mod r
        print(f"  k = {k}, r = {r}: admissible residue pairs (l = 1): {nadm}; distinct traces: {len(traces)}; "
              f"a_r(E0) = {a0} among them: {a0 in traces}")
        ok &= (a0 in traces)

# ---- part 4 ----
print("part 4: E_{A,B} for Gaussian primes above p = 1 (mod 24), p < 3000, even coordinate = 0 (mod 4)")


def prime_factors(n):
    n = abs(n)
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


for k in (5, 6):
    types2 = set()
    nprime = nbad_r = nbad_p = nlam = 0
    norms = []
    for p in lslib.primes_1mod4(3000):
        if p % 24 != 1:
            continue
        m, n = lslib.gauss_prime(p)
        a0, b0 = (m, n) if n % 2 == 0 else (n, m)
        if b0 % 4:
            continue
        nprime += 1
        r = a0 * a0 - b0 * b0
        A = pari(f"Mod(2*({r})*({a0}+{b0}*y)^{4 * k - 2}, y^2+1)")
        Bv = pari(f"Mod(({a0}-{b0}*y)^{4 * k}, y^2+1)")
        E = pari.ellinit([0, Bv - A, 0, -A * Bv, 0], nf)
        loc = pari.elllocalred(E, pr2)
        types2.add((int(loc[0]), int(loc[1])))
        lev = 1
        for q, v in prime_factors(r).items():
            for pr in pari.idealprimedec(nf, q):
                loc = pari.elllocalred(E, pr)
                nlam += 1
                if (int(loc[0]), int(loc[1])) != (1, 4 + 2 * v):       # multiplicative, Kodaira I_{2v}
                    nbad_r += 1
                lev *= int(pari.idealnorm(nf, pr))
        prs = pari.idealprimedec(nf, p)
        got = sorted((int(pari.elllocalred(E, pr)[0]), int(pari.elllocalred(E, pr)[1])) for pr in prs)
        if got != sorted([(1, 4 + 2 * (4 * k - 2)), (1, 4 + 2 * 4 * k)]):
            nbad_p += 1
        norms.append(lev)
    print(f"  k = {k}: primes used: {nprime}; (conductor exponent, Kodaira code) at (1+i): {sorted(types2)}; "
          f"primes of Z[i] dividing r: {nlam}, not of type I_(2 v(r)) with conductor exponent 1: {nbad_r}; "
          f"p with reduction at pi, pibar not (I_(2(4k-2)), I_(8k)): {nbad_p}")
    print(f"          norm of the part of the conductor coming from r: min {min(norms)}, max {max(norms)}")
    ok &= (nbad_r == 0 and nbad_p == 0 and types2 == {(6, -6)})

# ---- part 5 ----
print("part 5: p = 1 (mod 24), p < 10^6, even coordinate = 0 (mod 4): is |r| = |a0^2 - b0^2| a perfect l-th power?")
cnt = {3: 0, 5: 0, 11: 0}
tot = 0
for p in lslib.primes_1mod4(10 ** 6):
    if p % 24 != 1:
        continue
    m, n = lslib.gauss_prime(p)
    a0, b0 = (m, n) if n % 2 == 0 else (n, m)
    if b0 % 4:
        continue
    tot += 1
    r = abs(a0 * a0 - b0 * b0)
    for ell in cnt:
        t = round(r ** (1.0 / ell))
        if any((t + d) ** ell == r for d in (-1, 0, 1)):
            cnt[ell] += 1
print(f"  primes: {tot}; |r| a perfect cube: {cnt[3]}; fifth power: {cnt[5]}; eleventh power: {cnt[11]}")
ok &= (tot > 0)
print("# matches" if ok else "# DIFFERS")
