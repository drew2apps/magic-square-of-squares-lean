# Written with Claude (an AI model). Tier D. push3_cong: write the survivors after the congruent-number filters
# (Theorem 1(d) + Tunnell + Theorem T) to next/push3/shared/survivors_after_cong.txt (coordinator's request, 8 Dec 2026).
import json, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
F = json.load(open('surv_enum1000_final.json'))
V = json.load(open('surv_viol1500_final.json'))
def d1_fails(x, y):
    Fc = pari.factor(x*x - y*y)
    return any(int(p) % 8 == 5 and int(e) % 2 for p, e in zip(Fc[0], Fc[1]))
d1c = {}
def d1(f):
    f = tuple(f)
    if f not in d1c: d1c[f] = d1_fails(*f)
    return d1c[f]
def rk(x): return '%d,%d,%d' % tuple(x) if x else '?'
out = open('../../degenerate_dm/heights/survivors_after_cong.txt', 'w')
out.write("""# Written with Claude (an AI model). Tier D: nothing here has been read by a person. Source: push3_cong
# (reports/push3_cong.md; work folder next/push3/cong/, files surv_enum1000_final.json, surv_viol1500_final.json).
# Pairs (tau, sigma), normalised, both orientations listed, that survive: the joint test (push2_joint), Theorem 1(d)
# (E_n of proved rank 0 kills; n1 = core(g m(tau)), n2 = core(g' m(sigma)), m = s1 s2), Tunnell's criterion (n < 1e9
# tested), Theorem T (F_x^{(+-c)}: y^2 = x(x - c b_x^2)(x + c a_x^2) both rank 0 kills; c = g on x = sigma, c = g' on x = tau).
# Classes: g = e_tau = f_sigma, g' (g2) = f_tau = e_sigma.
# Columns: set tau_r tau_s sigma_p sigma_q g g2 n1 w1 rk1 n2 w2 rk2 both_odd D1
#   set: J1000 = joint survivors with r, p <= 1000 (push2_joint enum_1000.json); V1500 = the violations of push2_joint
#        with r, p <= 1500 (viol_1500.json) that survive (the 10 with r, p <= 1000 also appear under J1000).
#   w = root number of E_n (+1 iff n = 1, 2, 3 mod 8); rk = PARI ellrank [lo, hi, s] for E_n (hi = upper bound).
#   both_odd = 1 iff w1 = w2 = -1 (odd root number on both sides: no rank-0 method can kill either side).
#   D1 = 1 iff the pair is ALSO excluded by push2_aprime's (D1) (a class-1 side whose x^2 - y^2 has a prime 5 mod 8 to
#        an odd power; round-2 result, Tier D, not part of this filter).
""")
nb = {'J1000': 0, 'V1500': 0}; odd = {'J1000': 0, 'V1500': 0}; dd = {'J1000': 0, 'V1500': 0}
def row(setn, tau, sig, g, g2, n1, w1, r1, n2, w2, r2):
    bo = int(w1 == '-' and w2 == '-')
    D = int((g == 1 and d1(tau)) or (g2 == 1 and d1(sig)))
    nb[setn] += 1; odd[setn] += bo; dd[setn] += D
    out.write('%s %d %d %d %d %d %d %d %s %s %d %s %s %d %d\n' % (setn, tau[0], tau[1], sig[0], sig[1], g, g2, n1,
              '+1' if w1 == '+' else '-1', rk(r1), n2, '+1' if w2 == '+' else '-1', rk(r2), bo, D))
for x in V:
    row('V1500', x['tau'], x['sigma'], x['g'], x['g2'], x['n1'], x['w1'], x['rk1'], x['n2'], x['w2'], x['rk2'])
for (tau, sig, g, g2, n1, n2, w1, w2, r1, r2) in F:
    row('J1000', tau, sig, g, g2, n1, w1, r1, n2, w2, r2)
out.close()
print('rows', nb, 'both odd', odd, 'also killed by D1', dd)
