"""Written by an AI model (z50), not read by a person.

z50: the k = 4 symmetric case (7H-S-7), torsion part re-checked without hyperellcharpoly:
#J(F_p) from naive point counts of C2 over F_{p^n}, n = 1..g (L-polynomial from the zeta function), p = 5, 7, 11, 13.
torsion of J(Q) injects into J(F_p) for odd good p, so gcd = 1 gives J(Q)_tors = 0.
"""
import cypari2, math
pari = cypari2.Pari()
print("Written by an AI model (z50), not read by a person.")
x = pari('x')
def Sm(m, z):
    a, b = pari(1), z
    for _ in range(m - 1):
        a, b = b, z * b - a
    return b
k = 4
f1 = 4 + x * Sm(k - 1, x + 2)**2
F = pari.simplify(pari.substpol(f1, 'x', -1 / x) * x**(2 * k - 1))
c = pari.pollead(F)
f = pari.simplify(pari.substpol(F, 'x', x / c) * c**(2 * k - 2))
g = 3
print("C2 (k=4) monic model:", f)
def count(p, n):
    # points on y^2 = f over F_q, q = p^n, plus one point at infinity (odd degree)
    q = p**n
    if n == 1:
        tot = 1
        for a in range(p):
            v = pari.Mod(pari.subst(f, 'x', a), p)
            tot += 1 if v == 0 else (2 if pari.issquare(v) else 0)
        return tot
    gen = pari.ffgen(pari.ffinit(p, n), 'a')
    tot = 1
    # enumerate F_q via powers of a primitive element
    prim = pari.ffprimroot(gen)
    elems = [0 * gen]
    z = prim**0
    for _ in range(q - 1):
        elems.append(z)
        z = z * prim
    for a in elems:
        v = pari.subst(f, 'x', a)
        if v == 0:
            tot += 1
        elif pari.issquare(v):
            tot += 2
    return tot
gl = 0
for p in (5, 7, 11, 13):
    N = [count(p, n) for n in range(1, g + 1)]
    # power sums s_n = q^n + 1 - N_n of Frobenius eigenvalues; L(T) = prod (1 - a_i T), coefficients by Newton
    s = [p**n + 1 - N[n - 1] for n in range(1, g + 1)]
    e = [1]
    for n in range(1, g + 1):
        e.append(sum((-1)**(i - 1) * e[n - i] * s[i - 1] for i in range(1, n + 1)) // n)
    # L(T) = 1 - e1 T + e2 T^2 - e3 T^3 + p e2 T^4 - p^2 e1 T^5 + p^3 T^6 (functional equation)
    L = [1, -e[1], e[2], -e[3], p * e[2], -p**2 * e[1], p**3]
    NJ = sum(L)
    cp = pari.hyperellcharpoly(pari.Mod(1, p) * f)
    NJ2 = int(pari.subst(cp, 'x', 1))
    gl = math.gcd(gl, NJ)
    print(f"p = {p}: #C(F_p^n), n=1..3: {N}; #J(F_p) from point counts = {NJ}; hyperellcharpoly gives {NJ2}; agree {NJ == NJ2}")
print(f"gcd = {gl}  -> J(C2)(Q)_tors = 0" if gl == 1 else f"gcd = {gl}")
