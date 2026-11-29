"""Written by an AI model, not read by a person.

Exact checks of the algebra used in SEVEN_TWO_PRIMES.md (no PARI, no floating point).
Run from the repository root (2 s):
    python3 -I experiments/research-pairing/seven_two_primes/ident_check.py

(1) Lemma A, factorisation: for primitive Gaussian integers s = m + n i of odd norm and u = 1..8, with
    s^u = A + B i:  Re(s^{2u}) = (A-B)(A+B),  Im(s^{2u}) = 2AB,  gcd(A, B) = 1,  gcd(A-B, A+B) = 1, A+B odd.
(2) Lemmas A and B as unconditional congruences.  For Gaussian primes pi | p, sigma | q (p, q < 62, both
    orders), k, l <= 3, every support of shape 2a or 2b and every sign pattern: with T = the six-term sum
    sum eps_x (G_x^2 - conj G_x^2) and, at the place pi (and at sigma),
        L0 = the terms of valuation 0, a1 < a2 the next two valuations that occur,
      (A) T - (sum of L0) is divisible by pi^{a1};  if |L0| = 2 the sum of L0 is  D * (e1 X^{2u} + e2 Xbar^{2u})
          with D a monomial prime to pi and X = sigma or sigmabar, so pi^{a1} | T iff p^{a1} | Re or Im of X^{2u},
          iff p^{a1} divides one of the factors of (1) (checked as an equivalence; the number of cases where the
          divisibility holds is printed);
      (B) if |L0| = 2 and exactly one term has valuation a1:  T - D*M is divisible by pi^{a2}, where M is the sum of
          the three lowest terms divided by their common monomial D;  M != 0;  |M|^2 <= 9 e^4 / |D|^2.
(3) Lemma X and identity (I) of Theorem M, as identities of formal polynomials in pi, pibar, sigma, sigmabar, for
    all side supports with k, l <= 4:  T = sigma^{4l} conj(U') - sigmabar^{4l} U'  with  U' = +-U or +-conj(U),
    U = e1 X^{4k} + Xbar^{4k} + e3 X^{2(k+alpha)} Xbar^{2(k-alpha)},  and
    U - Xbar^{4k} = X^{2(k+alpha)} (e1 X^{2(k-alpha)} + e3 Xbar^{2(k-alpha)}).
(4) e = p^2 q: for the support (2,1),(2,-1),(1,1) the forms are S = E pi^8 + pi^2 pibar^6 - E pibar^8 (sin-cos) and
    T = pi^8 + pibar^8 - E pi^2 pibar^6 (cos-sin), as in SUNIT_R2.md; for all primitive pi with m <= 400:
    S is primitive (content 1), the content of T is 1 or 3, |S|, |T| < 3 N(pi)^4,
    S - E pi^8 = pibar^6 (pi^2 - E pibar^2), and Im T = E p^2 Im(pi^4).
"""
import sys
import itertools
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "sunit_r2"))
import s7lib as L  # noqa: E402
from s2lib import half_plane  # noqa: E402

ok = True

# ---------- (1) ----------
n1 = 0
for s in L.primitive_gauss(40):
    for u in range(1, 9):
        A, B = L.gpow(s, u)
        R, I = L.gpow(s, 2 * u)
        n1 += 1
        if not (R == (A - B) * (A + B) and I == 2 * A * B and gcd(A, B) == 1 and gcd(A - B, A + B) == 1
                and (A + B) % 2 == 1 and A != 0 and B != 0):
            ok = False
print("(1) factorisation of Re, Im of s^{2u}: %d cases (s, u), all hold: %s" % (n1, ok))


# ---------- (2) ----------
def terms(k, l, vecs, eps):
    out = []
    for (al, be), e in zip(vecs, eps):
        out.append((e, (2 * (k + al), 2 * (k - al), 2 * (l + be), 2 * (l - be))))
        out.append((-e, (2 * (k - al), 2 * (k + al), 2 * (l - be), 2 * (l + be))))
    return out


def ev(term, vals):
    e, ex = term
    r = (e, 0)
    for base, n in zip(vals, ex):
        r = L.gmul(r, L.gpow(base, n))
    return r


def gsum(xs):
    t = (0, 0)
    for x in xs:
        t = L.gadd(t, x)
    return t


def passes_U(vs, k, l):
    return (sum(1 for v in vs if v[0] == k) >= 2 and sum(1 for v in vs if abs(v[1]) == l) >= 2
            and len(set(vs)) == 3)


SIGNS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]
ps = L.primes_1mod4(61)
cntA = cntA_div = cntB = cntB_div = 0
for k in range(1, 4):
    for l in range(1, 4):
        sups = [vs for vs in itertools.combinations(half_plane(k, l), 3) if passes_U(vs, k, l)]
        for vs in sups:
            for eps in SIGNS:
                ts = terms(k, l, vs, eps)
                for p in ps[:5]:
                    for q in ps[:5]:
                        if p == q:
                            continue
                        pi, sg = L.gauss_prime(p), L.gauss_prime(q)
                        vals = (pi, L.gconj(pi), sg, L.gconj(sg))
                        tv = [ev(t, vals) for t in ts]
                        T = gsum(tv)
                        assert T[0] == 0          # T = 2i * (rational integer)
                        Rint = T[1] // 2
                        for place in (0, 1):
                            vi = 0 if place == 0 else 2
                            oth = (2, 3) if place == 0 else (0, 1)
                            pr = p if place == 0 else q
                            prm = pi if place == 0 else sg
                            levels = sorted(set(t[1][vi] for t in ts))
                            L0 = [i for i, t in enumerate(ts) if t[1][vi] == 0]
                            a1 = levels[1]
                            rest = L.gadd(T, L.gscale(-1, gsum(tv[i] for i in L0)))
                            if not L.gdivides(L.gpow(prm, a1), rest):
                                ok = False
                            if len(L0) != 2:
                                continue
                            (e1, m1), (e2, m2) = ts[L0[0]], ts[L0[1]]
                            N = abs(m1[oth[0]] - m2[oth[0]])
                            u = N // 2
                            X = vals[oth[0]]
                            A, B = L.gpow(X, u)
                            if e1 == e2:
                                facs = [A - B, A + B]
                                val = L.gpow(X, 2 * u)[0]
                            else:
                                facs = [A, B]
                                val = L.gpow(X, 2 * u)[1]
                                if u % 2 == 0:
                                    A2, B2 = L.gpow(X, u // 2)
                                    facs = [A2 - B2, A2 + B2, A2, B2]
                            cntA += 1
                            lhs = (Rint % pr ** a1 == 0)
                            mid = (val % pr ** a1 == 0)
                            rhs = any(f % pr ** a1 == 0 for f in facs)
                            if not (lhs == mid == rhs):
                                ok = False
                            cntA_div += lhs
                            L1 = [i for i, t in enumerate(ts) if t[1][vi] == a1]
                            if len(L1) == 1 and len(levels) > 2:
                                a2 = levels[2]
                                three = L0 + L1
                                dmin = [min(ts[i][1][j] for i in three) for j in range(4)]
                                assert dmin[vi] == 0
                                Dv = ev((1, tuple(dmin)), vals)
                                Mv = gsum(ev((ts[i][0], tuple(a - b for a, b in zip(ts[i][1], dmin))), vals)
                                          for i in three)
                                cntB += 1
                                if not L.gdivides(L.gpow(prm, a2), L.gadd(T, L.gscale(-1, L.gmul(Dv, Mv)))):
                                    ok = False
                                e4 = (p ** (2 * k) * q ** (2 * l)) ** 2
                                nD = Dv[0] ** 2 + Dv[1] ** 2
                                nM = Mv[0] ** 2 + Mv[1] ** 2
                                if nM == 0 or nM * nD > 9 * e4:
                                    ok = False
                                if Rint % pr ** a2 == 0:
                                    cntB_div += 1
                                    if not L.gdivides(L.gpow(prm, a2), Mv):
                                        ok = False
print("(2) Lemma A: %d cases (support, signs, p, q, place); equivalence p^{a1} | relation <=> p^{a1} | Re/Im <=> "
      "p^{a1} | one factor holds in all; the divisibility itself holds in %d cases" % (cntA, cntA_div))
print("    Lemma B: %d cases; congruence T = D*M (mod prime^{a2}), M != 0 and |M| <= 3e^2/|D| hold in all; "
      "prime^{a2} | relation in %d cases (then prime^{a2} | M)" % (cntB, cntB_div))

# ---------- (3) ----------
n3 = 0
for k in range(1, 5):
    for l in range(1, 5):
        for side in (0, 1):
            K, Lx = (k, l) if side == 1 else (l, k)
            for al in range(1, K):
                for sgn in (1, -1):
                    for eps in SIGNS:
                        if side == 1:    # sigma-side: (k,l),(k,-l),(al, sgn*l)
                            vecs = [(k, l), (k, -l), (al, sgn * l)]
                        else:            # pi-side: (k,l),(k,-l),(k, sgn*al)
                            vecs = [(k, l), (k, -l), (k, sgn * al)]
                        T = L.relation(k, l, vecs, eps)
                        found = False
                        for e1 in (1, -1):
                            for e3 in (1, -1):
                                for swap in (0, 1):
                                    def mk(a, b):
                                        # monomial X^a Xbar^b in the variable of the family
                                        if side == 1:
                                            return L.mono(a, b, 0, 0) if not swap else L.mono(b, a, 0, 0)
                                        return L.mono(0, 0, a, b) if not swap else L.mono(0, 0, b, a)
                                    U = L.padd(L.pscale(e1, mk(4 * K, 0)), mk(0, 4 * K),
                                               L.pscale(e3, mk(2 * (K + al), 2 * (K - al))))
                                    # identity (I)
                                    lhsI = L.padd(U, L.pscale(-1, mk(0, 4 * K)))
                                    rhsI = L.pmul(mk(2 * (K + al), 0),
                                                  L.padd(L.pscale(e1, mk(2 * (K - al), 0)), L.pscale(e3, mk(0, 2 * (K - al)))))
                                    if lhsI != rhsI:
                                        ok = False
                                    big = L.mono(0, 0, 4 * l, 0) if side == 1 else L.mono(4 * k, 0, 0, 0)
                                    for sg2 in (1, -1):
                                        cand = L.pscale(sg2, L.padd(L.pmul(big, L.pconj(U)),
                                                                    L.pscale(-1, L.pmul(L.pconj(big), U))))
                                        if cand == T:
                                            found = True
                        n3 += 1
                        if not found:
                            ok = False
print("(3) Lemma X as a formal identity, and identity (I): %d side supports with signs (k, l <= 4), all hold: %s" % (n3, ok))

# ---------- (4) ----------
n4 = 0
contT = {}
for (m, n) in L.primitive_gauss(400):
    pi, pb = (m, n), (m, -n)
    p = m * m + n * n
    p8, b8 = L.gpow(pi, 8), L.gpow(pb, 8)
    mix = L.gmul(L.gpow(pi, 2), L.gpow(pb, 6))
    x1, x2 = L.gpow(pi, 4)
    for E in (1, -1):
        S = (E * p8[0] + mix[0] - E * b8[0], E * p8[1] + mix[1] - E * b8[1])
        T = (p8[0] + b8[0] - E * mix[0], p8[1] + b8[1] - E * mix[1])
        n4 += 1
        cT = gcd(abs(T[0]), abs(T[1]))
        contT[cT] = contT.get(cT, 0) + 1
        d = L.gadd(L.gpow(pi, 2), L.gscale(-E, L.gpow(pb, 2)))
        if not (gcd(abs(S[0]), abs(S[1])) == 1 and cT in (1, 3)
                and S[0] ** 2 + S[1] ** 2 < 9 * p ** 8 and T[0] ** 2 + T[1] ** 2 < 9 * p ** 8
                and L.gadd(S, L.gscale(-E, p8)) == L.gmul(L.gpow(pb, 6), d)
                and T[1] == E * p * p * x2 and S[0] == p * p * x1):
            ok = False
print("(4) e = p^2 q: %d cases (pi, E): S primitive, content of T in {1, 3} (counts %s), sizes and identities hold: %s"
      % (n4, sorted(contT.items()), ok))
# the two (k, alpha) = (2, 1) forms are the forms of the support (2,1),(2,-1),(1,1): checked formally
for eps, name in (((1, 1, 1), "S"), ((1, -1, 1), "T")):
    T6 = L.relation(2, 1, [(2, 1), (2, -1), (1, 1)], eps)
    hit = False
    for E in (1, -1):
        for sg2 in (1, -1):
            for conj in (0, 1):
                if name == "S":
                    F = L.padd(L.mono(8, 0, 0, 0, E), L.mono(2, 6, 0, 0), L.mono(0, 8, 0, 0, -E))
                else:
                    F = L.padd(L.mono(8, 0, 0, 0), L.mono(0, 8, 0, 0), L.mono(2, 6, 0, 0, -E))
                if conj:
                    F = {(k_[1], k_[0], 0, 0): v for k_, v in F.items()}
                big = L.mono(0, 0, 4, 0)
                cand = L.pscale(sg2, L.padd(L.pmul(big, L.pconj(F)), L.pscale(-1, L.pmul(L.pconj(big), F))))
                hit = hit or cand == T6
    if not hit:
        ok = False
print("    the relation of the support (2,1),(2,-1),(1,1) is sigma^4 conj(F) - sigmabar^4 F with F = S (eps_a = eps_b) "
      "resp. F = T (eps_a = -eps_b): %s" % ok)
print("# matches" if ok else "# DIFFERS")
