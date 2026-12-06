"""Written by an AI model, not read by a person.

A second, independent test of q(X_exc) = 0 (and of q(X5) = 0), through the fibration by the ratio.

If q > 0 for a surface fibred over P^1, the Jacobian J of the generic fibre has a non-zero K/k-trace B (an abelian
variety over Q with a map B x K -> J with finite kernel).  The fibre is a (Z/2)^5-cover of the t-line, so J is
isogenous to the product of the Jacobians J_T of its hyperelliptic quotients C_T (31 characters T), and B maps with
finite kernel to one of them.  Then for every prime p and every value y0 mod p at which C_T has good reduction, the
characteristic polynomial of Frobenius of B at p divides that of C_T(y0).  So: if for some prime the greatest common
divisor of these polynomials over all good y0 is 1, then J_T has trivial trace.

  X_exc: base the y-line, x = (y^2 - 1)/(2y) (so x^2 + 1 is a square), C_T: z^2 = (2(t^2+1))^e * prod_{j in S} F_j(x, t)
  X5   : base the x-line, C_T: z^2 = (2(x^2+1)(t^2+1))^e * prod_{j in S} F_j(x, t)

This also answers the coordinator's test: a factor of the Jacobian of the fibre of X5 that is a constant abelian
variety twisted by x^2 + 1 (or 2(x^2+1)) would be a constant factor of the fibre of X_exc over the y-line.

Warning on the choice of primes (found the hard way): at small primes p = 1 mod 4 the test is blind for some
characters, because the 2-power torsion forces the trace (for y^2 = F0 F8 the group has order divisible by 16, so at
p = 29 the trace is -2 on every fibre, and the polynomial of y^2 = F0 F8 L U is the same on every good fibre at
p = 29, 37, 53).  That is not a constant factor: at p = 43 the gcd is 1 for all 26 characters.  One prime with gcd 1
is enough for the argument.

Run from the repository root:  python3 -I experiments/exceptional_locus/xexc_geometry/qcheck.py
"""
import itertools
import cypari2

pari = cypari2.Pari()
pari.allocatemem(512 * 10**6, silent=True)
ok = True
x = pari('x')
PRIMES = [43, 47, 59, 67, 71, 79, 83, 101, 103]


def forms(x0, p):
    """The five quadratics in the variable x (PARI's main variable) at the ratio x0 mod p, without the factor of F4."""
    t = pari('x')
    one = pari.Mod(1, p)
    return {
        '0': (x0**2 + t**2) * one,
        '8': (1 + x0**2 * t**2) * one,
        'L': ((x0 + 1)**2 * (t - 1)**2 + (x0 - 1)**2 * (t + 1)**2) * one,
        'U': ((x0 - 1)**2 * (t - 1)**2 + (x0 + 1)**2 * (t + 1)**2) * one,
        't': 2 * (t**2 + 1) * one,
    }


def run(name, param_values, f4const):
    """param_values(p) -> list of x0 mod p;  f4const(x0) -> the constant multiplying 2(t^2+1) in the centre form."""
    global ok
    print('## %s' % name)
    allgood = True
    for S in itertools.chain.from_iterable(itertools.combinations('08LU', r) for r in range(5)):
        for e in (0, 1):
            g = len(S) + e - 1
            if g < 1:
                continue
            best = None
            for p in PRIMES:
                gg = None
                used = 0
                for x0 in param_values(p):
                    F = forms(x0, p)
                    f = pari.Mod(1, p)
                    for j in S:
                        f = f * F[j]
                    if e:
                        f = f * F['t'] * f4const(x0, p)
                    if pari.poldegree(f) != 2 * g + 2 or pari.poldisc(f) == 0:
                        continue
                    cp = pari.hyperellcharpoly(f)
                    used += 1
                    gg = cp if gg is None else pari.gcd(gg, cp)
                    if pari.poldegree(gg) == 0:
                        break
                d = int(pari.poldegree(gg))
                if best is None or d < best[0]:
                    best = (d, p, used)
                if d == 0:
                    break
            lab = '{' + ','.join(S) + (',4' if e else '') + '}'
            print('   T = %-12s genus %d: gcd of the Frobenius polynomials has degree %d at p = %d (after %d good fibres)'
                  % (lab, g, best[0], best[1], best[2]))
            if best[0] != 0:
                allgood = False
    print(('ok   ' if allgood else 'FAIL ') + '%s: for every one of the 26 characters of positive genus the gcd is 1 at some '
          'prime: no constant factor in the Jacobian of the generic fibre' % name)
    if not allgood:
        ok = False


def y_line(p):
    out = []
    for y0 in range(1, p):
        x0 = pari.Mod(y0 * y0 - 1, p) / pari.Mod(2 * y0, p)
        out.append(x0)
    return out


def x_line(p):
    return [pari.Mod(a, p) for a in range(p)]


run('X_exc over the y-line', y_line, lambda x0, p: pari.Mod(1, p))
print()
run('X5 over the x-line', x_line, lambda x0, p: x0**2 + 1)
print('# matches' if ok else '# DIFFERS')
