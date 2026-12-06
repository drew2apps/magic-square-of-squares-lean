"""lf_frob.py -- Frobenius data of the 39 atoms of Lemma F at r0 = 12201/7360 (w1 work; an AI model, Claude).

Independent second implementation: point counts over F_p and F_{p^2} by direct enumeration,
written from the prose of LEMMA_F_NOTE.md; no PARI.

For every odd prime p <= PMAX (default 239) not dividing the denominator 7360 of r0:
  * for each atom with good reduction at p (squarefree binary form mod p): genus 1 -> a_p;
    genus 2 -> (c1, c2), where the characteristic polynomial of Frobenius is
    T^4 + c1 T^3 + c2 T^2 + p c1 T + p^2, from N1 = #C(F_p), N2 = #C(F_{p^2}):
    c1 = N1 - p - 1,  c2 = (N2 - p^2 - 1 + c1^2)/2   [the L-polynomial is 1 + c1 T + c2 T^2 + ...];
  * (a) trace identities: for the genus-49 curve C (a (Z/2)^5-cover of P^1) and for every piece C_T,
        p + 1 - #(curve)(F_p) equals the sum of the traces of its atoms;
  * (b) atoms of one class have equal Frobenius data at every prime where both are good;
  * (c) every pair of classes of the same dimension is separated at some prime;
  * (d) every genus-2 class has, at some prime, an irreducible characteristic polynomial over Q.
Usage: python3 lf_frob.py [PMAX [m,n]]      (default 239 and m,n = 12201,7360)
"""
import sys, time
from fractions import Fraction as Fr
from itertools import combinations
from qpoly import *
from lf_model import *

PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 239
MN = tuple(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else (12201, 7360)
r0 = Fr(MN[0], MN[1])
assert r0.denominator == MN[1], "m, n must be coprime"

def primes_upto(n):
    return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def quartic_irreducible(c1, c2, p):
    """T^4 + c1 T^3 + c2 T^2 + p c1 T + p^2 irreducible over Q?  (its roots have absolute value sqrt(p),
    so there is no rational root; test every factorisation into monic integer quadratics.)"""
    from math import isqrt
    q = p * p
    for b in [1, -1, p, -p, q, -q]:
        d = q // b
        if d != b:
            num = c1 * (p - b)
            den = d - b
            if num % den:
                continue
            a = num // den
            c = c1 - a
            if b + d + a * c == c2:
                return False
        else:
            if b == p:
                disc = c1 * c1 - 4 * (c2 - 2 * p)
                if disc >= 0 and isqrt(disc) ** 2 == disc:
                    return False
            else:  # b = d = -p
                if c1 == 0:
                    s = -c2 - 2 * p
                    if s >= 0 and isqrt(s) ** 2 == s:
                        return False
    return True

def main():
    t0 = time.time()
    pieces, atoms = build_atoms()
    atom = {a[0]: a for a in atoms}
    cls_of = {}
    for cn, mem in CLASSES:
        for m in mem:
            cls_of[m] = cn
    spec = {a[0]: tspec(a[2], r0) for a in atoms}
    Fspec = {j: tspec(F[j], r0) for j in ORDER}
    plist = [p for p in primes_upto(PMAX) if MN[1] % p]
    data = {}   # (atom, p) -> frobenius data
    ngoodC = []
    ok = True
    print(f"r0 = {r0}; primes: {len(plist)} odd primes <= {PMAX} not dividing {MN[1]}")
    for p in plist:
        line = []
        for an, pn, f, D, g in atoms:
            f0 = spec[an]
            if not good_model_modp(f0, D, p):
                line.append(f"{an}:bad")
                continue
            N1 = count_Fp(f0, D, p)
            c1 = N1 - p - 1
            if g == 1:
                data[(an, p)] = (c1,)
            else:
                N2 = count_Fp2(f0, D, p)
                c2n = N2 - p * p - 1 + c1 * c1
                assert c2n % 2 == 0
                data[(an, p)] = (c1, c2n // 2)
        # (a) trace identities for pieces and for C
        tr = {}
        for Tset in pieces:
            pn = name(Tset)
            Pt = tspec(piece_poly(Tset), r0)
            D = 2 * len(Tset)
            mine = [a for a in atoms if a[1] == pn]
            if not good_model_modp(Pt, D, p) or any((a[0], p) not in data for a in mine):
                continue
            Np = count_Fp(Pt, D, p)
            s = sum(data[(a[0], p)][0] for a in mine)
            if (Np - p - 1) != s:
                print(f"FAIL trace identity piece {pn} p={p}")
                ok = False
            tr[pn] = Np - p - 1
        # the whole curve C: good at p iff the product of the five forms is squarefree of degree 10
        Pall = tspec(piece_poly(frozenset(ORDER)), r0)
        if good_model_modp(Pall, 10, p) and len(tr) == 26:
            fm = {j: pmodp(Fspec[j], p) for j in ORDER}
            NC = 0
            for t in range(p):
                prod = 1
                for j in ORDER:
                    v = 0
                    for c in reversed(fm[j]):
                        v = (v * t + c) % p
                    prod *= 1 + legendre(v, p)
                NC += prod
            prod = 1
            for j in ORDER:        # t = infinity: leading coefficients (all forms have formal degree 2)
                lc = fm[j][2] if len(fm[j]) > 2 else 0
                prod *= 1 + legendre(lc, p)
            NC += prod
            sC = sum(tr.values())
            if NC - p - 1 != sC:
                print(f"FAIL trace identity for C at p={p}")
                ok = False
            line.append(f"C:trace {NC - p - 1} = sum over 26 pieces")
            ngoodC.append(p)
        print(f"p={p}: " + "; ".join(line) if line else f"p={p}: all atoms good", flush=True)
    # print the table
    print("\nFrobenius data (genus 1: a_p = -c1 ... we print c1 = #C(F_p) - p - 1 = -a_p; genus 2: (c1, c2))")
    for an, pn, f, D, g in atoms:
        row = " ".join(f"{p}:{','.join(map(str, data[(an, p)]))}" for p in plist if (an, p) in data)
        print(f"{an:12s} [{cls_of[an]}] {row}")
    # (b)
    print("\n(b) atoms of one class agree:")
    for cn, mem in CLASSES:
        cnt = 0
        for a_, b_ in combinations(mem, 2):
            for p in plist:
                if (a_, p) in data and (b_, p) in data:
                    cnt += 1
                    if data[(a_, p)] != data[(b_, p)]:
                        print(f"FAIL {cn}: {a_} vs {b_} at {p}")
                        ok = False
        print(f"   {cn}: {len(mem)} atoms, {cnt} prime-pair comparisons, all equal" if ok else f"   {cn}")
    # (c)
    print("\n(c) classes of equal dimension separated (first separating prime):")
    rep = {cn: mem for cn, mem in CLASSES}
    def cdata(cn, p):
        for m in rep[cn]:
            if (m, p) in data:
                return data[(m, p)]
        return None
    for c1n, c2n in combinations([c for c, _ in CLASSES], 2):
        g1, g2 = atom[rep[c1n][0]][4], atom[rep[c2n][0]][4]
        if g1 != g2:
            continue
        sep = None
        for p in plist:
            d1, d2 = cdata(c1n, p), cdata(c2n, p)
            if d1 is not None and d2 is not None and d1 != d2:
                sep = (p, d1, d2)
                break
        if sep is None:
            print(f"FAIL {c1n} and {c2n} not separated")
            ok = False
        else:
            print(f"   {c1n} / {c2n}: p = {sep[0]} ({sep[1]} vs {sep[2]})")
    # (d)
    print("\n(d) genus-2 classes simple (irreducible characteristic polynomial at some p):")
    for cn, mem in CLASSES:
        if atom[mem[0]][4] != 2:
            continue
        found = None
        for p in plist:
            d = cdata(cn, p)
            if d is not None and quartic_irreducible(d[0], d[1], p):
                found = (p, d)
                break
        if found is None:
            print(f"FAIL {cn}: no prime with irreducible characteristic polynomial")
            ok = False
        else:
            p, (c1, c2) = found
            print(f"   {cn}: p = {p}, T^4 + ({c1})T^3 + ({c2})T^2 + ({p*c1})T + {p*p} irreducible")
    # negative control for the irreducibility test: product of two elliptic data must be reducible
    p = max(q for q in plist if (CLASSES[0][1][0], q) in data and (CLASSES[1][1][0], q) in data)
    a1 = data[(CLASSES[0][1][0], p)][0]; a2 = data[(CLASSES[1][1][0], p)][0]
    # (T^2 + a1 T + p)(T^2 + a2 T + p) = T^4 + (a1+a2)T^3 + (a1 a2 + 2p)T^2 + p(a1+a2)T + p^2
    ctl = quartic_irreducible(a1 + a2, a1 * a2 + 2 * p, p)
    print(f"   control: product of the E_0L and E_04 factors at p={p} reported irreducible? {ctl} (must be False)")
    if ctl:
        ok = False
    print(f"\nprimes of good reduction of C used: {len(ngoodC)} (largest {max(ngoodC)})")
    print(f"\n{'ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED'}  ({time.time() - t0:.1f} s)")
    return ok

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
