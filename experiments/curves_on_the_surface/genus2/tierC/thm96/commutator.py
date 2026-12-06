#!/usr/bin/env python3
"""
commutator.py -- checks for Lemma 3.2 of PROOF.md (the Galois group H of Z -> P^2 is extraspecial of order 2^9).

Written by an AI model (Claude, session w3), not read by a person.  Independent of the repository's h_group.py /
z_explicit.py (not imported, copied or adapted).

Part 1 (exact, the input of the proof).  The alternating form on F_2^9 (basis: the sign changes sigma_c of the nine
cells) B(a, b) = 1 iff a != b and a, b lie on a common progression (line of the 3x3 grid).  Checks: B(1, x) = 0 for
all x (1 = sum of all sigma_c, the identity of G), and rank_F2 B = 8, i.e. B induces a non-degenerate form on
G = F_2^9 / <1>.

Part 2 (a numerical sanity check of the hand computation in PROOF.md, Lemma 3.2; not an input of the proof).  At
random F_p-points of V (p = 1000000009 = 1 mod 4), with F = prod_P (z_iP + I z_kP) / z_00^8 and the square roots
s_c of sigma_c(F)/F written in the proof, it checks sigma_c(F) = s_c^2 F and
s_a * sigma_a(s_b) / (s_b * sigma_b(s_a)) = (-1)^B(a, b) for all 81 pairs.

Usage: python3 commutator.py
"""
import random
import itertools

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
PROGS = []
for i in (-1, 0, 1):
    PROGS.append(((i, -1), (i, 0), (i, 1)))
for j in (-1, 0, 1):
    PROGS.append(((-1, j), (0, j), (1, j)))
PROGS.append(((-1, -1), (0, 0), (1, 1)))
PROGS.append(((-1, 1), (0, 0), (1, -1)))        # (outer, middle, outer)


def collinear(a, b):
    return a != b and any(a in P and b in P for P in PROGS)


def part1():
    B = [[1 if collinear(a, b) else 0 for b in CELLS] for a in CELLS]
    sym = all(B[x][y] == B[y][x] and B[x][x] == 0 for x in range(9) for y in range(9))
    ones_in_radical = all(sum(B[x][y] for x in range(9)) % 2 == 0 for y in range(9))
    # rank over F_2
    rows = [sum(B[x][y] << y for y in range(9)) for x in range(9)]
    basis = []
    for v in rows:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v)
    rank = len(basis)
    # radical = {x : B x = 0}
    radical = [x for x in range(1 << 9)
               if all(sum(B[i][j] for j in range(9) if x >> j & 1) % 2 == 0 for i in range(9))]
    print("Part 1: B alternating:", sym, "; 1 in the radical:", ones_in_radical, "; rank over F_2:", rank,
          "; radical =", ["{" + ",".join(str(CELLS[j]) for j in range(9) if x >> j & 1) + "}" for x in radical])
    return sym and ones_in_radical and rank == 8 and sorted(radical) == [0, (1 << 9) - 1]


def sqrt_mod(a, p):
    """Tonelli-Shanks; a a quadratic residue mod p."""
    a %= p
    if a == 0:
        return 0
    assert pow(a, (p - 1) // 2, p) == 1
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


def part2(trials=20, seed=20261204):
    p = 1000000009
    assert p % 4 == 1
    I = sqrt_mod(p - 1, p)
    S2 = sqrt_mod(2, p) if pow(2, (p - 1) // 2, p) == 1 else None
    assert S2 is not None, "2 must be a square mod p for this check"
    rnd = random.Random(seed)
    inv = lambda x: pow(x, p - 2, p)

    def F(z):
        num = 1
        for (i_, m_, k_) in PROGS:
            num = num * (z[i_] + I * z[k_]) % p
        return num * inv(pow(z[(0, 0)], 8, p)) % p

    def s(c, z):
        """square root of sigma_c(F)/F, as in PROOF.md Lemma 3.2."""
        val = 1
        for (i_, m_, k_) in PROGS:
            f = (z[i_] + I * z[k_]) % p
            if c == k_:
                val = val * S2 * z[m_] * inv(f) % p
            elif c == i_:
                val = val * I * S2 * z[m_] * inv(f) % p
        return val

    def act(c, z):
        w = dict(z)
        w[c] = (-w[c]) % p
        return w

    ok = True
    done = 0
    while done < trials:
        E, al, be = (rnd.randrange(1, p) for _ in range(3))
        l = {(i, j): (E + i * al + j * be) % p for (i, j) in CELLS}
        if any(v == 0 or pow(v, (p - 1) // 2, p) != 1 for v in l.values()):
            continue
        z = {c: sqrt_mod(l[c], p) for c in CELLS}
        # random signs
        for c in CELLS:
            if rnd.random() < 0.5:
                z[c] = (-z[c]) % p
        # avoid zeros of the factors
        if any((z[i_] + I * z[k_]) % p == 0 or (z[i_] - I * z[k_]) % p == 0 for (i_, m_, k_) in PROGS):
            continue
        Fz = F(z)
        for c in CELLS:
            if F(act(c, z)) != s(c, z) ** 2 * Fz % p:
                ok = False
        for a, b in itertools.product(CELLS, repeat=2):
            lhs = s(a, z) * s(b, act(a, z)) % p
            rhs = s(b, z) * s(a, act(b, z)) % p
            expected = p - 1 if collinear(a, b) else 1
            if lhs * inv(rhs) % p != expected:
                ok = False
        done += 1
    print("Part 2 (numerical sanity check at %d random F_p-points of V, p = %d): %s" % (trials, p, ok))
    return ok


if __name__ == "__main__":
    print("Written by an AI model (Claude, w3), not read by a person. commutator.py")
    a = part1()
    b = part2()
    print("ALL CHECKS", "PASS" if a and b else "FAIL")
