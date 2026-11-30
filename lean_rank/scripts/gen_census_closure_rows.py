#!/usr/bin/env python3
# Written by an AI model (k7, run 17), not read by a person.
"""Generate a batch module LeanRank/CensusRows<B>.lean: census closures by the curve w*f0*f8
(G1_FULL_SYSTEM.md, Result 3), as in gen_census_closure.py (LeanRank/CensusClosure.lean), but with rank 0
from a *rows* certificate (LeanRank/RankZeroRows.lean, finrank_eq_zero_of_rows) instead of the run-3 full
certificate: an ICert (run 16, RankZeroIsog) on the class of x of
    E : Y^2 = X(X - e2)(X - e3),  {e2, e3} = {-m^4, -n^4},
and the rows d1 in ICert.good of the full local test of RankZeroGen.Cert.  The kernel cost is
2^(|S1|+1) + |good1| * 2^(|S2|+1) class tests instead of 2^(|S1|+|S2|+2).

Untrusted generator, pure Python (no PARI); everything is re-checked by Lean.  The good classes are what the
Lean-mirrored tests leave (no sampling, no Selmer computation): the generator refuses a pair whose tests leave
more than 4 classes (d1, d2), or a class (1, 1) missing, or no prime p < 400 with #E(F_p) = #E(Q)[2^oo]
(the torsion step of gen_census_closure.section), or an abscissa that gen_census_closure.tau_case cannot place.

The points, tau_, ratio_ne_ and partner sections are produced by the functions of gen_census_closure.py
(imported, not edited); the MSS link (no_mss_m_n for the main library's IsMSS with nine distinct entries) is
that of CensusClosureMSS.lean.

usage: python3 -I gen_census_closure_rows.py [--lmax=N] B OUT.lean m,n[:s] [m,n[:s] ...]
  B: batch name (namespace LeanRank.CensusRows<B>); s = 0: (e2, e3) = (-m^4, -n^4), s = 1: (-n^4, -m^4)
  (default: the cheaper of the two by the cost model).  Prints the cost model (kernel steps) per pair.
"""
import importlib.util
import itertools
import os
import sys
from fractions import Fraction
from math import gcd, isqrt

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


GC = _load("gen_census_closure")      # sections of CensusClosure.lean (its own import of gen_rank_zero_certs)

LMAX = 40          # largest number of squares in a table (cost |L|^3 per excluded class)


# ---------------------------------------------------------------- arithmetic

def factor_list(N):
    N = abs(N); out = []; p = 2
    while p * p <= N:
        while N % p == 0:
            out.append(p); N //= p
        p += 1 if p == 2 else 2
    if N > 1:
        out.append(N)
    return out


def primes_of(N):
    return sorted(set(factor_list(N)))


def prods(S):
    """RankZeroGen.prods (same order)"""
    if not S:
        return [1]
    rest = prods(S[1:])
    return rest + [S[0] * v for v in rest]


def classes_of(S):
    """RankZeroGen.classesOf (same order)"""
    P = prods(S)
    return P + [-v for v in P]


def sqs(M):
    return sorted({r * r % M for r in range(M)})


def sqfree(q):
    q = Fraction(q)
    z = q.numerator * q.denominator
    s = -1 if z < 0 else 1
    d = 1
    for p in set(factor_list(z)):
        if factor_list(z).count(p) % 2:
            d *= p
    return s * d


def sqrt_frac(q):
    q = Fraction(q)
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    assert a * a == q.numerator and b * b == q.denominator
    return Fraction(a, b)


def lean_q(q):
    q = Fraction(q)
    return f"({q.numerator} / {q.denominator} : ℚ)" if q.denominator != 1 else f"({q.numerator} : ℚ)"


# ---------------------------------------------------------------- the kernel tests, mirrored, with step counts

def excluded_at(e2, e3, d1, d2, p, M, L):
    """RankZeroGen.excludedAt (and its steps: the `any` loops in order, short-circuited)"""
    steps = 0
    for s in L:
        for q in L:
            steps += 1
            if (d1 * s) % p == 0 and q % p == 0:
                continue
            ok1 = False
            for r in L:
                steps += 1
                if (d1 * s - e2 * q - d2 * r) % M == 0:
                    ok1 = True; break
            if not ok1:
                continue
            ok2 = False
            for r in L:
                steps += 1
                if (d1 * d2 * (d1 * s - e3 * q) - r) % M == 0:
                    ok2 = True; break
            if ok2:
                return False, steps
    return True, steps


def real_excluded(e2, e3, d1, d2):
    c = [(0, d1 > 0), (e2, d2 > 0), (e3, d1 * d2 > 0)]
    return any(u[1] and (not v[1]) and v[0] <= u[0] for u in c for v in c)


def iexcl(a, B, d, p, M, L):
    """RankZeroIsog.iexcl"""
    steps = 0
    for s in L:
        for q in L:
            steps += 1
            if s % p == 0 and q % p == 0:
                continue
            for r in L:
                steps += 1
                if (d * (s * s) + a * (s * q) + B * (q * q) - r) % M == 0:
                    return False, steps
    return True, steps


def eul_d(a, b, d, p):
    D = a * a - 4 * b
    if D % p == 0 and D % (p * p) != 0 and (2 * d) % p != 0:
        return pow(d % p, (p - 1) // 2, p) != 1
    return False


def eul_v(a, b, d, p):
    B = b // d
    if d % p == 0 and d % (p * p) != 0 and B % p == 0 and B % (p * p) != 0 and a % p != 0:
        return pow(a % p, (p - 1) // 2, p) != 1
    return False


def qrn(p, z):
    """RankZeroNode.qrN: (z mod p)^((p-1)/2) mod p == 1"""
    return pow(z % p, (p - 1) // 2, p) == 1


def eul_n(a, b, d, p):
    """XTest.eulN p: p | a^2 - 4b, p does not divide d nor a; excluded iff d and -2ad are non-residues"""
    if (a * a - 4 * b) % p == 0 and d % p != 0 and a % p != 0:
        return (not qrn(p, d)) and (not qrn(p, -2 * a * d))
    return False


def nd_pass(p, e2, e3, d1, d2):
    """RTest.nd p (p | e2 - e3, p does not divide e2)"""
    if d1 % p == 0:
        return d1 % (p * p) == 0
    if d2 % p == 0:
        return qrn(p, d1 * e2)
    return (e2 - e3) % (p * p) == 0 or qrn(p, d1)


def nd0_pass(p, e3, d1, d2):
    """RTest.nd0 p (p | e2, p does not divide e3)"""
    if d1 % p == 0:
        if d2 % p == 0:
            return d1 % (p * p) == 0 or d2 % (p * p) == 0 or qrn(p, -e3 * (d1 // p) * (d2 // p))
        return d1 % (p * p) == 0
    if d2 % p == 0:
        return d2 % (p * p) == 0
    return qrn(p, d1 * d2) or qrn(p, -e3 * d1 * d2)


def nd3_pass(p, e2, d1, d2):
    """RTest.nd3 p (p | e3, p does not divide e2)"""
    if d2 % p == 0:
        return True
    if d1 % p == 0:
        return d1 % (p * p) == 0 or qrn(p, -e2 * d2)
    return qrn(p, d1 * d2) or qrn(p, d2) or (qrn(p, d1 * e2) and qrn(p, d1 * d2 * e2)) or qrn(p, -e2 * d2)


def cand_tables(primes):
    out = []
    for p in primes:
        k = 1
        while len(sqs(p ** k)) <= LMAX and k <= 12:
            out.append((p, p ** k)); k += 1
    out.sort(key=lambda t: (len(sqs(t[1])) ** 3, t[1]))
    return out


# ---------------------------------------------------------------- the certificate

def qr_cost(p):
    return 1 + p // 1000


def rows_cert(m, n, swap, node=True):
    """node=False: only the tests of run 3 / run 16 (tables, eulD, eulV); node=True: also the tests of
    RankZeroNode.lean (eulN on the class of x; nd, nd0, nd3 in the rows)."""
    e2, e3 = (-n ** 4, -m ** 4) if swap else (-m ** 4, -n ** 4)
    return rows_cert_e(e2, e3, node, m=m, n=n, swap=swap)


def rows_cert_e(e2, e3, node=True, m=None, n=None, swap=False):
    """The rows certificate for `curve e2 e3` (any nonzero distinct e2, e3)."""
    a, b = -(e2 + e3), e2 * e3
    S1, S2 = primes_of(e2 * e3), primes_of(e2 * (e2 - e3))
    bad = sorted(set(S1) | set(S2) | {2})
    tabs = cand_tables(bad)
    L = {M: sqs(M) for (_, M) in tabs}
    eprimes = [p for p in bad if p > 2]
    xtests_all = ([('eulN', p) for p in eprimes] if node else []) + \
        [('eulD', p) for p in eprimes] + [('eulV', p) for p in eprimes] + [('tab', p, M) for (p, M) in tabs]
    rtests_all = []
    if node:
        rtests_all += [('nd', p) for p in eprimes if (e2 - e3) % p == 0 and e2 % p != 0]
        rtests_all += [('nd0', p) for p in eprimes if e2 % p == 0 and e3 % p != 0]
        rtests_all += [('nd3', p) for p in eprimes if e3 % p == 0 and e2 % p != 0]
    rtests_all += [('tab', p, M) for (p, M) in tabs]

    def x_excl(T, d):
        if T[0] == 'eulN':
            return eul_n(a, b, d, T[1]), qr_cost(T[1])
        if T[0] == 'eulD':
            return eul_d(a, b, d, T[1]), qr_cost(T[1])
        if T[0] == 'eulV':
            return eul_v(a, b, d, T[1]), qr_cost(T[1])
        return iexcl(a, b // d, d, T[1], T[2], L[T[2]])

    def r_excl(T, d1, d2):
        if T[0] == 'nd':
            return not nd_pass(T[1], e2, e3, d1, d2), qr_cost(T[1])
        if T[0] == 'nd0':
            return not nd0_pass(T[1], e3, d1, d2), 2 * qr_cost(T[1])
        if T[0] == 'nd3':
            return not nd3_pass(T[1], e2, d1, d2), 5 * qr_cost(T[1])
        return excluded_at(e2, e3, d1, d2, T[1], T[2], L[T[2]])

    g1, xfirst = [], {}
    for d in classes_of(S1):
        if b % d:
            return None, f"class {d} does not divide b"
        if d < 0 and a * a < 4 * b:
            continue
        hit = None
        for T in xtests_all:
            if x_excl(T, d)[0]:
                hit = T; break
        if hit is None:
            g1.append(d)
        else:
            xfirst[d] = hit
    xtests = [T for T in xtests_all if T in set(xfirst.values())]
    good, rfirst = [], {}
    for d1 in g1:
        for d2 in classes_of(S2):
            if real_excluded(e2, e3, d1, d2):
                continue
            hit = None
            for T in rtests_all:
                if r_excl(T, d1, d2)[0]:
                    hit = T; break
            if hit is None:
                good.append((d1, d2))
            else:
                rfirst[(d1, d2)] = hit
    if len(good) > 4 or (1, 1) not in good:
        return None, f"{len(good)} classes left: {good[:8]}"
    good = [(1, 1)] + [g for g in good if g != (1, 1)]
    rtests = [T for T in rtests_all if T in set(rfirst.values())]
    cost_x = 0
    for d in classes_of(S1):
        if d in g1 or (d < 0 and a * a < 4 * b):
            cost_x += 1; continue
        for T in xtests:
            ex, st = x_excl(T, d)
            cost_x += st
            if ex:
                break
        else:
            return None, f"x class {d} not excluded by the chosen tests"
    cost_r = 0
    for d1 in g1:
        for d2 in classes_of(S2):
            if (d1, d2) in good or real_excluded(e2, e3, d1, d2):
                cost_r += 1; continue
            for T in rtests:
                ex, st = r_excl(T, d1, d2)
                cost_r += st
                if ex:
                    break
            else:
                return None, f"row class {(d1, d2)} not excluded by the chosen tests"
    rtabs = [(T[1], T[2]) for T in rtests if T[0] == 'tab']

    def wit(v1, v2, v3):
        d1, d2 = sqfree(v1), sqfree(v2)
        if (d1, d2) not in good:
            return None
        w1, w2 = sqrt_frac(Fraction(v1) / d1), sqrt_frac(Fraction(v2) / d2)
        w3 = sqrt_frac(Fraction(v3) / (d1 * d2))
        return (d1, d2), (w1, w2, w3)
    tors = [wit(e2 * e3, -e2, -e3), wit(e2, e2 * (e2 - e3), e2 - e3), wit(e3, e3 - e2, e3 * (e3 - e2))]
    if any(t is None for t in tors):
        return None, "a point of order 2 has its class outside the good list"
    return dict(m=m, n=n, swap=swap, e2=e2, e3=e3, a=a, b=b, S1=S1, S2=S2, F1=factor_list(e2 * e3),
                F2=factor_list(e2 * (e2 - e3)), good=good, g1=g1, rtabs=rtabs, rtests=rtests, xtests=xtests, tors=tors,
                cost_x=cost_x, cost_r=cost_r, cost=cost_x + cost_r), None


# ---------------------------------------------------------------- Lean text

def emit_cert(c):
    tag = f"{c['m']}_{c['n']}" + ("_iso" if c.get('iso') else "")
    out = []
    good = ", ".join(f"({x}, {y})" for x, y in c['good'])

    def rt(T):
        return f".tab {T[1]} {T[2]} tsq{T[2]}" if T[0] == 'tab' else f".{T[0]} {T[1]}"

    def xt(T):
        if T[0] == 'tab':
            return f".base (.tab {T[1]} {T[2]} tsq{T[2]})"
        if T[0] == 'eulN':
            return f".eulN {T[1]}"
        return f".base (.{T[0]} {T[1]})"
    a4, b4 = -c['e2'], -c['e3']
    if c.get('iso'):
        out.append(f"/-! ### `({c['m']}, {c['n']})`: rank 0 of the isogenous curve `Y² = X(X − {c['e2']})(X − {c['e3']})` "
                   f"by rows (cost model {c['cost_x']} + {c['cost_r']} steps) -/\n\n")
    else:
        out.append(f"/-! ### `({c['m']}, {c['n']})`: rank 0 of `Y² = X(X + {a4})(X + {b4})` by rows "
                   f"(cost model {c['cost_x']} + {c['cost_r']} steps) -/\n\n")
    out.append(f"def c_{tag} : RCert where\n  e₂ := {c['e2']}\n  e₃ := {c['e3']}\n"
               f"  S₁ := {c['S1']}\n  S₂ := {c['S2']}\n  good := [{good}]\n"
               f"  tests := [{', '.join(rt(T) for T in c['rtests'])}]\n\n")
    out.append(f"def ci_{tag} : XCert where\n  a := {c['a']}\n  b := {c['b']}\n  S := {c['S1']}\n"
               f"  good := {c['g1']}\n  tests := [{', '.join(xt(T) for T in c['xtests'])}]\n\n")
    out.append(f"theorem ci_{tag}_check : ci_{tag}.check = true := by decide +kernel\n\n")
    out.append(f"theorem c_{tag}_rows :\n    ci_{tag}.good.all (fun d₁ => (classesOf c_{tag}.S₂).all (c_{tag}.classOK d₁)) = true := by\n"
               f"  decide +kernel\n\n")
    tab4 = "⟨by simpa using int_prime {p} (by norm_num), by norm_num, by norm_num, by decide +kernel⟩"
    if c['rtests']:
        lines = [f"theorem c_{tag}_tests : ∀ T ∈ c_{tag}.tests, T.OK c_{tag}.e₂ c_{tag}.e₃ := by",
                 "  intro T hT",
                 f"  simp only [c_{tag}, List.mem_cons, List.not_mem_nil, or_false] at hT",
                 "  rcases hT with " + " | ".join(["rfl"] * len(c['rtests'])) + " <;> dsimp only [RTest.OK]"]
        for T in c['rtests']:
            if T[0] == 'tab':
                lines.append("  · exact " + tab4.format(p=T[1]))
            else:
                lines.append(f"  · exact ⟨by norm_num, by norm_num, by norm_num [c_{tag}], by norm_num [c_{tag}]⟩")
    else:
        lines = [f"theorem c_{tag}_tests : ∀ T ∈ c_{tag}.tests, T.OK c_{tag}.e₂ c_{tag}.e₃ := by",
                 "  intro T hT", f"  simp [c_{tag}] at hT"]
    out.append("\n".join(lines) + "\n\n")
    if c['xtests']:
        lines = [f"theorem ci_{tag}_tests : ∀ T ∈ ci_{tag}.tests, T.OK := by",
                 "  intro T hT",
                 f"  simp only [ci_{tag}, List.mem_cons, List.not_mem_nil, or_false] at hT",
                 "  rcases hT with " + " | ".join(["rfl"] * len(c['xtests'])) + " <;> dsimp only [XTest.OK, ITest.OK]"]
        for T in c['xtests']:
            if T[0] == 'tab':
                lines.append("  · exact " + tab4.format(p=T[1]))
            else:
                lines.append("  · exact ⟨by norm_num, by norm_num⟩")
    else:
        lines = [f"theorem ci_{tag}_tests : ∀ T ∈ ci_{tag}.tests, T.OK := by",
                 "  intro T hT", f"  simp [ci_{tag}] at hT"]
    out.append("\n".join(lines) + "\n\n")

    def witness(t):
        (d1, d2), (w1, w2, w3) = t
        ws = ", ".join(lean_q(w) for w in (w1, w2, w3))
        return (f"⟨({d1}, {d2}), by decide, {ws}, by norm_num, by norm_num, by norm_num,\n"
                f"      by norm_num [c_{tag}], by norm_num [c_{tag}], by norm_num [c_{tag}]⟩")
    m4, n4 = c['m'] ** 4, c['n'] ** 4
    if c.get('iso'):
        deg = "4" if c['iso'] == 'i' else "2"
        head_txt = (f"/-- **`rank = 0`** for `Y² = X(X − {c['e2']})(X − {c['e3']})`, {deg}-isogenous to the curve `w·f0·f8` "
                    f"of `({c['m']}, {c['n']})`, by `finrank_eq_zero_of_rows₂`. -/\n"
                    f"theorem finrank_{tag} : Module.finrank ℤ (curve ({c['e2']}) ({c['e3']})).Point = 0 := by\n")
    else:
        head_txt = (f"/-- **`rank = 0`** for `Y² = X(X + {m4})(X + {n4})` (census pair `({c['m']}, {c['n']})`, curve `w·f0·f8`), "
                    f"by `finrank_eq_zero_of_rows₂`. -/\n"
                    f"theorem finrank_{tag} : Module.finrank ℤ (curve ({-m4}) ({-n4})).Point = 0 := by\n")
    out.append(
        head_txt +
        ("  rw [curve_comm]\n" if c['swap'] else "") +
        f"  exact finrank_eq_zero_of_rows₂ c_{tag} ci_{tag} (by decide) (by decide) (by decide)\n"
        f"    (by norm_num [c_{tag}]) (by norm_num [c_{tag}])\n"
        f"    (cover_of_factor (F := {c['F1']}) (by norm_num) (by decide) (by decide))\n"
        f"    (cover_of_factor (F := {c['F2']}) (by norm_num) (by decide) (by decide))\n"
        f"    (by decide) (by decide) (by decide) ci_{tag}_check ci_{tag}_tests c_{tag}_rows c_{tag}_tests\n"
        f"    (by decide) (by decide)\n"
        f"    {witness(c['tors'][0])}\n"
        f"    {witness(c['tors'][1])}\n"
        f"    {witness(c['tors'][2])}\n\n")
    return "".join(out)


def isog_chain(m, n, ce2, ce3):
    """`finrank_m_n` for `curve (-m⁴) (-n⁴)` from `finrank_m_n_iso` (the curve `curve (4M⁴) (4N⁴)`, M = (m+n)/2,
    N = (m-n)/2) along two 2-isogenies (`RankZeroMaps.finite_of_isog` twice, as in `RankZero223.lean`)."""
    tag = f"{m}_{n}"
    A, B = m ** 4, n ** 4
    P, Q = (m * m + n * n) ** 2, (m * m - n * n) ** 2
    a1, b1 = A + B, A * B
    a2, b2 = 2 * P - Q, P * (P - Q)
    e2, e3 = (m + n) ** 4 // 4, (m - n) ** 4 // 4
    assert (m + n) ** 4 % 4 == 0 and (m - n) ** 4 % 4 == 0
    assert a1 * a1 - 4 * b1 == (A - B) ** 2 and P + Q == 2 * a1 and P * Q == a1 * a1 - 4 * b1
    assert a2 * a2 - 4 * b2 == Q * Q and 4 * e2 + 4 * e3 == 2 * a2 and 16 * e2 * e3 == a2 * a2 - 4 * b2
    assert sorted((ce2, ce3)) == sorted((e2, e3))
    e2, e3 = ce2, ce3   # the order of the certificate's curve
    W = "MagicSquareOfSquares.E1Rank.Wc"
    G = "MagicSquareOfSquares.E1Rank.Good"
    RM = "LeanRank.RankZeroMaps"
    L = []
    L.append(f"/-! ### `({m}, {n})`: rank 0 of `Y² = X(X + {A})(X + {B})` along two 2-isogenies -/\n")
    L.append(f"theorem good1_{tag} : {G} ({a1} : ℚ) {b1} := ⟨by norm_num, by norm_num⟩\n")
    L.append(f"theorem good2_{tag} : {G} ({a2} : ℚ) {b2} := ⟨by norm_num, by norm_num⟩\n")
    L.append(f"/-- The image `Y² = X(X − {P})(X − {Q})` of the first isogeny, translated by `{P}`. -/\n"
             f"theorem shift_{tag}_eq (x : ℚ) :\n"
             f"    x ^ 3 + (-2 * ({a1} : ℚ)) * x ^ 2 + (({a1} : ℚ) ^ 2 - 4 * {b1}) * x + 0\n"
             f"      = (x - {P}) * ((x - {P}) ^ 2 + {a2} * (x - {P}) + {b2}) := by ring\n")
    L.append(f"/-- The image of the second isogeny is `Y² = X(X − 4·{e2})(X − 4·{e3})`. -/\n"
             f"theorem scale_{tag}_eq (X : ℚ) :\n"
             f"    X * (X ^ 2 + (-2 * ({a2} : ℚ)) * X + (({a2} : ℚ) ^ 2 - 4 * {b2}))\n"
             f"      = X * (X - 4 * (({e2} : ℤ) : ℚ)) * (X - 4 * (({e3} : ℤ) : ℚ)) := by push_cast; ring\n")
    L.append(f"theorem curve_{tag}_eq : curve ({-A}) ({-B}) = {W} ({a1} : ℚ) {b1} := by\n"
             f"  ext <;> simp only [curve, {W}] <;> norm_num\n")
    L.append(f"/-- `E(ℚ)` is finite for `E : Y² = X(X + {A})(X + {B})`: `E → E' → E''` by the 2-isogenies `φ` of\n"
             f"`E1RankGlue` (kernels `(0, 0)` and `({P}, 0)`), `E''(ℚ)` finite by `finrank_{tag}_iso`; along each `φ`,\n"
             f"`ψ ∘ φ = 2` makes the source finite (`RankZeroMaps.finite_of_isog`). -/\n"
             f"theorem finite_{tag} : Finite (curve ({-A}) ({-B})).Point := by\n"
             f"  have hC : Finite (curve {e2} {e3}).Point :=\n"
             f"    {RM}.finite_of_finrank (by decide) (by decide) (by decide) finrank_{tag}_iso\n"
             f"  have hW2' : Finite ({W} (-2 * ({a2} : ℚ)) (({a2} : ℚ) ^ 2 - 4 * {b2})).Point :=\n"
             f"    Finite.of_injective _ ({RM}.scale_injective (by decide) (by decide) (by decide) scale_{tag}_eq)\n"
             f"  have hW2 : Finite ({W} ({a2} : ℚ) {b2}).Point := {RM}.finite_of_isog good2_{tag} hW2'\n"
             f"  have hW1' : Finite ({RM}.Wg (-2 * ({a1} : ℚ)) (({a1} : ℚ) ^ 2 - 4 * {b1}) 0).Point :=\n"
             f"    Finite.of_injective _ ({RM}.shift_injective good2_{tag} shift_{tag}_eq)\n"
             f"  have hW1 : Finite ({W} ({a1} : ℚ) {b1}).Point := {RM}.finite_of_isog good1_{tag} hW1'\n"
             f"  rw [curve_{tag}_eq]\n"
             f"  exact hW1\n")
    L.append(f"/-- **`rank = 0`** for `Y² = X(X + {A})(X + {B})` (census pair `({m}, {n})`, curve `w·f0·f8`), by the\n"
             f"isogeny chain from `finrank_{tag}_iso`. -/\n"
             f"theorem finrank_{tag} : Module.finrank ℤ (curve ({-A}) ({-B})).Point = 0 :=\n"
             f"  {RM}.finrank_eq_zero_of_finite finite_{tag}\n")
    return "\n".join(L) + "\n"


def isog_chain1(m, n, ce2, ce3):
    """`finrank_m_n` for `curve (-m⁴) (-n⁴)` from `finrank_m_n_iso` (the curve `curve P Q`, P, Q = (m² ± n²)²) along
    one 2-isogeny (`RankZeroMaps.finite_of_isog`)."""
    tag = f"{m}_{n}"
    A, B = m ** 4, n ** 4
    P, Q = (m * m + n * n) ** 2, (m * m - n * n) ** 2
    a1, b1 = A + B, A * B
    assert sorted((ce2, ce3)) == sorted((P, Q)) and P + Q == 2 * a1 and P * Q == a1 * a1 - 4 * b1
    W = "MagicSquareOfSquares.E1Rank.Wc"
    G = "MagicSquareOfSquares.E1Rank.Good"
    RM = "LeanRank.RankZeroMaps"
    L = []
    L.append(f"/-! ### `({m}, {n})`: rank 0 of `Y² = X(X + {A})(X + {B})` along one 2-isogeny -/\n")
    L.append(f"theorem good1_{tag} : {G} ({a1} : ℚ) {b1} := ⟨by norm_num, by norm_num⟩\n")
    L.append(f"theorem curve_{tag}_eq : curve ({-A}) ({-B}) = {W} ({a1} : ℚ) {b1} := by\n"
             f"  ext <;> simp only [curve, {W}] <;> norm_num\n")
    L.append(f"/-- The image of the 2-isogeny with kernel `(0, 0)` is `Y² = X(X − {ce2})(X − {ce3})`. -/\n"
             f"theorem curve2_{tag}_eq : curve {ce2} {ce3} = {W} (-2 * ({a1} : ℚ)) (({a1} : ℚ) ^ 2 - 4 * {b1}) := by\n"
             f"  ext <;> simp only [curve, {W}] <;> norm_num\n")
    L.append(f"/-- `E(ℚ)` is finite for `E : Y² = X(X + {A})(X + {B})`: `E → E'` by the 2-isogeny `φ` of `E1RankGlue`\n"
             f"(kernel `(0, 0)`), `E'(ℚ)` finite by `finrank_{tag}_iso`, and `ψ ∘ φ = 2` (`RankZeroMaps.finite_of_isog`). -/\n"
             f"theorem finite_{tag} : Finite (curve ({-A}) ({-B})).Point := by\n"
             f"  have hC : Finite (curve {ce2} {ce3}).Point :=\n"
             f"    {RM}.finite_of_finrank (by decide) (by decide) (by decide) finrank_{tag}_iso\n"
             f"  rw [curve2_{tag}_eq] at hC\n"
             f"  have hW1 : Finite ({W} ({a1} : ℚ) {b1}).Point := {RM}.finite_of_isog good1_{tag} hC\n"
             f"  rw [curve_{tag}_eq]\n"
             f"  exact hW1\n")
    L.append(f"/-- **`rank = 0`** for `Y² = X(X + {A})(X + {B})` (census pair `({m}, {n})`, curve `w·f0·f8`), along\n"
             f"one 2-isogeny from `finrank_{tag}_iso`. -/\n"
             f"theorem finrank_{tag} : Module.finrank ℤ (curve ({-A}) ({-B})).Point = 0 :=\n"
             f"  {RM}.finrank_eq_zero_of_finite finite_{tag}\n")
    return "\n".join(L) + "\n"


# a copy of gen_census_closure.section with the torsion step of CensusTorsion.lean
def section16(m, n):
    tag = f"{m}_{n}"
    a, b = m ** 4, n ** 4
    c = m * m * n * n
    N, pts = GC.torsion_points(m, n)
    if N != 8:
        return None, f"torsion {N}, not 8"
    disc = 16 * (a * b * (a - b)) ** 2
    cnt = [(q, GC.count_mod_p((a + b) % q, (a * b) % q, q)) for q in range(3, 60)
           if all(q % d for d in range(2, isqrt(q) + 1)) and disc % q]
    p, q2 = None, None
    for (q, Nq) in cnt:
        if Nq == 16:
            p = q
            break
    if p is None:
        # route (b): two primes whose point counts have gcd 8, so #E(Q) | 8
        best = None
        for i in range(len(cnt)):
            for j in range(i + 1, len(cnt)):
                if gcd(cnt[i][1], cnt[j][1]) == 8 and (best is None or cnt[j][0] < best[1][0]):
                    best = (cnt[i], cnt[j])
        if best is None:
            return None, "no prime p < 60 with 16 points and no two with gcd 8"
        (p, Np), (q2, Nq2) = best
    else:
        Np = 16
    R = c + a
    kR = isqrt(R)
    if q2 is None and kR * kR == R:
        return None, "r - e2 = m^2 (m^2 + n^2) is a square"
    A2, A4 = (a + b) % p, (a * b) % p
    assert GC.count_mod_p(A2, A4, p) == Np
    for (x, y) in pts:
        assert y * y == x * (x + a) * (x + b)
    pts = sorted(pts, key=lambda t: (t[1] != 0, abs(t[0]), t[0], -t[1]))
    xs = []
    for (x, _) in pts:
        if x not in xs:
            xs.append(x)
    finrank = (f"LeanRank.RankZeroCensus.finrank_{tag}" if (m, n) in GC.RUN3 else f"finrank_{tag}")
    L = []
    red = (f"reduction modulo {p} (16 points)" if q2 is None else
           f"reductions modulo {p} ({Np} points) and {q2} ({Nq2} points)")
    L.append(f"/-! ### `({m}, {n})`: `Y² = X(X + {a})(X + {b})`, {N} points, {red} -/\n")
    L.append(f"instance : (curve ({-a}) ({-b})).IsElliptic :=\n"
             f"  LeanRank.RankZeroGen.isElliptic (by decide) (by decide) (by decide)\n")
    L.append(f"instance : Fact (Nat.Prime {p}) := ⟨by norm_num⟩\n")
    L.append(f"instance : (redCurve (intPrime {p}) (W₀ {a} {b})).IsElliptic :=\n"
             f"  redCurve_isElliptic {p} {a} {b} (by norm_num)\n")
    L.append(f"/-- `Y² = X³ + {a + b}X² + {a * b}X` modulo `{p}`. -/\n"
             f"def Ep_{tag} : WeierstrassCurve (ZMod {p}) := ⟨0, {A2}, 0, {A4}, 0⟩\n")
    L.append(f"theorem base_{tag} :\n"
             f"    (((W₀ {a} {b}).toAffine ⁄ (ZMod {p})) : WeierstrassCurve _).toAffine =\n"
             f"      Ep_{tag}.toAffine := by\n  ext <;> decide +kernel\n")
    L.append(f"/-- The reduction modulo `{p}` has `{Np}` points. -/\n"
             f"theorem cardp_{tag} : Fintype.card Ep_{tag}.toAffine.Point = {Np} := by decide +kernel\n")
    if q2 is None:
        L.append(f"/-- `#E(ℚ) ≤ 8` (`CensusTorsion.card_le_eight`: `#E(ℚ) ∣ 16`, and no point of order 8). -/\n"
                 f"theorem fin_card_le_{tag} :\n"
                 f"    Finite (curve ({-a}) ({-b})).Point ∧ Nat.card (curve ({-a}) ({-b})).Point ≤ {N} := by\n"
                 f"  have h16 := card_le {p} {a} {b} (by norm_num) {finrank} Ep_{tag} base_{tag} cardp_{tag}\n"
                 f"  haveI := h16.1\n"
                 f"  exact ⟨h16.1, LeanRank.CensusTorsion.card_le_eight (by decide) (by decide) (by decide)\n"
                 f"    (LeanRank.CensusTorsion.card_dvd {p} {a} {b} (by norm_num) {finrank} Ep_{tag} base_{tag} cardp_{tag})\n"
                 f"    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))\n"
                 f"    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))\n"
                 f"    {c} (by norm_num)\n"
                 f"    (LeanRank.CensusTorsion.not_isSquare_between (N := {R}) (k := {kR}) (by norm_num) (by norm_num)\n"
                 f"      (by norm_num))\n"
                 f"    (LeanRank.CensusTorsion.not_isSquare_neg (by norm_num))⟩\n")
    else:
        B2, B4 = (a + b) % q2, (a * b) % q2
        assert GC.count_mod_p(B2, B4, q2) == Nq2
        L.append(f"instance : Fact (Nat.Prime {q2}) := ⟨by norm_num⟩\n")
        L.append(f"instance : (redCurve (intPrime {q2}) (W₀ {a} {b})).IsElliptic :=\n"
                 f"  redCurve_isElliptic {q2} {a} {b} (by norm_num)\n")
        L.append(f"/-- `Y² = X³ + {a + b}X² + {a * b}X` modulo `{q2}`. -/\n"
                 f"def Eq_{tag} : WeierstrassCurve (ZMod {q2}) := ⟨0, {B2}, 0, {B4}, 0⟩\n")
        L.append(f"theorem baseq_{tag} :\n"
                 f"    (((W₀ {a} {b}).toAffine ⁄ (ZMod {q2})) : WeierstrassCurve _).toAffine =\n"
                 f"      Eq_{tag}.toAffine := by\n  ext <;> decide +kernel\n")
        L.append(f"/-- The reduction modulo `{q2}` has `{Nq2}` points. -/\n"
                 f"theorem cardq_{tag} : Fintype.card Eq_{tag}.toAffine.Point = {Nq2} := by decide +kernel\n")
        L.append(f"/-- `#E(ℚ) ≤ 8`: `#E(ℚ)` divides `{Np}` and `{Nq2}` (`CensusTorsion.card_dvd`), whose gcd is `8`. -/\n"
                 f"theorem fin_card_le_{tag} :\n"
                 f"    Finite (curve ({-a}) ({-b})).Point ∧ Nat.card (curve ({-a}) ({-b})).Point ≤ {N} := by\n"
                 f"  have h1 := card_le {p} {a} {b} (by norm_num) {finrank} Ep_{tag} base_{tag} cardp_{tag}\n"
                 f"  haveI := h1.1\n"
                 f"  have d1 := LeanRank.CensusTorsion.card_dvd {p} {a} {b} (by norm_num) {finrank} Ep_{tag} base_{tag}\n"
                 f"    cardp_{tag}\n"
                 f"  have d2 := LeanRank.CensusTorsion.card_dvd {q2} {a} {b} (by norm_num) {finrank} Eq_{tag} baseq_{tag}\n"
                 f"    cardq_{tag}\n"
                 f"  exact ⟨h1.1, Nat.le_of_dvd (by norm_num)\n"
                 f"    ((Nat.dvd_gcd d1 d2).trans (by first | decide | norm_num))⟩\n")
    L.append(f"instance : Finite (curve ({-a}) ({-b})).Point := fin_card_le_{tag}.1\n")
    L.append(f"theorem card_le_{tag} : Nat.card (curve ({-a}) ({-b})).Point ≤ {N} := fin_card_le_{tag}.2\n")
    entries = ["0"] + [f".some {GC.lq(x)} {GC.lq(y)} (ns (by norm_num))" for (x, y) in pts]
    body = ",\n    ".join(entries)
    L.append(f"/-- The {N} points of `Y² = X(X + {a})(X + {b})`. -/\n"
             f"noncomputable def pts_{tag} : Fin {N} → (curve ({-a}) ({-b})).Point :=\n"
             f"  ![{body}]\n")
    L.append(f"theorem pts_{tag}_injective : Function.Injective pts_{tag} := by\n"
             f"  have : Function.Injective (key ∘ pts_{tag}) := by decide +kernel\n"
             f"  exact this.of_comp\n")
    L.append(f"/-- **`E(ℚ)` is exactly the {N} points `pts_{tag}`**, for "
             f"`E : Y² = X(X + {a})(X + {b})`. -/\n"
             f"theorem points_{tag} (P : (curve ({-a}) ({-b})).Point) : ∃ i, pts_{tag} i = P :=\n"
             f"  (pts_{tag}_injective.bijective_of_nat_card_le (by rw [Nat.card_fin]; exact card_le_{tag})).2 P\n")
    L.append(f"theorem card_{tag} : Nat.card (curve ({-a}) ({-b})).Point = {N} :=\n"
             f"  le_antisymm card_le_{tag} (by\n"
             f"    have := Nat.card_le_card_of_injective _ pts_{tag}_injective\n"
             f"    rwa [Nat.card_fin] at this)\n")
    plist = ", ".join(f"({GC.lq(x)}, {GC.lq(y)})" for (x, y) in pts)
    L.append(f"/-- **The affine rational points of `Y² = X(X + {a})(X + {b})`.** -/\n"
             f"theorem affine_{tag} {{x y : ℚ}} (h : y ^ 2 = x * (x + {a}) * (x + {b})) :\n"
             f"    (x, y) ∈ ([{plist}] : List (ℚ × ℚ)) := by\n"
             f"  obtain ⟨i, hi⟩ := points_{tag} (.some x y (ns (by push_cast; linear_combination h)))\n"
             f"  have hk := congrArg key hi\n"
             f"  fin_cases i <;> simp [pts_{tag}, key] at hk <;> obtain ⟨rfl, rfl⟩ := hk <;> simp\n")
    cases = []
    for (x, y) in pts:
        kind, data = GC.tau_case(m, n, x)
        if kind == "zero":
            cases.append("exact Or.inl (tau_zero (by norm_num) h)")
        elif kind == "one":
            cases.append("exact Or.inr (tau_one (by norm_num) h)")
        elif kind == "neg":
            cases.append("exact (tau_neg (by norm_num) h (by norm_num)).elim")
        else:
            Nn, k, Q = data
            cases.append(f"exact (tau_nonsq (by norm_num) h (N := {Nn}) (k := {k}) (Q := {Q})"
                         f" (by norm_num) (by norm_num) (by norm_num)).elim")
    pat = " | ".join(["⟨h, -⟩"] * len(pts))
    L.append(f"/-- **`{m * m} + {n * n}τ²` and `{n * n} + {m * m}τ²` are both squares of rationals only for "
             f"`τ ∈ {{0, 1, −1}}`** (curve `w·f0·f8`, `w = τ²`, of the census pair `({m}, {n})`). -/\n"
             f"theorem tau_{tag} {{τ r0 r8 : ℚ}} (h0 : r0 ^ 2 = {m * m} + {n * n} * τ ^ 2)\n"
             f"    (h8 : r8 ^ 2 = {n * n} + {m * m} * τ ^ 2) : τ = 0 ∨ τ = 1 ∨ τ = -1 := by\n"
             f"  have hE : ({c} * τ * r0 * r8) ^ 2 =\n"
             f"      ({c} * τ ^ 2) * (({c} * τ ^ 2) + {a}) * (({c} * τ ^ 2) + {b}) := by\n"
             f"    have e : ({c} * τ * r0 * r8) ^ 2 = {c} ^ 2 * τ ^ 2 * r0 ^ 2 * r8 ^ 2 := by ring\n"
             f"    rw [e, h0, h8]; ring\n"
             f"  have hx := affine_{tag} hE\n"
             f"  simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hx\n"
             f"  rcases hx with {pat}\n" +
             "".join(f"  · {s}\n" for s in cases))
    L.append(f"/-- **No magic square of squares at the ratio `{m} : {n}`.** In a 3×3 magic square of the\n"
             f"squares of nine integers `a b c / d e f / g h i` (any signs, magic sum `T`) with\n"
             f"`b² ≠ d²` and `b² ≠ f²`, the edge roots do not satisfy `(b + d) : (h + f) = {m} : {n}`. -/\n"
             f"theorem ratio_ne_{tag} {{a b c d e f g h i T : ℤ}}\n"
             f"    (r₁ : a ^ 2 + b ^ 2 + c ^ 2 = T) (r₂ : d ^ 2 + e ^ 2 + f ^ 2 = T)\n"
             f"    (r₃ : g ^ 2 + h ^ 2 + i ^ 2 = T) (c₁ : a ^ 2 + d ^ 2 + g ^ 2 = T)\n"
             f"    (c₂ : b ^ 2 + e ^ 2 + h ^ 2 = T) (c₃ : c ^ 2 + f ^ 2 + i ^ 2 = T)\n"
             f"    (dg : a ^ 2 + e ^ 2 + i ^ 2 = T) (ad : c ^ 2 + e ^ 2 + g ^ 2 = T)\n"
             f"    (hbd : b ^ 2 ≠ d ^ 2) (hbf : b ^ 2 ≠ f ^ 2) : (b + d) * {n} ≠ (h + f) * {m} := by\n"
             f"  have := ratio_ne_of_tau (m := {m}) (n := {n}) (by norm_num) (by norm_num)\n"
             f"    (fun τ r0 r8 h0 h8 => tau_{tag} (τ := τ) (r0 := r0) (r8 := r8)\n"
             f"      (by push_cast at h0; linear_combination h0)\n"
             f"      (by push_cast at h8; linear_combination h8))\n"
             f"    r₁ r₂ r₃ c₁ c₂ c₃ dg ad hbd hbf\n"
             f"  exact_mod_cast this\n")
    return "\n".join(L) + "\n", dict(m=m, n=n, N=N, p=p if q2 is None else f"{p} ({Np}) and {q2} ({Nq2})", pts=pts, torsion16=True)



def emit_mss(m, n):
    tag = f"{m}_{n}"
    return (f"/-- **No magic square of nine distinct squares (main library's `IsMSS`) has edge ratio `{m} : {n}`.** -/\n"
            f"theorem no_mss_{tag} {{a b c d e f g h i T : ℤ}} (hs : IsMSS a b c d e f g h i T)\n"
            f"    (hd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :\n"
            f"    (b + d) * {n} ≠ (h + f) * {m} := by\n"
            f"  obtain ⟨r₁, r₂, r₃, c₁, c₂, c₃, dg, ad⟩ := CensusClosureMSS.lines hs\n"
            f"  obtain ⟨hbd, hbf⟩ := CensusClosureMSS.bd_bf_of_nodup hd\n"
            f"  exact ratio_ne_{tag} r₁ r₂ r₃ c₁ c₂ c₃ dg ad hbd hbf\n\n")


def head(B, pairs, ratios):
    plist = ", ".join(f"({m},{n})" for m, n in pairs)
    rlist = ", ".join(f"({m},{n})" for m, n in ratios)
    return f'''import LeanRank.RankZeroNode
import LeanRank.CensusClosure
import LeanRank.CensusClosureMSS

/-!
# Census closures by the curve `w·f0·f8`, batch {B} (generated)

Written by an AI model (k7, run 17); not read by a person.  Generated by
`scripts/gen_census_closure_rows.py` (untrusted, pure Python); Lean re-checks everything.  Second proofs of
closures that the census already counts (tier B, PARI); no count changes.

For each pair `(m, n)` of {plist}: `rank = 0` for `E : Y² = X(X + m⁴)(X + n⁴)` by a rows certificate
(`finrank_m_n`, `RankZeroNode.finrank_eq_zero_of_rows₂`); then, as in `CensusClosure.lean` (the same generator
functions): `E(ℚ)` is exactly the listed points (`points_m_n`, torsion by reduction modulo `p`), `tau_m_n`
(`m² + n²τ²` and `n² + m²τ²` both squares only for `τ ∈ {{0, 1, −1}}`) and `ratio_ne_m_n`; `ratio_ne_M_N` for each
partner `(m + n) : (m − n)` not in the list; and `no_mss_m_n` for the main library's `IsMSS` with nine distinct
entries (the link of `CensusClosureMSS.lean`).  The ratios excluded: {rlist}.
-/

open WeierstrassCurve WeierstrassCurve.Affine IsDedekindDomain IsDedekindDomain.HeightOneSpectrum
open LeanRank.RankZeroGen LeanRank.RankZeroIsog LeanRank.CensusClosure
open LeanRank.RankZero (intPrime intPrime_asIdeal residueZModAlgEquiv int_sq_of_rat_sq)
open MagicSquareOfSquares

namespace LeanRank.CensusRows{B}

'''


def partner_names(text):
    """Review r17o, G4 (run 17, i17i): a certificate pair (m, n) with m > 1000 is not a census pair but the partner
    (m + n) : (m - n), in lowest terms, of one; say so in the docstrings (comments only; the Lean is unchanged)."""
    import re

    def name(mo):
        m, n = int(mo.group(1)), int(mo.group(2))
        if m <= 1000:
            return mo.group(0)
        g = gcd(m + n, m - n)
        return f"pair `({m}, {n})`, the partner of the census pair `({(m + n) // g}, {(m - n) // g})`"
    return re.sub(r"census pair `\((\d+), (\d+)\)`", name, text)


def main():
    global LMAX
    args = sys.argv[1:]
    if args and args[0].startswith("--lmax="):
        LMAX = int(args[0].split("=", 1)[1])
        args = args[1:]
    B, path = args[0], args[1]
    req = []
    for s in args[2:]:
        if s.endswith(":i") or s.endswith(":j"):
            req.append((tuple(map(int, s[:-2].split(","))), s[-1]))
        elif ":" in s:
            pq, sw = s.split(":"); req.append((tuple(map(int, pq.split(","))), int(sw)))
        else:
            req.append((tuple(map(int, s.split(","))), None))
    certs = []
    for ((m, n), sw) in req:
        if sw in ("i", "j"):
            M, N = (m + n) // 2, (m - n) // 2
            P, Q = (m * m + n * n) ** 2, (m * m - n * n) ** 2
            best, why = None, []
            cand = [(4 * M ** 4, 4 * N ** 4), (4 * N ** 4, 4 * M ** 4)] if sw == "i" else [(P, Q), (Q, P)]
            for (e2, e3) in cand:
                c, err = rows_cert_e(e2, e3, m=m, n=n)
                if c is None:
                    why.append(err); continue
                c['iso'] = sw
                if best is None or c['cost'] < best['cost']:
                    best = c
            if best is None:
                print(f"({m},{n}): REFUSED (isogenous curve: {'; '.join(why)})", file=sys.stderr)
                return 1
            print(f"({m},{n}) iso: cost {best['cost']} steps", file=sys.stderr)
            certs.append(best)
            continue
        opts = [sw] if sw is not None else [0, 1]
        best, why = None, []
        for s in opts:
            c, err = rows_cert(m, n, bool(s))
            if c is None:
                why.append(f"s={s}: {err}"); continue
            if best is None or c['cost'] < best['cost']:
                best = c
        if best is None:
            print(f"({m},{n}): REFUSED ({'; '.join(why)})", file=sys.stderr)
            return 1
        print(f"({m},{n}): s={int(best['swap'])} cost {best['cost_x']} + {best['cost_r']} = {best['cost']} steps; "
              f"good1 {best['g1']}, good {best['good']}", file=sys.stderr)
        certs.append(best)
    pairs = [(c['m'], c['n']) for c in certs]
    body, infos = [], []
    mods = sorted({T[2] for c in certs for T in c['rtests'] + c['xtests'] if T[0] == 'tab'})
    for M in mods:
        body.append(f"/-- The squares modulo `{M}`. -/\ndef tsq{M} : List ℤ := {sqs(M)}\n\n")
    for c in certs:
        body.append(emit_cert(c))
        if c.get('iso'):
            body.append((isog_chain if c['iso'] == 'i' else isog_chain1)(c['m'], c['n'], c['e2'], c['e3']))
        try:
            s, info = GC.section(c['m'], c['n'])
        except AssertionError:
            s, info = section16(c['m'], c['n'])
            if s is None:
                print(f"({c['m']},{c['n']}): REFUSED (torsion step: {info})", file=sys.stderr)
                return 1
        body.append(s)
        infos.append(info)
        print(f"({c['m']},{c['n']}): {info['N']} points, p = {info['p']}", file=sys.stderr)
    partners = []
    for (m, n) in pairs:
        P = GC.partner(m, n)
        if P not in pairs and P not in [q for q, _ in partners]:
            partners.append((P, (m, n)))
    if partners:
        body.append("/-! ### Partner ratios -/\n\n")
        for (P, (m, n)) in partners:
            txt, _ = GC.partner_section(m, n)
            body.append(txt)
    ratios = pairs + [P for P, _ in partners]
    body.append("/-! ### The main library's `IsMSS` -/\n\n")
    for (m, n) in ratios:
        body.append(emit_mss(m, n))
    rl = ", ".join(f"({m}, {n})" for m, n in ratios)
    cases = "\n".join(f"  · exact no_mss_{m}_{n} hs hd" for m, n in ratios)
    body.append(f"/-- The ratios of this batch. -/\ndef ratios : List (ℤ × ℤ) := [{rl}]\n\n"
                f"/-- **No `IsMSS` with nine distinct entries has edge ratio `(b + d) : (h + f)` in `ratios`.** -/\n"
                f"theorem no_mss_batch : ∀ p ∈ ratios, ∀ a b c d e f g h i T : ℤ,\n"
                f"    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →\n"
                f"      (b + d) * p.2 ≠ (h + f) * p.1 := by\n"
                f"  intro p hp a b c d e f g h i T hs hd\n"
                f"  simp only [ratios, List.mem_cons, List.not_mem_nil, or_false] at hp\n"
                f"  rcases hp with " + " | ".join(["rfl"] * len(ratios)) + "\n" + cases + "\n\n")
    body.append(f"end LeanRank.CensusRows{B}\n\n")
    ns = f"LeanRank.CensusRows{B}"
    for c in certs:
        tag = f"{c['m']}_{c['n']}"
        if c.get('iso'):
            for nm in [f"ci_{tag}_iso_check", f"c_{tag}_iso_rows", f"finrank_{tag}_iso", f"finite_{tag}"]:
                body.append(f"#print axioms {ns}.{nm}\n")
        for th in ["ci_", "c_", "finrank_", "points_", "card_", "affine_", "tau_", "ratio_ne_", "no_mss_"]:
            if c.get('iso') and th in ("ci_", "c_"):
                continue
            nm = {"ci_": f"ci_{tag}_check", "c_": f"c_{tag}_rows"}.get(th, th + tag)
            body.append(f"#print axioms {ns}.{nm}\n")
    for (P, _) in partners:
        body.append(f"#print axioms {ns}.ratio_ne_{P[0]}_{P[1]}\n#print axioms {ns}.no_mss_{P[0]}_{P[1]}\n")
    body.append(f"#print axioms {ns}.no_mss_batch\n")
    hd = head(B, pairs, ratios)
    if any(c.get("iso") for c in certs):
        hd = hd.replace("import LeanRank.RankZeroNode\n", "import LeanRank.RankZeroNode\nimport LeanRank.RankZeroMaps\n", 1)
        if any(c.get("iso") == "i" for c in certs):
            hd = hd.replace("by a rows certificate\n", "by a rows certificate\n(for the certificates named `…_iso`: on the 4-isogenous curve `Y² = X(X − 4M⁴)(X − 4N⁴)`,\n"
                            "`M, N = (m ± n)/2`, then along two 2-isogenies, `finite_m_n`) ", 1)
        else:
            hd = hd.replace("by a rows certificate\n", "by a rows certificate\n(for the certificates named `…_iso`: on the 2-isogenous curve `Y² = X(X − (m² + n²)²)(X − (m² − n²)²)`,\n"
                            "then along one 2-isogeny, `finite_m_n`) ", 1)
    if any(i.get("torsion16") for i in infos):
        hd = hd.replace("import LeanRank.RankZeroNode\n", "import LeanRank.RankZeroNode\nimport LeanRank.CensusTorsion\n", 1)
        hd = hd.replace("torsion by reduction modulo `p`)",
                        "torsion by reduction modulo `p`; for the curves whose reductions all have more points than\n"
                        "`E(ℚ)`, `CensusTorsion.card_le_eight` (one prime with `16` points) or `CensusTorsion.card_dvd` at two primes\n"
                        "whose counts have gcd `8`)", 1)
    open(path, "w").write(partner_names(hd + "".join(body)))
    print(f"total cost model: {sum(c['cost'] for c in certs)} steps; ratios {len(ratios)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
