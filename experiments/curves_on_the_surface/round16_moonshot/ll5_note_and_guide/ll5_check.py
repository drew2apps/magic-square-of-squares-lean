#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

ll5_check.py: exact checks for LL5_NOTE.md ("A local law at 5 for the tau-system").

Run from the repository root:   python3 -I experiments/research-pairing/ll5_note_and_guide/ll5_check.py
Pure Python 3 (no sympy, no PARI, no Sage); deterministic (fixed seed); about 1 minute.
It shares no code with local_law_2_5/ll_lib.py, with scripts/census/cover_descent or with review z42's scripts; it was
written from the definition in MagicSquareOfSquares/LocalLaw.lean (Passes, GSqF) and the proof in LL5_NOTE.md.

What "exact" means here.  iota is a square root of -1 in Z_5 (iota = 2 mod 5).  For a pair x + i y the two
components are x + iota y and x - iota y.  A residue a mod 5^K with v_5(a) < K has a determined valuation and a
determined leading digit; so for every 5-adic number congruent to it the statements "v is even" and "the unit part
is a square mod 5" are decided.  A residue with v_5(a) >= K decides nothing and is reported as undecided.

Sections (each prints counts; any failed check sets the last line to "# DIFFERS"):
  I   the identities and congruences used in the proof, on random residues mod 5^40 and exhaustively mod 5
  N   necessity: exhaustive, modulo 5 (cases A, B, C) and modulo 25 (case D, c = 1); and the Lean criterion
      (both components squares modulo 25, zero allowed) exhaustively over all primitive (m, n), (u, v) mod 25
  S   sufficiency: the six witness families of the proof, for every primitive (m, n) mod 5^5 with 25 | m^2+n^2;
      the role of the 5^(c+2) term in case D2, c = 2, chi(w) = chi(n); true square roots mod 5^40 (definition GSqF)
  T   an independent exhaustive decision (refinement of discs) of every class of P^1(Z/5^N), N = 1..5
  L   the 250 entries of the Lean table (LocalLawFiveTable.lean), recomputed in Python (not the Lean kernel)
  R   random integer ratios and random 5-adic approximations, c = v_5(m^2+n^2) up to 30
  C   controls: a wrong witness is refused; a wrong label gives a different law
"""
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[3]

OK = True
def check(cond, msg):
    global OK
    if not cond:
        OK = False
        print("  FAILED:", msg)
    return cond

# ---------------------------------------------------------------- 5-adic helpers
_IOTA = {}
def iota_mod(K):
    """the root of x^2 = -1 mod 5^K with x = 2 mod 5 (Newton)"""
    if K in _IOTA:
        return _IOTA[K]
    x = 2
    for k in range(2, K + 1):
        M = 5 ** k
        x = (x - (x * x + 1) * pow(2 * x, -1, M)) % M
    assert (x * x + 1) % 5 ** K == 0 and x % 5 == 2
    _IOTA[K] = x
    return x

def val(a, K):
    """v_5 of the residue a mod 5^K, capped at K (K means: not decided)"""
    a %= 5 ** K
    if a == 0:
        return K
    j = 0
    while a % 5 == 0:
        a //= 5
        j += 1
    return j

def chi_unit(a):
    r = a % 5
    assert r != 0
    return 1 if r in (1, 4) else -1

def chistar(a, K):
    """(valuation, character of the unit part) of a residue mod 5^K with valuation < K"""
    j = val(a, K)
    assert j < K
    return j, chi_unit((a % 5 ** K) // 5 ** j)

def forms(m, n, u, v):
    """the four pairs (real part, imaginary part): g0, g8, gL, gU of LocalLaw.lean"""
    return [(m * v, n * u), (n * v, -(m * u)),
            ((m + n) * (u - v), (m - n) * (u + v)), ((m - n) * (u - v), (m + n) * (u + v))]

def comps(m, n, u, v, io, K):
    """the eight components g0+, g0-, g8+, g8-, gL+, gL-, gU+, gU- mod 5^K"""
    M = 5 ** K
    out = []
    for (x, y) in forms(m, n, u, v):
        out.append((x + io * y) % M)
        out.append((x - io * y) % M)
    return out

LABEL_TAU = (-1, 1, 1, -1)          # (chi(d0), chi(d8), chi(dL), chi(dU)) for (2,1,1,7) and (2,1,14,2)

def status(cs, K, label=LABEL_TAU):
    """'W' (witness, with its sign s), 'D' (dead) or 'U' (undecided) for eight residues mod 5^K.
    Witness: all eight valuations < K and even, and chi* of the two components of form j equal to s*label[j]."""
    s = None
    undec = False
    for k, a in enumerate(cs):
        j = val(a, K)
        if j >= K:
            undec = True
            continue
        if j % 2 == 1:
            return 'D', None
        c = chi_unit((a % 5 ** K) // 5 ** j) * label[k // 2]
        if s is None:
            s = c
        elif s != c:
            return 'D', None
    if undec:
        return 'U', None
    return 'W', s

def primitive_pairs(M):
    return [(a, b) for a in range(M) for b in range(M) if a % 5 or b % 5]

# ---------------------------------------------------------------- section I
def section_I():
    print("I. identities and congruences of the proof")
    K = 40
    M = 5 ** K
    io = iota_mod(K)
    print("  iota mod 5^5 =", io % 3125, "(Lean: 2057); iota mod 25 =", io % 25, "(Lean: 7)")
    check(io % 3125 == 2057 and io % 25 == 7, "iota")
    rnd = random.Random(20261129)
    nid = 0
    for _ in range(2000):
        m, n, u, v = (rnd.randrange(M) for _ in range(4))
        e = (m - io * n) % M                      # eps = m - iota n   (no condition on m, n: identities)
        g = comps(m, n, u, v, io, K)
        want = [io * n * (u + v) + e * v, io * n * (v - u) + e * v,
                n * (u + v) - io * e * u, n * (v - u) + io * e * u,
                -2 * n * (1 + io) * v + e * ((1 + io) * u - (1 - io) * v),
                2 * n * (1 + io) * u + e * ((1 - io) * u - (1 + io) * v),
                2 * n * (io - 1) * u + e * ((1 + io) * u - (1 - io) * v),
                -2 * n * (io - 1) * v + e * ((1 - io) * u - (1 + io) * v)]
        check(all((a - b) % M == 0 for a, b in zip(g, want)), "eight expansions in eps")
        Pq = -2 * n * v + e * u + io * e * v
        Qq = 2 * n * v + e * u - io * e * v
        check((g[4] - (1 + io) * Pq) % M == 0 and (g[7] - (1 - io) * Qq) % M == 0, "gL+ = (1+i)P, gU- = (1-i)Q")
        # the swap (u, v) -> (v, u)
        h = comps(m, n, v, u, io, K)
        sw = [io * g[2], -io * g[3], -io * g[0], io * g[1], -g[5], -g[4], -g[7], -g[6]]
        check(all((a - b) % M == 0 for a, b in zip(h, sw)), "swap symmetry")
        # scaling
        c = rnd.randrange(M)
        check(all((a * c - b) % M == 0 for a, b in zip(g, comps(m, n, c * u, c * v, io, K))), "scaling of (u,v)")
        check(all((a * c - b) % M == 0 for a, b in zip(g, comps(c * m, c * n, u, v, io, K))), "scaling of (m,n)")
        nid += 1
    check(((1 - io) * pow(1 + io, -1, M) + io) % M == 0 and ((1 + io) * pow(1 - io, -1, M) - io) % M == 0,
          "(1-i)/(1+i) = -i")
    check(((1 + io) * (io - 1) + 2) % M == 0 and ((1 + io) ** 2 - 2 * io) % M == 0, "(1+i)(i-1) = -2, (1+i)^2 = 2i")
    print("  8 expansions, P, Q, the swap (u,v)->(v,u), both scalings: %d random residue quadruples mod 5^40" % nid)
    # congruences mod 5 used in cases A, B, C: exhaustive
    cnt = {"A": 0, "B": 0, "C": 0}
    for io5 in (2, 3):
        for (m, n) in primitive_pairs(5):
            for (u, v) in primitive_pairs(5):
                g = comps(m, n, u, v, io5, 1)
                if m % 5 == 0:
                    check((g[6] + g[4]) % 5 == 0 and (g[7] + g[5]) % 5 == 0, "A: gU = -gL")
                    check(not (g[4] == 0 and g[5] == 0), "A: gL+ and gL- not both 0")
                    cnt["A"] += 1
                elif n % 5 == 0:
                    check((g[6] - g[4]) % 5 == 0 and (g[7] - g[5]) % 5 == 0, "B: gU = gL")
                    check(not (g[4] == 0 and g[5] == 0), "B: gL+ and gL- not both 0")
                    cnt["B"] += 1
                elif (m * m - n * n) % 5 == 0:
                    e = 1 if (m - n) % 5 == 0 else -1
                    check((g[2] - e * g[1]) % 5 == 0 and (g[3] - e * g[0]) % 5 == 0, "C: g8(+-) = e g0(-+)")
                    check(not (g[0] == 0 and g[1] == 0), "C: g0+ and g0- not both 0")
                    cnt["C"] += 1
    print("  congruences of cases A, B, C modulo 5, both choices of iota: %d + %d + %d points, exhaustive"
          % (cnt["A"], cnt["B"], cnt["C"]))
    # labels and the base points at 4:3
    lab = lambda t: tuple(chi_unit(d) for d in t)
    check(lab((2, 1, 1, 7)) == LABEL_TAU and lab((2, 1, 14, 2)) == LABEL_TAU, "labels of tau+-")
    def gauss_is_square(x, y):
        return any(a * a - b * b == x and 2 * a * b == y for a in range(-20, 21) for b in range(-20, 21))
    f = forms(4, 3, 1, 1)
    g = forms(4, 3, -1, 1)
    check(all(gauss_is_square(d * x, d * y) for d, (x, y) in zip((2, 1, 1, 7), f)), "tau+ at 4:3, (1,1)")
    check(all(gauss_is_square(d * x, d * y) for d, (x, y) in zip((2, 1, 14, 2), g)), "tau- at 4:3, (-1,1)")
    print("  labels of (2,1,1,7) and (2,1,14,2) are (-,+,+,-); at 4:3 they are squares in Z[i] at (1,1), (-1,1)")

# ---------------------------------------------------------------- section N
def section_N():
    print("N. necessity (exhaustive)")
    # N1: modulo 5, all primitive (m, n) with 5 not dividing m^2+n^2, all primitive (u, v), both iota
    tot = dead = 0
    for io5 in (2, 3):
        for (m, n) in primitive_pairs(5):
            if (m * m + n * n) % 5 == 0:
                continue
            for (u, v) in primitive_pairs(5):
                st, _ = status(comps(m, n, u, v, io5, 1), 1)
                tot += 1
                dead += (st == 'D')
    print("  N1 modulo 5, 5 does not divide m^2+n^2: %d of %d points dead (16 pairs (m,n) x 24 points x 2 iota)"
          % (dead, tot))
    check(dead == tot == 768, "N1")
    # N2: modulo 25, 5 || m^2+n^2
    io = iota_mod(2)
    tot = dead = 0
    npairs = 0
    P25 = primitive_pairs(25)
    for (m, n) in P25:
        s2 = (m * m + n * n) % 25
        if s2 % 5 != 0 or s2 == 0:
            continue
        npairs += 1
        for (u, v) in P25:
            st, _ = status(comps(m, n, u, v, io, 2), 2)
            tot += 1
            dead += (st == 'D')
    print("  N2 modulo 25, 5 || m^2+n^2: %d pairs (m,n); %d of %d points dead" % (npairs, dead, tot))
    check(npairs == 160 and dead == tot == 160 * 600, "N2")
    # N3: the criterion of the Lean proof (cert25): both components of d_j*g_j are squares modulo 25 (0 allowed)
    sq25 = {(x * x) % 25 for x in range(25)}
    check(sorted(sq25) == [0, 1, 4, 6, 9, 11, 14, 16, 19, 21, 24], "squares mod 25")
    for name, D in (("tau+ (2,1,1,7)", (2, 1, 1, 7)), ("tau- (2,1,14,2)", (2, 1, 14, 2))):
        sols = 0
        bad = 0
        okpairs = set()
        for (m, n) in P25:
            good_mn = (m * m + n * n) % 25 == 0
            for (u, v) in P25:
                g = comps(m, n, u, v, 7, 2)
                if all((D[k // 2] * g[k]) % 25 in sq25 for k in range(8)):
                    sols += 1
                    okpairs.add((m, n))
                    if not good_mn:
                        bad += 1
        print("  N3 %s: 600 x 600 primitive (m,n), (u,v) mod 25; %d points pass the squares-mod-25 test, "
              "%d of them with 25 not dividing m^2+n^2; pairs (m,n) with a passing point: %d (of 40 with 25 | m^2+n^2)"
              % (name, sols, bad, len(okpairs)))
        check(bad == 0 and len(okpairs) == 40, "N3 " + name)

# ---------------------------------------------------------------- section S
def hand_witness(m, n, K, wrong=False):
    """the witness of LL5_NOTE.md section 3.3 for 25 | m^2+n^2; returns (u, v, s_expected, case name).
    wrong=True (control only): the recipe of the neighbouring case (the other eta when c >= 3, the other
    character of w when c = 2), which the proof says is not a witness."""
    M = 5 ** K
    io0 = iota_mod(K)
    r = (m * pow(n, -1, 5)) % 5
    assert r in (2, 3)
    io = io0 if r == 2 else (-io0) % M          # iota = m/n mod 5
    eta = 1 if r == 3 else -1                    # eta = chi(1 + iota)
    eps = (m - io * n) % M
    c = val(eps, K)
    assert c >= 2
    cn = chi_unit(n)
    flip = -1 if wrong else 1
    if c >= 3 and wrong:
        eta = -eta
    if eta == 1:
        s = -cn
        if c >= 3:
            return -49, 1, s, "D1 c>=3"
        w = eps // 25
        if chi_unit(w) == flip * cn:
            return -124, 1, s, "D1 c=2 chi(w)=chi(n)"
        d1 = (io * w * pow(n, -1, 125) + 50) % 125
        return 1 - 25 * d1, 1, s, "D1 c=2 chi(w)=-chi(n)"
    else:
        s = cn
        if c >= 3:
            return 1, 25, s, "D2 c>=3"
        w = eps // 25
        if chi_unit(w) == -flip * cn:
            return 1, 125, s, "D2 c=2 chi(w)=-chi(n)"
        v1 = (w * pow(2 * n, -1, 125) + 50) % 125
        return 1, 25 * v1, s, "D2 c=2 chi(w)=chi(n)"

def padic_sqrt(a, K):
    """r with r^2 = a mod 5^K, for a residue of even valuation < K whose unit part is a square mod 5"""
    M = 5 ** K
    a %= M
    j = val(a, K)
    assert j < K and j % 2 == 0
    b = a // 5 ** j
    r = 1 if b % 5 == 1 else 2
    assert (r * r - b) % 5 == 0
    for k in range(2, K + 1):
        Mk = 5 ** k
        r = (r - (r * r - b) * pow(2 * r, -1, Mk)) % Mk
    r = (r * 5 ** (j // 2)) % M
    assert (r * r - a) % M == 0
    return r

def true_gsq(D, m, n, u, v, K):
    """the definition GSqF of LocalLaw.lean, modulo 5^K: for each form, a, b with D x = a^2 - b^2, D y = 2ab,
    built from square roots of the two components; returns True if all four forms succeed"""
    M = 5 ** K
    io = iota_mod(K)
    for d, (x, y) in zip(D, forms(m, n, u, v)):
        cp = (d * (x + io * y)) % M
        cm = (d * (x - io * y)) % M
        for cc in (cp, cm):
            j = val(cc, K)
            if j >= K or j % 2 or chi_unit(cc // 5 ** j) != 1:
                return False
        rp, rm = padic_sqrt(cp, K), padic_sqrt(cm, K)
        a = ((rp + rm) * pow(2, -1, M)) % M
        b = ((rp - rm) * pow(2 * io, -1, M)) % M
        if (d * x - (a * a - b * b)) % M or (d * y - 2 * a * b) % M:
            return False
    return True

def section_S():
    print("S. sufficiency: the witness families of the proof")
    K = 5
    M = 5 ** K
    io0 = iota_mod(K)
    cases = {}
    vals = {}
    tot = good = 0
    maxval = 0
    for n in range(M):
        if n % 5 == 0:
            continue
        for r25 in (7, 18):
            m0 = (r25 * n) % 25
            for q in range(M // 25):
                m = m0 + 25 * q
                u, v, s, name = hand_witness(m, n, K)
                cs = comps(m, n, u, v, io0, K)
                st, sgot = status(cs, K)
                tot += 1
                ok = (st == 'W' and sgot == s and (u % 5 or v % 5))
                good += ok
                cases[name] = cases.get(name, 0) + 1
                if st == 'W':
                    maxval = max(maxval, max(val(a, K) for a in cs))
                    vals.setdefault(name, set()).add(tuple(sorted((val(a, K) for a in cs), reverse=True)))
    print("  all primitive (m, n) mod 5^5 with 25 | m^2+n^2: %d pairs; witness of the proof valid (all eight "
          "components decided mod 5^5, even valuation, characters s*(-,+,+,-) with the stated s): %d" % (tot, good))
    for k in sorted(cases):
        print("    %-26s %7d pairs; valuations of the eight components (sorted): %s"
              % (k, cases[k], " or ".join(str(list(t)) for t in sorted(vals[k]))))
    print("  largest valuation of a component at a witness:", maxval)
    check(tot == good == 625000 and maxval == 4, "S1")
    # the hard case: the 5^(c+2) term
    io = io0                                    # eta = -1 means iota = 2 mod 5 = io0
    tot = flip = lead = qlead = 0
    alt = 0
    for t in range(M):
        if (t * t + 1) % 25 or t % 5 != 2:
            continue
        for n in (1, 2, 3, 4):                   # the four unit classes of n mod 5, the same ratio class
            mm = (t * n) % M
            eps = (mm - io * n) % M
            if val(eps, K) != 2:
                continue
            ww = eps // 25
            if chi_unit(ww) != chi_unit(n):
                continue
            v1 = (ww * pow(2 * n, -1, 125) + 50) % 125
            Pfull = (25 * (ww - 2 * n * v1 + 25 * io * ww * v1)) % M
            Ptrunc = (25 * (ww - 2 * n * v1)) % M
            Qfull = (25 * (ww + 2 * n * v1 - 25 * io * ww * v1)) % M
            tot += 1
            jf, cf = chistar(Pfull, K)
            jt, ct = chistar(Ptrunc, K)
            jq, cq = chistar(Qfull, K)
            lead += (jf == 4 and (Pfull // 625 - 2 * n) % 5 == 0 and cf == -chi_unit(n))
            flip += (jt == 4 and (Ptrunc // 625 + 4 * n) % 5 == 0 and ct == chi_unit(n))
            qlead += (jq == 2 and (Qfull // 25 - 2 * ww) % 5 == 0 and cq == -chi_unit(n))
            # shifts 0, 25: dead; 50, 100: witness; 75: P has valuation >= 5, not decided modulo 5^5
            res = []
            for sh in (0, 25, 50, 75, 100):
                v1b = (ww * pow(2 * n, -1, 125) + sh) % 125
                st, _ = status(comps(mm, n, 1, 25 * v1b, io0, K), K)
                res.append(st)
            alt += (res == ['D', 'D', 'W', 'U', 'W'])
    print("  case D2, c = 2, chi(w) = chi(n) (classes t mod 5^5, n = 1, 2, 3, 4): %d cases;" % tot)
    print("    P/5^4 = 2n mod 5 and chi*(P) = -chi(n): %d;  Q/25 = 2w mod 5 and chi*(Q) = -chi(n): %d" % (lead, qlead))
    print("    with the term 25*iota*w*v' dropped, P/5^4 = -4n mod 5 and the character is chi(n) (wrong): %d" % flip)
    print("    shifts v' = w/(2n) + {0,25,50,75,100}: dead, dead, witness, undecided mod 5^5, witness: %d" % alt)
    check(tot > 0 and lead == qlead == flip == alt == tot, "S2 hard case")
    # true square roots: the definition GSqF modulo 5^40, for tau+ and tau-, on the 250 classes (t, 1)
    K2 = 40
    tot = good = 0
    for t in range(M):
        if (t * t + 1) % 25:
            continue
        u, v, s, _ = hand_witness(t, 1, K)
        if s == -1:
            u, v = 2 * u, 2 * v                  # scale by a non-residue unit
        for D in ((2, 1, 1, 7), (2, 1, 14, 2)):
            tot += 1
            good += true_gsq(D, t, 1, u, v, K2)
    print("  definition GSqF with explicit a, b modulo 5^40 at the (rescaled) witness, tau+ and tau-, "
          "250 classes (t, 1): %d of %d" % (good, tot))
    check(tot == good == 500, "S3")
    # the simpler alternatives mentioned in the note
    tot = good = 0
    for t in range(M):
        if (t * t + 1) % 25:
            continue
        u, v, s, name = hand_witness(t, 1, K)
        if name == "D1 c=2 chi(w)=chi(n)":
            st, sg = status(comps(t, 1, 1, 1, io0, K), K)
        elif name == "D2 c=2 chi(w)=-chi(n)":
            st, sg = status(comps(t, 1, 1, 0, io0, K), K)
        else:
            continue
        tot += 1
        good += (st == 'W' and sg == s)
    print("  alternatives (1,1) for D1, c=2, chi(w)=chi(n) and (1,0) for D2, c=2, chi(w)=-chi(n): %d of %d classes"
          % (good, tot))
    check(tot == good and tot > 0, "S4")

# ---------------------------------------------------------------- section T
def decide_class(m, n, N, io, label=LABEL_TAU):
    """exhaustive decision for all ratios congruent to (m : n) mod 5^N, by refinement of discs of (u : v).
    returns 'pass' (a witness disc: every ratio of the class passes), 'fail' (every disc dead: every ratio of
    the class fails) or 'undecided' (at depth N)."""
    undec = False
    stack = [(t, 1, 1) for t in range(5)] + [(0, 0, 1)]   # (t0, chart, depth); chart 1: (t,1), chart 0: (1,t)
    while stack:
        t0, chart, k = stack.pop()
        u, v = (t0, 1) if chart else (1, t0)
        st, _ = status(comps(m, n, u, v, io, k), k, label)
        if st == 'W':
            return 'pass'
        if st == 'U':
            if k == N:
                undec = True
            else:
                stack.extend((t0 + a * 5 ** k, chart, k + 1) for a in range(5))
    return 'undecided' if undec else 'fail'

def classes_P1(N):
    M = 5 ** N
    return [(t, 1) for t in range(M)] + [(1, 5 * t) for t in range(M // 5)]

def section_T():
    print("T. independent exhaustive decision of P^1(Z/5^N) by refinement of discs (own code)")
    want_undec = {1: 2, 2: 2, 3: 4, 4: 20, 5: 0}
    for N in range(1, 6):
        io = iota_mod(N)
        res = {'pass': 0, 'fail': 0, 'undecided': 0}
        wrong = 0
        cl = classes_P1(N)
        for (m, n) in cl:
            r = decide_class(m, n, N, io)
            res[r] += 1
            rule = (m * m + n * n) % 25 == 0 if N >= 2 else None
            if r == 'pass' and rule is False:
                wrong += 1
            if r == 'fail' and (rule is True or (N == 1 and (m * m + n * n) % 5 == 0)):
                wrong += 1
        print("  N = %d: %5d classes: pass %4d, fail %4d, undecided %3d; decided classes against the rule: %d"
              % (N, len(cl), res['pass'], res['fail'], res['undecided'], wrong))
        check(wrong == 0 and res['undecided'] == want_undec[N], "T level %d" % N)
        if N == 5:
            check(res['pass'] == 250 and res['fail'] == 3500 and len(cl) == 3750, "T level 5 counts")

# ---------------------------------------------------------------- section L
def section_L():
    print("L. the Lean table (MagicSquareOfSquares/LocalLawFiveTable.lean), recomputed in Python")
    src = (ROOT / "MagicSquareOfSquares" / "LocalLawFiveTable.lean").read_text(encoding="utf-8")
    rows = [tuple(int(x) for x in mm.group(1).split(",")) for mm in re.finditer(r"⟨([0-9, ]+)⟩", src)]
    rows = [r for r in rows if len(r) == 11]
    M = 3125
    io = 2057
    D = (2, 1, 1, 7)
    good = 0
    ts = set()
    kinds = {"u, v units": 0, "5 | v": 0, "5 | u": 0}
    shape = 0
    for (t, u, v, *rs) in rows:
        g = comps(t, 1, u, v, io, 5)
        ok = (u % 5 != 0 or v % 5 != 0)
        for k in range(8):
            ok = ok and (D[k // 2] * g[k] - rs[k] ** 2) % M == 0 and rs[k] % 125 != 0
        good += ok
        ts.add(t)
        kinds["5 | v" if v % 5 == 0 else ("5 | u" if u % 5 == 0 else "u, v units")] += 1
        # the proof: unit points need eta = +1 (t = 3 mod 5) and u = +-v mod 5; points with 5 | uv need eta = -1
        if t % 5 == 3:
            shape += (u % 5 != 0 and v % 5 != 0 and (u * u - v * v) % 5 == 0)
        else:
            shape += ((u * v) % 5 == 0)
    want = {t for t in range(M) if (t * t + 1) % 25 == 0}
    print("  %d entries; EntryOk recomputed: %d; the t of the table = the 250 classes with 25 | t^2+1: %s"
          % (len(rows), good, ts == want))
    print("  kinds of point in the table:", ", ".join("%s: %d" % kv for kv in sorted(kinds.items())))
    print("  shape predicted by the proof (t = 3 mod 5: u = +-v mod 5, units; t = 2 mod 5: 5 | uv): %d of %d entries"
          % (shape, len(rows)))
    check(len(rows) == 250 and good == 250 and ts == want and shape == 250, "L")

# ---------------------------------------------------------------- section R
def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def section_R():
    print("R. random ratios")
    rnd = random.Random(5)
    io5 = iota_mod(5)
    K = 40
    M = 5 ** K
    ioK = iota_mod(K)
    # R1: random coprime integers, either sign, zero allowed
    tot = agree = passes = 0
    seen = set()
    while tot < 3000:
        m, n = rnd.randrange(-10 ** 9, 10 ** 9), rnd.randrange(-10 ** 9, 10 ** 9)
        if gcd(m, n) != 1 or (m, n) in seen:
            continue
        seen.add((m, n))
        rule = (m * m + n * n) % 25 == 0
        r = decide_class(m % 3125, n % 3125, 5, io5)
        tot += 1
        passes += rule
        agree += (r == ('pass' if rule else 'fail'))
    print("  R1 %d distinct random coprime integer pairs, |m|, |n| < 10^9: exact decision = rule in %d (%d pass)"
          % (tot, agree, passes))
    check(tot == agree, "R1")
    # R2: integers forced near the bad locus: m = (iota mod 5^c) n + 5^c w, c = 1..12
    tot = agree = wit = npass = 0
    seen = set()
    while tot < 3000:
        c = rnd.randrange(1, 13)
        n = rnd.randrange(1, 10 ** 6)
        if n % 5 == 0:
            continue
        sgn = rnd.choice((1, -1))
        w = rnd.randrange(1, 10 ** 6)
        if w % 5 == 0:
            continue
        m = (sgn * iota_mod(c + 3) * n + 5 ** c * w) % 5 ** (c + 3) + 5 ** (c + 3) * rnd.randrange(0, 50)
        if gcd(m, n) != 1 or (m, n) in seen:
            continue
        seen.add((m, n))
        cc = val(m * m + n * n, 60)
        if cc != c:
            continue
        rule = c >= 2
        r = decide_class(m % 3125, n % 3125, 5, io5)
        tot += 1
        agree += (r == ('pass' if rule else 'fail'))
        if rule:
            npass += 1
            u, v, s, _ = hand_witness(m % M, n % M, K)
            if s == -1:
                u, v = 2 * u, 2 * v
            wit += true_gsq((2, 1, 1, 7), m, n, u, v, K) and true_gsq((2, 1, 14, 2), m, n, u, v, K)
    print("  R2 %d distinct coprime integer pairs with v_5(m^2+n^2) = c, c = 1..12: exact decision = rule in %d; "
          "witness of the proof with true square roots mod 5^40 (both tuples): %d of %d passing" % (tot, agree, wit, npass))
    check(tot == agree and wit == npass, "R2")
    # R3: 5-adic approximations mod 5^40 with c up to 30 (and c = infinity: m = iota n exactly mod 5^40)
    tot = wit = 0
    for i in range(2000):
        c = rnd.choice(list(range(2, 31)) + [40])
        n = rnd.randrange(M)
        if n % 5 == 0:
            n += 1
        w = rnd.randrange(M)
        if w % 5 == 0:
            w += 1
        sgn = rnd.choice((1, -1))
        m = (sgn * ioK * n + (5 ** c * w if c < 40 else 0)) % M
        u, v, s, _ = hand_witness(m, n, K)
        if s == -1:
            u, v = 2 * u, 2 * v
        tot += 1
        wit += true_gsq((2, 1, 1, 7), m, n, u, v, K) and true_gsq((2, 1, 14, 2), m, n, u, v, K)
    print("  R3 %d random 5-adic approximations (m, n) mod 5^40 with v_5(m - (+-iota) n) = c, c in 2..30 or "
          "m = +-iota n mod 5^40: witness of the proof with true square roots mod 5^40: %d" % (tot, wit))
    check(tot == wit, "R3")

# ---------------------------------------------------------------- section C
def section_C():
    print("C. controls (the checks can fail)")
    K = 5
    io0 = iota_mod(K)
    # C1: wrong witnesses are refused: the recipe of the neighbouring case is dead in every class
    tot = ref = 0
    for t in range(3125):
        if (t * t + 1) % 25:
            continue
        u2, v2, _, _ = hand_witness(t, 1, K, wrong=True)
        st, _ = status(comps(t, 1, u2, v2, io0, K), K)
        tot += 1
        ref += (st == 'D')
    print("  C1 the recipe of the neighbouring case (other eta for c >= 3, other character of w for c = 2) is dead: "
          "%d of %d classes" % (ref, tot))
    check(ref == tot == 250, "C1")
    # C2: the trivial label (+,+,+,+) follows another law (LOCAL_LAW.md section 6: 25 | mn or 25 | m^2 - n^2)
    res = {}
    wrong = 0
    for (m, n) in classes_P1(5):
        r = decide_class(m, n, 5, io0, (1, 1, 1, 1))
        rule = (m * n) % 25 == 0 or (m * m - n * n) % 25 == 0
        res[r] = res.get(r, 0) + 1
        wrong += (r != ('pass' if rule else 'fail'))
    print("  C2 label (+,+,+,+) on P^1(Z/5^5): %s; against '25 | mn or 25 | m^2-n^2': %d differ"
          % (", ".join("%s %d" % kv for kv in sorted(res.items())), wrong))
    check(wrong == 0 and res.get('pass', 0) == 500, "C2")
    # C3: the status function refuses an odd valuation and a wrong character
    check(status([1, 1, 1, 1, 1, 1, 1, 1], 3)[0] == 'D', "C3a")
    check(status([2, 2, 1, 1, 1, 1, 2, 2], 3) == ('W', 1), "C3b")
    check(status([1, 1, 2, 2, 2, 2, 1, 1], 3) == ('W', -1), "C3c")
    check(status([2, 2, 1, 1, 5, 1, 2, 2], 3)[0] == 'D', "C3d")
    check(status([2, 2, 1, 1, 125, 1, 2, 2], 3)[0] == 'U', "C3e")
    check(status([2, 2, 1, 1, 25, 1, 2, 2], 3) == ('W', 1), "C3f")
    print("  C3 six unit tests of the status function")

def main():
    section_I()
    section_N()
    section_S()
    section_T()
    section_L()
    section_R()
    section_C()
    print("# matches" if OK else "# DIFFERS")
    return 0 if OK else 1

if __name__ == "__main__":
    sys.exit(main())
