# Written with Claude (an AI model). Tier D. Distribution of B(gamma)/(4 C0*) over the candidate set (3+2i): is the
# phase of Psi_1 + i Psi_i at candidates spread over the disc (no archimedean phase obstruction)?
import sys, json, math, cmath
sys.path.insert(0, '.')
import enum2
from enum2 import P
enum2.setprec(140)
M = [[P('2.6515903782892485'), P('-0.8800440548998057')], [P('-0.8800440548998057'), P('4.786023133964194')]]
Cb = P('7.760935352694114')
sols, npts, K = enum2.enumerate_shells(M, Cb, 80)
vals = []
for v in sols:
    if v[2] == 0 and v[3] == 0: continue
    b = complex(enum2.Bval(M, (v[0] + v[1]*P('I'), v[2] + v[3]*P('I'))))
    if v[2]*v[2] + v[3]*v[3] > 100: vals.append(b/float(Cb))
mods = sorted(abs(z) for z in vals)
args = [cmath.phase(z) for z in vals]
hist_arg = [0]*8
for a in args: hist_arg[int((a + math.pi)/(2*math.pi)*8) % 8] += 1
hist_mod = [0]*5
for m in mods: hist_mod[min(4, int(m*5))] += 1
print(json.dumps(dict(n=len(vals), K=K, hist_arg_8bins=hist_arg, hist_modulus_5bins=hist_mod,
                      area_weighted_expect=[round(len(vals)*((k+1)**2 - k**2)/25, 1) for k in range(5)])))
