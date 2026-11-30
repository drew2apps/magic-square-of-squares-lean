import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
# Compare X7's I0 (pair integration integral2, p = 3) with Sage's Coleman integral.
import re, ast
x7 = {}
for line in open(str(_I16A_HERE) + '/z49_x7copy_chab65.txt'):
    if line.startswith('Z49DUMP'):
        _, name, rest = line.split(' ', 2)
        x7[name] = ast.literal_eval(rest.strip())
sage = None
for line in open(str(_I16A_HERE) + '/z49_sage_I0_p3.txt'):
    if line.startswith('Z49SAGE I0'):
        sage = ast.literal_eval(line.split(' ', 2)[2].strip())
print("# Written by an AI model (z49), not read by a person.")
def v3(n):
    if n == 0: return 10**9
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
from fractions import Fraction
res = []
for i in range(6):
    a = Fraction(x7['I0'][i].replace(' ', '')) if '/' in x7['I0'][i] else Fraction(int(x7['I0'][i]))
    sv, sp = sage[i].split('|'); sv = int(sv); sp = int(sp)
    d = a - sv
    # valuation of a rational difference
    vn = v3(d.numerator); vd = v3(d.denominator)
    res.append(min(vn - vd, sp))
print("X7 I0 (integral2 route, 512[Q0 - oo]) minus Sage I0 (Coleman, Frobenius): 3-adic valuations", res, "(Sage precision 58)")
print("# end")
