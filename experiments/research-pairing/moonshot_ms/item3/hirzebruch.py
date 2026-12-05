# Written by an AI model (ms), not read by a person.
# Chern numbers per sheet of the Hirzebruch-Kummer covers X_n (group (Z/n)^8) of P^2 branched with index n on the
# nine cell lines, computed on Bl_8 P^2 (the 8 triple points blown up, exceptional curves also with weight n):
#   c1^2/N = (K + (1-1/n) D)^2,  e/N = e(P^ - D) + e(D - Sing D)/n + #Sing D / n^2,  N = n^8.
# Logarithmic version for n = 3 (triple points Euclidean: the curves over E_p are elliptic, F^2 = -3):
#   cbar1^2/N = (K + (1-1/n) D + (1/n) sum E)^2, cbar2 = e.
from fractions import Fraction as Fr
t2, t3, k = 12, 8, 9
eP = 3 + t3
nSing = t2 + 3*t3            # double points + (each E_p meets 3 lines)
eD = 2*(k + t3) - nSing      # components are P^1's
for n in [2, 3, 4, 5, 6, 8, 12, 100]:
    a = Fr(-3) + (1 - Fr(1, n))*k          # coefficient of H in K + (1-1/n)D   (D = 9H - 2 sum E)
    b = Fr(1) - 2*(1 - Fr(1, n))           # coefficient of each E_p
    c1 = a*a - t3*b*b
    e = (eP - eD) + Fr(eD - nSing, n) + Fr(nSing, n*n)
    line = "n=%d  c1^2/N=%s  e/N=%s  ratio=%.4f" % (n, c1, e, float(c1/e))
    if n == 3:
        bl = b + Fr(1, n); c1l = a*a - t3*bl*bl
        line += "   log (n=3): cbar1^2/N=%s ratio=%.4f" % (c1l, float(c1l/e))
    print(line)
print("check n=2: N*c1^2 =", 256*(Fr(-3)+Fr(9,2))**2, " N*e =", 256*((eP-eD)+Fr(eD-nSing,2)+Fr(nSing,4)), "(expect 576, 768)")
# orbifold numbers of (P^2, 1/2 A) without blow-up (nodes as orbifold points)
eorb = (3 - (2*k - (t2 + 2*t3))) + Fr(1,2)*(sum([-3]*4 + [-4]*4 + [-2])) + Fr(t2,4) + Fr(t3,16)
print("orbifold (P^2, 1/2 A): c1^2 =", (Fr(-3)+Fr(9,2))**2, " e_orb =", eorb, " ratio =", (Fr(-3)+Fr(9,2))**2/eorb)
