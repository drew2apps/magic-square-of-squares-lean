"""Written by an AI model, not read by a person.

Identity behind remark 7C-Q2 (side supports with third line (k-1, +-l)): with T(z) = z^(4k) + a z^(4k-2) + b and
T*(z) = b z^(4k) + a z^2 + 1 (a, b = +-1),   z^2 T(z) + a b (z^4 + a z^2 + 1)  is divisible by T*(z).
Also the general case T(z) = z^(4k) + a z^(2k+2m) + b, T* = b z^(4k) + a z^(2k-2m) + 1:
   z^(2k-2m) T(z) + a b (z^(4k-4m) + a z^(2k-2m) + 1)  is divisible by T*(z)   (0 < m < k).
Run from the repository root:  python3 -I experiments/research-pairing/seven_cyclotomic/q2_identity.py
"""
from sympy import symbols, rem, Poly
z = symbols('z')
n = 0; ok = True
for k in range(2, 10):
    for m in range(1, k):
        for a in (1, -1):
            for b in (1, -1):
                g = 2*k - 2*m
                T = z**(4*k) + a*z**(2*k + 2*m) + b
                Ts = b*z**(4*k) + a*z**g + 1
                r = rem(Poly(z**g*T + a*b*(z**(2*g) + a*z**g + 1), z), Poly(Ts, z))
                n += 1; ok &= r.is_zero
print("identities checked:", n, "all divisible:", ok)
print("# matches" if ok else "# DIFFERS")
