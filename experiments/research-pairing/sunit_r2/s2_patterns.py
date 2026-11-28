"""Written by an AI model, not read by a person.

Enumerates the supports of the two-prime equation of SUNIT_R2.md and applies the closing rules proved there.
Run from the repository root (a few seconds):
    python3 -I experiments/research-pairing/sunit_r2/s2_patterns.py

A support is a multiset of three non-zero vectors v_x = (alpha_x, beta_x) modulo sign, normalised to alpha >= 0
(and beta > 0 if alpha = 0), with max alpha = k and max |beta| = l (primitive configuration, e = p^k q^l).
The equation is  sum_x eps_x sin(alpha_x theta + beta_x phi) = 0.

Step U (first ultrametric step): at least two vectors with alpha = k and at least two with |beta| = l.
Shapes of the supports that pass U (the script asserts that there is no other):
  2c  two equal vectors;
  2a  "four corners": (k, l) and (k, -l) and a third vector c;
  2b  exactly one corner (k, +-l), one vector (k, beta_b) with |beta_b| < l, one vector (alpha_c, +-l), alpha_c < k.
Rules (each proved in SUNIT_R2.md; the letter is the status printed):
  C  shape 2c: closed (five squares in arithmetic progression, or a degenerate cancellation).
  L  +-v_a +- v_b +- v_c = 0 for some signs: closed (product formula).
  F  v_i +- v_j = +-2 v_k: closed (Fermat: no three squares in AP with a square common difference).
  I  shape 2b with 4 g h >= u u': closed (the two divisibilities give contradictory inequalities).
  P  shape 2a, c = (alpha, 0), equation 2 sin(k theta) cos(l phi) = +- sin(alpha theta): closed unless
     2k/alpha is a quotient of odd integers N/D with N = +-D (mod 32)  [2-adic]; mirrored for c = (0, beta).
  Q  shape 2a, c = (alpha, 0), equation 2 cos(k theta) sin(l phi) = +- sin(alpha theta): closed if
     alpha/gcd(k, alpha) is odd  [Fermat: x^4 - y^4 = z^2]; mirrored for c = (0, beta).
  E  shape 2a, c = (2, 0), k = 3, equation 2 cos(3 theta) sin(l phi) = +- sin(2 theta): closed (the curve
     v^2 = 16c^4 - 23c^2 + 8 has rank 0 and six rational points, all with c = +-1 or at infinity; PARI); mirrored.
  O  open.
In shape 2a the equation has two types (eps_a = eps_b: "sin-cos"; eps_a = -eps_b: "cos-sin"); the status of a
support is the pair of statuses.  In the other shapes the rules do not depend on the signs.
"""
import sys
import itertools
from math import gcd
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from s2lib import half_plane  # noqa: E402


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def rule_L(vs):
    a, b, c = vs
    for sb in (1, -1):
        for sc in (1, -1):
            if (a[0] + sb * b[0] + sc * c[0], a[1] + sb * b[1] + sc * c[1]) == (0, 0):
                return True
    return False


def rule_F(vs):
    for i, j, k in itertools.permutations(range(3)):
        if i > j:
            continue
        for s in (1, -1):
            w = (vs[i][0] + s * vs[j][0], vs[i][1] + s * vs[j][1])
            for t in (2, -2):
                if w == (t * vs[k][0], t * vs[k][1]):
                    return True
    return False


def axis_status(K, al):
    """Statuses (sin-cos type, cos-sin type) for shape 2a with c = (al, 0), 0 < al < K (first coordinate)."""
    fr = Fraction(2 * K, al)
    N, D = fr.numerator, fr.denominator
    same = "O" if (N % 2 == 1 and D % 2 == 1 and ((N - D) % 32 == 0 or (N + D) % 32 == 0)) else "P"
    if (al // gcd(K, al)) % 2 == 1:
        cross = "Q"
    elif (K, al) == (3, 2):
        cross = "E"
    else:
        cross = "O"
    return same, cross


def classify(vs, k, l):
    """Return (shape, status string)."""
    na = sum(1 for v in vs if v[0] == k)
    nb = sum(1 for v in vs if abs(v[1]) == l)
    if na < 2 or nb < 2:
        return "-", "U"
    if len(set(vs)) < 3:
        return "2c", "C"
    corners = [v for v in vs if v[0] == k and abs(v[1]) == l]
    if len(corners) == 2:
        shape = "2a"
        c = [v for v in vs if v not in corners][0]
    else:
        assert len(corners) == 1, vs
        b = [v for v in vs if v[0] == k and abs(v[1]) < l]
        c = [v for v in vs if v[0] < k and abs(v[1]) == l]
        assert len(b) == 1 and len(c) == 1, vs
        shape = "2b"
    if rule_L(vs):
        return shape, "L"
    if rule_F(vs):
        return shape, "F"
    if shape == "2b":
        a, b, c = corners[0], b[0], c[0]
        g = k - c[0]
        u = abs(a[1] - b[1])
        h = l - abs(b[1])
        # flip c so that its beta has the sign of a's beta
        ca = c[0] if c[1] == a[1] else -c[0]
        u2 = abs(a[0] - ca)
        return shape, ("I" if 4 * g * h >= u * u2 else "O")
    # shape 2a
    if c[1] == 0:
        same, cross = axis_status(k, c[0])
        return shape, same + cross
    if c[0] == 0:
        cross, same = axis_status(l, c[1])   # mirrored: the roles of the two types are exchanged
        return shape, same + cross
    return shape, "OO"


ok = True
KMAX = 6
print("k l | supports | U-excluded | 2c:C | 2a closed / half open / open | 2b closed / open | open supports")
grand = {"total": 0, "open": 0}
open_small = {}
for k in range(1, KMAX + 1):
    for l in range(1, KMAX + 1):
        vecs = half_plane(k, l)
        cnt = {"n": 0, "U": 0, "2c": 0, "2a_closed": 0, "2a_half": 0, "2a_open": 0, "2b_closed": 0, "2b_open": 0}
        opens = []
        for vs in itertools.combinations_with_replacement(vecs, 3):
            if max(v[0] for v in vs) != k or max(abs(v[1]) for v in vs) != l:
                continue
            cnt["n"] += 1
            shape, st = classify(vs, k, l)
            if shape == "-":
                cnt["U"] += 1
            elif shape == "2c":
                cnt["2c"] += 1
            elif shape == "2a":
                if "O" not in st:
                    cnt["2a_closed"] += 1
                elif st in ("OO", "O"):
                    cnt["2a_open"] += 1
                    opens.append((vs, st))
                else:
                    cnt["2a_half"] += 1
                    opens.append((vs, st))
            else:
                if st == "O":
                    cnt["2b_open"] += 1
                    opens.append((vs, st))
                else:
                    cnt["2b_closed"] += 1
        n_open = cnt["2a_half"] + cnt["2a_open"] + cnt["2b_open"]
        grand["total"] += cnt["n"]
        grand["open"] += n_open
        open_small[(k, l)] = opens
        print("%d %d | %6d | %6d | %4d | %4d / %3d / %4d | %4d / %4d | %5d"
              % (k, l, cnt["n"], cnt["U"], cnt["2c"], cnt["2a_closed"], cnt["2a_half"], cnt["2a_open"],
                 cnt["2b_closed"], cnt["2b_open"], n_open))
        if (k, l) == (1, 1) and n_open != 0:
            ok = False
print("total supports (k, l <= %d): %d; not closed by the rules: %d" % (KMAX, grand["total"], grand["open"]))
print()
print("Open supports for k + l <= 4 (status: for shape 2a the pair (sin-cos type, cos-sin type)):")
for (k, l) in sorted(open_small):
    if k + l <= 4:
        for vs, st in open_small[(k, l)]:
            print("  (k, l) = (%d, %d): %s  status %s" % (k, l, list(vs), st))
        if not open_small[(k, l)]:
            print("  (k, l) = (%d, %d): none" % (k, l))
print("# matches" if ok else "# DIFFERS")
