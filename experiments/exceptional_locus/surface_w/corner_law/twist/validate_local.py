# Written with Claude (an AI model). push4_twist: independent check of local (in)solubility of twisted fibres at a
# prime l, without the class bookkeeping of sel_review.local_image: recursive enumeration of P^1(Z_l) by residue
# discs; a disc is DEAD if some form takes non-square values on the whole disc (value class fixed: v(C) < depth with
# the class read off C mod l^(v+1) (mod 8 at 2)), a POINT if every form is a nonzero square on the whole disc,
# otherwise it is split. Also, on fibres where the descent says "soluble at l", it reports an explicit point.
import sys, json, math
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist
from sympy import legendre_symbol

def val(n, p):
    if n == 0: return 10**9
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def form_val(f, t1, t2):
    (a, b), (c, d) = f; X = a*t1 + b*t2; Y = c*t1 + d*t2; return X*X + Y*Y

def disc_status(fl, l, t1, t2, depth):
    """disc {(t1 + l^depth x, t2 + l^depth y)} (one coordinate a unit). Returns 'dead', 'point', 'split'."""
    allsq = True
    need = 3 if l == 2 else 1
    for f in fl:
        C = form_val(f, t1, t2)
        v = val(C, l)
        # on the disc, C changes by multiples of l^depth (times linear terms): class fixed if v + need <= depth
        if v + need > depth: allsq = False; continue
        u = C // l**v
        sq = (v % 2 == 0) and ((u % 8 == 1) if l == 2 else legendre_symbol(u % l, l) == 1)
        if not sq: return 'dead'
    return 'point' if allsq else 'split'

def soluble(fl, l, maxdepth=9):
    stack = [(1, t2, 1) for t2 in range(l)] + [(l*j, 1, 1) for j in range(1)]
    # charts: (1, t2) with t2 in Z_l, and (l*x, 1) with x in Z_l
    stack = [((1, t2), 1) for t2 in range(l)] + [((l*x, 1), 2) for x in range(l)]
    undecided = 0
    while stack:
        (t1, t2), dep = stack.pop()
        st = disc_status(fl, l, t1, t2, dep)
        if st == 'point': return True, (t1, t2, dep), undecided
        if st == 'dead': continue
        if dep >= maxdepth: undecided += 1; continue
        M = l**dep
        if t1 == 1 or (t1 % l == 1 and dep >= 1 and t2 % 1 == 0 and False):
            pass
        for z in range(l):
            if (t1, t2)[0] % l != 0:   # chart t1 = 1 (unit): refine t2
                stack.append(((t1, t2 + M*z), dep + 1))
            else:                       # chart t2 = 1: refine t1
                stack.append(((t1 + M*z, t2), dep + 1))
    return False, None, undecided

if __name__ == '__main__':
    import random
    random.seed(7)
    recs = [json.loads(x) for x in open(sys.argv[1])]
    nchk = int(sys.argv[2])
    random.shuffle(recs)
    agree = disagree = und = 0
    for d in recs[:nchk]:
        k = d['k']; pi = tuple(d['pi']); r, s = d['tau']
        s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
        if d['insol']:
            l = d['insol'][0]
            ok, pt, u = soluble(fl, l)
            if ok: disagree += 1; print('DISAGREE (descent: insoluble at', l, ') point', pt, d['tau'], k)
            elif u: und += 1
            else: agree += 1
        else:
            # soluble at every prime used; check an explicit point at 3 random used small primes
            for l in [17, 41, 73]:
                ok, pt, u = soluble(fl, l)
                if ok: agree += 1
                elif u: und += 1
                else: disagree += 1; print('DISAGREE (descent: soluble at', l, ') none found', d['tau'], k)
    print('agree', agree, 'disagree', disagree, 'undecided', und)
