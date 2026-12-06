"""lf_model.py -- the 39 atoms of Lemma F as explicit hyperelliptic models over Q(r).

Second, independent implementation written from the prose of LEMMA_F_NOTE.md §1-§3 (an AI model,
Claude).  r = m/n, and we put n = 1, m = r (all statements concern n != 0).

An atom is a tuple (name, piece, kind, f, D, genus) with f in Q[r][x] and the curve y^2 = f(x)
taken as a binary form of even formal degree D = 2*genus + 2.
"""
from fractions import Fraction as Fr
from qpoly import *

r = P(0, 1)
one = P(1)
S = add(mul(r, r), one)                       # m^2 + n^2

def lin(a, b):
    return [a, b]                             # a + b t, a,b in Q[r]

# the five forms (n = 1, m = r)
F = {}
F["0"] = T(mul(r, r), (), one)                # m^2 + n^2 t^2
F["8"] = T(one, (), mul(r, r))                # n^2 + m^2 t^2
rp, rm = add(r, one), sub(r, one)
tm1 = T(P(-1), P(1))                          # t - 1
tp1 = T(P(1), P(1))                           # t + 1
F["L"] = tadd(tscale(tmul(tm1, tm1), mul(rp, rp)), tscale(tmul(tp1, tp1), mul(rm, rm)))
F["U"] = tadd(tscale(tmul(tm1, tm1), mul(rm, rm)), tscale(tmul(tp1, tp1), mul(rp, rp)))
F["4"] = tscale(T(one, (), one), scale(S, 2))  # 2 S (t^2 + 1)

W = add(add(pw(r, 8), scale(pw(r, 4), 14)), one)  # m^8 + 14 m^4 n^4 + n^8

ORDER = ["0", "8", "L", "U", "4"]

def piece_poly(Tset):
    return tprod([F[j] for j in Tset])

def sig(Tset):   # action of sigma on index sets
    m = {"0": "0", "8": "8", "L": "U", "U": "L", "4": "4"}
    return frozenset(m[j] for j in Tset)

def tau(Tset):
    m = {"0": "8", "8": "0", "L": "L", "U": "U", "4": "4"}
    return frozenset(m[j] for j in Tset)

def name(Tset):
    return "".join(j for j in ORDER if j in Tset)

def sigma_quotients(Pt):
    """P(t) = g(t^2): returns (g, x*g), the models of C_T/sigma-bar and C_T/(sigma-bar iota)."""
    g = teven_part_to_x(Pt)
    return g, tshift_x(g)

def tau_quotients(Pt, D):
    """P palindromic of formal degree D = 2k.  (1-s)^D P((1+s)/(1-s)) = h(s^2).
    Returns (h, X*h): models of C_T/tau-bar and C_T/(tau-bar iota)."""
    Q = tmobius_s(Pt, D)
    h = teven_part_to_x(Q)
    return h, tshift_x(h)

def formal(f):
    """even formal degree of a hyperelliptic model: deg rounded up to even"""
    d = tdeg(f)
    return d + (d % 2)

def genus_of(f):
    return formal(f) // 2 - 1

def build_atoms():
    atoms = []   # (atom_name, piece_name, f, D, genus)
    def add_atom(an, pn, f):
        D = formal(f)
        atoms.append((an, pn, f, D, D // 2 - 1))
    from itertools import combinations
    pieces = [frozenset(c) for k in range(2, 6) for c in combinations(ORDER, k)]
    for Tset in pieces:
        pn = name(Tset)
        Pt = piece_poly(Tset)
        k = len(Tset)
        if k == 2:
            add_atom(pn, pn, Pt)
        elif pn in ("084", "LU4", "0LU", "8LU"):
            g, xg = sigma_quotients(Pt)
            add_atom(pn + "/s", pn, g)
            add_atom(pn + "/si", pn, xg)
        elif pn in ("08L", "08U"):
            h, Xh = tau_quotients(Pt, 2 * k)
            add_atom(pn + "/t", pn, h)
            add_atom(pn + "/ti", pn, Xh)
        elif k == 3:   # 0L4, 0U4, 8L4, 8U4: genus-2 pieces, not split
            add_atom(pn, pn, Pt)
        elif pn == "08LU":
            g, xg = sigma_quotients(Pt)
            add_atom(pn + "/s", pn, g)
            # the genus-2 quotient w^2 = x g(x) (formal degree 6, palindromic) split by the
            # involution induced by tau: (x, w) -> (1/x, w/x^3)
            h, Xh = tau_quotients(xg, 6)
            add_atom(pn + "/si/t", pn, h)
            add_atom(pn + "/si/ti", pn, Xh)
        elif pn in ("0LU4", "8LU4"):
            g, xg = sigma_quotients(Pt)
            add_atom(pn + "/s", pn, g)
            add_atom(pn + "/si", pn, xg)
        elif pn in ("08L4", "08U4"):
            h, Xh = tau_quotients(Pt, 2 * k)
            add_atom(pn + "/t", pn, h)
            add_atom(pn + "/ti", pn, Xh)
        elif k == 5:
            g, xg = sigma_quotients(Pt)
            add_atom(pn + "/s", pn, g)
            add_atom(pn + "/si", pn, xg)
        else:
            raise ValueError(pn)
    return pieces, atoms

# The classes of the table of LEMMA_F_NOTE.md §3 (our atom names; pieces written in the order 0,8,L,U,4)
CLASSES = [
    ("E_0L",    ["0L", "0U", "8L", "8U"]),
    ("E_04",    ["04", "84"]),
    ("E_L4",    ["L4", "U4"]),
    ("E_08",    ["08"]),
    ("E_LU",    ["LU"]),
    ("E'",      ["084/s", "084/si"]),
    ("E''",     ["LU4/s", "LU4/si"]),
    ("E_1",     ["0LU/s", "8LU/si"]),
    ("E_2",     ["0LU/si", "8LU/s"]),
    ("E_t1",    ["08L/t", "08U/ti"]),
    ("E_t2",    ["08L/ti", "08U/t"]),
    ("A_2",     ["0L4", "0U4", "8L4", "8U4"]),
    ("E(08LU)", ["08LU/s"]),
    ("E_a",     ["08LU/si/t"]),
    ("E_b",     ["08LU/si/ti"]),
    ("E(LU04)", ["0LU4/s", "8LU4/s"]),
    ("B(LU04)", ["0LU4/si", "8LU4/si"]),
    ("E(08L4)", ["08L4/t", "08U4/t"]),
    ("B(08L4)", ["08L4/ti", "08U4/ti"]),
    ("B(all)",  ["08LU4/s", "08LU4/si"]),
]
