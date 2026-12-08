# Written with Claude (an AI model). For an inert prime l = 3 mod 4: all F_l-points of V in circle coordinates
# (eta_a, eta_b, eta_d, eta_e) in S^1(F_l)^4 with Im eta_a^2 = Im eta_d^2 + Im eta_e^2, Im eta_b^2 = Im eta_d^2 - Im eta_e^2;
# smooth points (rank-2 differential in the circle angles) lift to l-adic points with the same unit classes
# chi(c(eta)), c(eta) = 2(1 + Re eta) (c = 1 at eta = -1). Lists the class tuples of smooth points.
import sys, itertools
l = int(sys.argv[1]); assert l % 4 == 3
def chi(a): a %= l; return 0 if a == 0 else (1 if pow(a, (l-1)//2, l) == 1 else -1)
circ = [(a, b) for a in range(l) for b in range(l) if (a*a + b*b - 1) % l == 0]
def S(p): return 2*p[0]*p[1] % l               # Im eta^2
def R(p): return (p[0]*p[0] - p[1]*p[1]) % l    # Re eta^2
def cls(p):
    if (p[0] + 1) % l == 0: return 1
    return chi(2*(1 + p[0]))
bys = {}
for p in circ: bys.setdefault(S(p), []).append(p)
tuples_smooth = {}; tuples_all = {}
for pd in circ:
    for pe in circ:
        sa = (S(pd) + S(pe)) % l; sb = (S(pd) - S(pe)) % l
        for pa in bys.get(sa, []):
            for pb in bys.get(sb, []):
                ra, rb, rd, re = R(pa), R(pb), R(pd), R(pe)
                M = [[ra, 0, -rd % l, -re % l], [0, rb, -rd % l, re]]
                minors = [(M[0][i]*M[1][j] - M[0][j]*M[1][i]) % l for i in range(4) for j in range(i+1, 4)]
                t = tuple('e' if cls(x) == -1 else '1' for x in (pa, pb, pd, pe))
                tuples_all[t] = tuples_all.get(t, 0) + 1
                if any(minors): tuples_smooth[t] = tuples_smooth.get(t, 0) + 1
print('l =', l, '| smooth-point tuples:', {','.join(k): v for k, v in sorted(tuples_smooth.items())})
print('       all-point tuples   :', {','.join(k): v for k, v in sorted(tuples_all.items())})
