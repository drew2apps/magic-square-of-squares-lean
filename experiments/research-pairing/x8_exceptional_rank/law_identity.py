#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Finite check that the closed form of the pairing (closed_form.py) is the congruence law:
for r even, s odd, sgn = +-1, with (2/k)(2/(r+s)) = +1 (i.e. (b/k) = +1),
   (b/k)_4 * (k/a)^[(b/a) = -1]  =  -1   <=>   floor(((r + s) mod 16 + 1)/8) = 1,
where every symbol is replaced by its congruence formula:
   (b/a) = -(-1/s) sgn,  (k/a) = -(-1/s)(-2/(r-s)),  (b/k)_4 = [sgn/pi]_4 [(1+i)/pi]_4^(-1),
   [-1/pi]_4 = (-1)^((k-1)/4),  [(1+i)/pi]_4 = i^((A - B - B^2 - 1)/4), A + Bi the primary associate of r + is.
All quantities depend on (r mod 32, s mod 32) and sgn; r - s is replaced by a positive representative."""
def chi_m1(n): return 1 if n % 4 == 1 else -1          # (-1/n), n odd > 0
def chi_2(n): return 1 if n % 8 in (1, 7) else -1      # (2/n)
def primary(A, B):
    for (x, y) in ((A, B), (-B, A), (-A, -B), (B, -A)):
        if x % 2 == 1 and y % 2 == 0 and (x + y) % 4 == 1: return x, y
cases = agree = 0
for r in range(0, 32, 2):
    for s in range(1, 32, 2):
        rr, ss = r + 64, s          # positive representatives with r - s > 0
        k = rr*rr + ss*ss
        if chi_2(k) * chi_2(rr + ss) != 1: continue
        for sg in (1, -1):
            A, B = primary(rr, ss); e = A - B - B*B - 1; assert e % 4 == 0
            ie = (e // 4) % 4
            if ie % 2: continue      # [(1+i)/pi]_4 not real: impossible when (b/k) = +1; skip (checked below)
            w = 1 if ie == 0 else -1
            m1 = 1 if k % 8 == 1 else -1
            q4b = (m1 if sg == -1 else 1) * w
            ba = -chi_m1(ss) * sg
            ka = -chi_m1(ss) * chi_m1(rr - ss) * chi_2(rr - ss)
            pairing = q4b * (ka if ba == -1 else 1)
            law = -1 if (((rr + ss) % 16 + 1) // 8) == 1 else 1
            cases += 1; agree += pairing == law
            if pairing != law: print("DIFFER", r, s, sg, pairing, law)
# consistency: when (b/k) = +1 the exponent must be even
for r in range(0, 32, 2):
    for s in range(1, 32, 2):
        rr, ss = r + 64, s; k = rr*rr + ss*ss
        if chi_2(k) * chi_2(rr + ss) != 1: continue
        A, B = primary(rr, ss); assert ((A - B - B*B - 1) // 4) % 2 == 0, (r, s)
print("residue cases", cases, "agree", agree)
