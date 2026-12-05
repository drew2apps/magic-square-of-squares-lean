# Written by an AI model (ms), not read by a person.
# Positive control for the statistic: a known magic square with seven square entries (373^2 289^2 565^2 /
# 360721 425^2 23^2 / 205^2 527^2 222121, magic sum 541875) in Lucas form E = 425^2, alpha = -138600, beta = 41496.
from fractions import Fraction as F
from kappa_search_lib import classes, cells_int
E, al, be = 425**2, -138600, 41496
sq = [[E-be, E+al+be, E-al], [E-al+be, E, E+al-be], [E+al, E-al-be, E+be]]
print("rows:", sq, " sums:", [sum(r) for r in sq], " cols:", [sum(sq[i][j] for i in range(3)) for j in range(3)],
      " diags:", sq[0][0]+sq[1][1]+sq[2][2], sq[0][2]+sq[1][1]+sq[2][0])
iv = cells_int(F(al, E), F(be, E))
print("square classes of the nine cells:", classes(iv), " (expect largest class 7)")
