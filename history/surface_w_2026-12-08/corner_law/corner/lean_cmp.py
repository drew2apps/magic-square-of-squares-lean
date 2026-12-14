# Written with Claude (an AI model). Compare 17-adic points with the Lean G1 forms (FullSquares m n t, t = (h+f)/(b-d)).
import sys, json
sys.path.insert(0, '.')
import cypari2
from verify_all import points, close
from circimg import red_cls
pari = cypari2.Pari()
l = int(sys.argv[1]); N = int(sys.argv[2]); shown = 0
for (A, B, D, E), info in points(l, N):
    zs = lambda c: (c[0]-c[1], c[0]+c[1])
    b, h = zs(A); d, f = zs(B)        # z2 = b (top), z8 = h (bottom), z4 = d (left), z6 = f (right)
    F = (b+d)**2 + (h+f)**2
    k = red_cls(F, l)
    if k != 'e': continue
    m, n = b+d, h+f; t = (h+f)/(b-d)
    forms = [m*m + n*n*t*t, (m*m+n*n)*(t*t+1)/2, n*n + m*m*t*t, (m*m+n*n)*(t*t+1)/2 - 2*m*n*t, (m*m+n*n)*(t*t+1)/2 + 2*m*n*t]
    print('class(m^2+n^2) =', k, '| forms squares?', [bool(pari.issquare(x)) for x in forms], '| v(m), v(n), v(t):',
          int(pari.valuation(m, l)), int(pari.valuation(n, l)), int(pari.valuation(t, l)))
    # reduce: m/n mod l
    r = m/n
    print('   m/n =', pari.truncate(r + pari(f"O({l}^3)")), ' (m/n)^2+1 mod l:', int(pari.lift(pari.Mod(pari.truncate((r*r+1) + pari(f"O({l}^1)")) if pari.valuation(r, l) >= 0 else 0, l))))
    shown += 1
    if shown >= 4: break
