# Written by an AI model (h1), not read by a person.
# omega_4 and omega_3^2 (MOONSHOT_M3 sec. 10.4 closed forms, chart E = 1, a = alpha/E, b = beta/E) rewritten in the
# chart x = (E - alpha)/beta, y = (E + alpha)/beta as  sum_k A_k dx^k dy^(m-k) / prod (a x + b y + c)^n  (exact, sympy).
import json, sympy as sp
x, y, dx, dy = sp.symbols('x y dx dy')
a = (y - x) / (x + y)
b = 2 / (x + y)
da = sp.diff(a, x) * dx + sp.diff(a, y) * dy
db = sp.diff(b, x) * dx + sp.diff(b, y) * dy
u0 = a * db - b * da
Dab = (1 - a**2) * (1 - b**2) * (1 - (a - b)**2) * (1 - (a + b)**2)
num4 = (u0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2
        + 4 * a * b * da * db * (da**2 + db**2) + 3 * da**2 * db**2)
num3 = u0**3 - a * db**3 + b * da**3
forms = {'omega_4': (num4 / Dab, 4), 'omega_3^2': (num3**2 * (1 - a**2) * (1 - b**2) / Dab**2, 6)}
LINES = {(1, 0, 0): x, (1, 0, -1): x - 1, (1, 0, 1): x + 1, (0, 1, 0): y, (0, 1, -1): y - 1, (0, 1, 1): y + 1,
         (1, 1, 0): x + y, (1, 1, -2): x + y - 2, (1, 1, 2): x + y + 2}
out = {}
for name, (expr, m) in forms.items():
    e = sp.factor(sp.together(expr))
    N, D = sp.fraction(e)
    # D: constant times a product of cell lines (and possibly x + y, which is a cell line here)
    Dp = sp.Poly(D, x, y)
    den = []
    rest = D
    for key, l in LINES.items():
        n = 0
        while sp.rem(sp.Poly(rest, x, y), sp.Poly(l, x, y)).is_zero:
            rest = sp.cancel(rest / l)
            n += 1
        if n:
            den.append(list(key) + [n])
    rest = sp.nsimplify(rest)
    assert rest.is_number, (name, rest)
    Npoly = sp.Poly(sp.expand(N / rest), x, y, dx, dy)
    # clear denominators of the coefficients
    lcm = sp.ilcm(*[sp.Rational(c).q for c in Npoly.coeffs()])
    Npoly = Npoly * lcm
    A = {}
    for (i, j, p, q), c in Npoly.terms():
        assert p + q == m
        A.setdefault(p, {})['%d,%d' % (i, j)] = int(c)
    out[name] = {'m': m, 'A': A, 'den': den, 'scale': str(lcm / rest)}
    print(name, 'm', m, 'den', den, 'terms', len(Npoly.terms()), 'scale', lcm / rest)
open('omegas.json', 'w').write('Written by an AI model (h1), not read by a person.\n' + json.dumps(out))
