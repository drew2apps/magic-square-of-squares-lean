# Written with Claude (an AI model). Tier D. Step 1b: validate Jacobians of the six C_jk by point counts,
# the E_34 Q-reduction, and test whether the mixed E_jk are Q-curves (a_pi vs a_pibar at split primes).
import random, sys
sys.path.insert(0, '.')
from qiq_lib import *
nf = pari('nfinit(y^2+1)')
def red(z, p, root):
    """reduce Mod(u+v y, y^2+1) mod p with y -> root."""
    L = pari.lift(z)
    u = int(pari.polcoef(L, 0)) if True else 0
    # rational coefficients
    c0 = pari.polcoef(L, 0); c1 = pari.polcoef(L, 1)
    return int((c0 + c1*root) % p) if pari.denominator(c0) % p and pari.denominator(c1) % p else None
def count_quartic_Fp(al, be, ga, p):
    tot = 0
    for x in range(p):
        v = (al*x**4 + be*x**2 + ga) % p
        tot += 1 + (0 if v == 0 else (1 if pow(v, (p-1)//2, p) == 1 else -1))
    if al % p: tot += 1 + (1 if pow(al, (p-1)//2, p) == 1 else -1)
    return tot
random.seed(7)
bad = 0; tested = 0
nonQ = {}; report_j = []
for it in range(12):
    while True:
        r, s = random.randint(2, 60), random.randint(1, 59)
        if r > s and (r - s) % 2 and gcd(r, s) == 1: break
    c = random.choice([1, 2, 3, 5, 7, 10, 17, 21])
    T = fibre_data(r, s)
    for (j, k) in [(1,2),(3,4),(1,3),(1,4),(2,3),(2,4)]:
        al, be, ga = quartic((r, s), j, k, c)
        A, B = jac_from_even_quartic(al, be, ga)
        E = pari.ellinit([0, A, 0, B, 0], nf)
        disc = pari.norm(E.disc) if False else None
        for p in [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109]:
            if (T['m']*T['a']*T['b']*c) % p == 0: continue
            for root in [int(pari.lift(pari.sqrt(pari.Mod(-1, p)))), p - int(pari.lift(pari.sqrt(pari.Mod(-1, p))))]:
                al_, be_, ga_ = red(al, p, root), red(be, p, root), red(ga, p, root)
                if None in (al_, be_, ga_): continue
                A_, B_ = red(A, p, root), red(B, p, root)
                if (16*B_*B_*(A_*A_ - 4*B_)) % p == 0: continue
                Ep = pari.ellinit([0, A_, 0, B_, 0], p)
                nE = int(pari.ellcard(Ep)); nC = count_quartic_Fp(al_, be_, ga_, p)
                tested += 1
                if nE != nC: bad += 1; print('count mismatch', r, s, c, j, k, p, nE, nC)
                if (j, k) == (3, 4):
                    # E_34 reduction: Jac C_34 ~ E_ab^(f): y^2 = x(x - c a^2)(x + c b^2) over Q
                    a, b = T['a'], T['b']
                    Eq = pari.ellinit([0, c*(b*b - a*a), 0, -c*c*a*a*b*b, 0], p)
                    if int(pari.ellcard(Eq)) != nE: bad += 1; print('E34 reduction mismatch', r, s, c, p)
        # Q-curve test: a_pi vs a_pibar
        if (j, k) not in [(1,2),(3,4)]:
            diffs = 0
            for p in [5, 13, 17, 29, 37, 41]:
                if (T['m']*T['a']*T['b']*c*2) % p == 0: continue
                prs = pari.idealprimedec(nf, p)
                try:
                    aps = [int(pari.ellap(E, pr)) for pr in prs]
                except Exception as ex:
                    continue
                if aps[0] != aps[1]: diffs += 1
            nonQ[(r, s, c, j, k)] = diffs
            report_j.append(((r, s, c, j, k), str(pari.lift(E.j))[:60]))
print('quartic vs Jacobian point counts at split primes: tested', tested, 'mismatches', bad)
print('mixed pairs: number of split p<=41 with a_pi != a_pibar (>0 proves not a Q-curve):')
nz = sum(1 for v in nonQ.values() if v > 0); print('  proved non-Q-curve:', nz, 'of', len(nonQ))
for k_, v in list(nonQ.items())[:8]: print(' ', k_, v)
