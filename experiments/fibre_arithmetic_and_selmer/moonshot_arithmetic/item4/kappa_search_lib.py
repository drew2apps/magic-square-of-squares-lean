# Written by an AI model (ms), not read by a person.
import math
import cypari2
pari = cypari2.Pari()
def classes(vals):
    n = len(vals); seen = [False]*n; sizes = []
    for i in range(n):
        if seen[i]: continue
        cl = 1; seen[i] = True
        for j in range(i+1, n):
            if not seen[j] and (vals[i] > 0) == (vals[j] > 0) and pari.issquare(vals[i]*vals[j]):
                seen[j] = True; cl += 1
        sizes.append(cl)
    return sorted(sizes, reverse=True)
def cells_int(a, b):
    cells = [1 + i*a + j*b for i in (-1, 0, 1) for j in (-1, 0, 1)]
    if any(c == 0 for c in cells): return None
    den = 1
    for c in cells: den = den * c.denominator // math.gcd(den, c.denominator)
    iv = [int(c*den) for c in cells]
    g = 0
    for v in iv: g = math.gcd(g, v)
    return [v // g for v in iv]
