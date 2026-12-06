# Written by an AI model (ms), not read by a person. Minimal models of the undecided (rank 0 or 2) elliptic factors,
# and a Magma request: 2-power isogeny descent rank bound for each.
import cypari2
pari = cypari2.Pari(); pari.allocatemem(800*10**6)
def forms(m, n):
    t = pari('t')
    return {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, '4': 2*(m*m+n*n)*(t*t+1)}
WANT = {(12204, 9853): ['LU0E1', 'LU8E2', 'LU04E1'], (13899, 1180): ['LU0E1', 'LU4E1', 'LU04E1'],
        (13063, 9247): ['LU0E1', 'LU4E1']}
lines = ["// Written by an AI model (ms), not read by a person."]
for (m, n), names in WANT.items():
    F = forms(m, n)
    for nm in names:
        T, which = nm[:-2], nm[-2:]
        f = 1
        for j in T: f *= F[j]
        g = pari.substpol(f, 't^2', 'x'); h = g if which == 'E1' else pari('x') * g
        E = pari.ellminimalmodel(pari.ellinit(pari.ellfromeqn(pari('y')**2 - h)))
        a = [str(int(E[k])) for k in range(5)]
        lines.append('E := EllipticCurve([%s]); t0 := Cputime(); b := TwoPowerIsogenyDescentRankBound(E); print "%d %d %s", "2-power isogeny rank bound", b, "torsion", #TorsionSubgroup(E), "time", Cputime(t0);' % (",".join(a), m, n, nm))
lines.append("quit;")
open("ms_6.m", "w").write("\n".join(lines) + "\n")
print(len(open("ms_6.m").read()), "chars")
