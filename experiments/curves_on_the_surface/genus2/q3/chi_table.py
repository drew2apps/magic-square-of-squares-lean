"""Written by an AI model (g2), not read by a person.
Q3 numbers: chi(S^m Omega_X) by Riemann-Roch (splitting principle):
  chi = (m+1)(K^2+c2)/12 - m(m+1)K^2/4 + m(m+1)(2m+1)K^2/12 - m(m+1)(m+2)c2/6,
checked against chi(O) (m=0) and chi(Omega) = (K^2 - 5 c2)/6 (m=1), leading term (K^2 - c2) m^3/6.
For Z (K^2 = 1152, c2 = 768) the deck involution iota of Z -> V has 256 isolated fixed points where it acts as -1;
holomorphic Lefschetz: L(iota, S^m Omega) = 256 * (-1)^m (m+1) / det(1 + 1) = 64 (-1)^m (m+1), so the iota-invariant
and anti-invariant parts have chi^{+-} = (chi +- L)/2.  For m >= 3, h^2(S^m Omega_Z) = h^0(S^m T_Z (x) K_Z) = 0
(Omega_Z is K-semistable for a minimal surface of general type, K_Z ample: slope of S^m T (x) K is (1 - m/2)K^2 < 0),
so h^0 >= chi on each part.  Also the dimension (2m-1)(g-1) of H^0(K_C^m) for a curve of genus g >= 2, m >= 2.
"""
from fractions import Fraction as Fr
def chi(m, K2, c2):
    return Fr((m + 1) * (K2 + c2), 12) - Fr(m * (m + 1) * K2, 4) + Fr(m * (m + 1) * (2 * m + 1) * K2, 12) - Fr(m * (m + 1) * (m + 2) * c2, 6)
assert chi(0, 1152, 768) == 160 and chi(1, 1152, 768) == Fr(1152 - 5 * 768, 6)
assert chi(0, 576, 768) == 112
print('Written by an AI model (g2), not read by a person. Output of chi_table.py.')
print(' m | chi(S^m Om_Vt) | chi(S^m Om_Z) | chi+ (iota-inv) | chi- (anti) | (2m-1)(g-1): g=2,3,4')
for m in list(range(1, 13)) + [16, 20, 24, 32, 48]:
    cV = chi(m, 576, 768); cZ = chi(m, 1152, 768); L = 64 * (-1) ** m * (m + 1)
    print('%3d | %14s | %13s | %15s | %11s | %s' % (m, cV, cZ, (cZ + L) / 2, (cZ - L) / 2,
          [(2 * m - 1) * (g - 1) for g in (2, 3, 4)]))
for name, sgn in (('chi', 0), ('chi+', 1), ('chi-', -1)):
    m0 = next(m for m in range(3, 200) if (chi(m, 1152, 768) + sgn * 64 * (-1) ** m * (m + 1) * (1 if sgn else 0)) / (2 if sgn else 1) > 0)
    print('smallest m >= 3 with %s(S^m Omega_Z) > 0: %d' % (name, m0))
