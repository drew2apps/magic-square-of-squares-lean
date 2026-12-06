# Written by an AI model (ms), not read by a person. Rank bounds (isogeny class, effort <= 4) of E_08, E_LU at the
# three remaining open rows.
import sys, importlib.util
spec = importlib.util.spec_from_file_location("dmn", str(__import__('pathlib').Path(__file__).resolve().parent / 'dm_new.py'))
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1500*10**6)
def rb(E):
    isos = [pari.ellinit(c) for c in pari.ellisomat(pari.ellminimalmodel(E), 0, 1)[0]]
    lo, hi = 0, 99
    for eff in (0, 1, 2, 4, 6):
        for F in isos:
            rk = pari.ellrank(F, eff); lo = max(lo, int(rk[0])); hi = min(hi, int(rk[1]))
            if lo == hi: return lo, hi
    return lo, hi
for m, n in ((11165, 7548), (12204, 9853), (13899, 1180)):
    t = pari('t')
    F = {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2, 'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2}
    out = {}
    for T in ('08', 'LU'):
        E = pari.ellinit(pari.ellfromeqn(pari('y')**2 - F[T[0]]*F[T[1]])); out[T] = rb(E)
    print((m, n), out, flush=True)
