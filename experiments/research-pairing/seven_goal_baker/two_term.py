# Written by an AI model, not read by a person.
"""7G-B1 and 7G-B3: the half-sum identity and the two-term congruence, tested exactly.

Part A (patterns; no primes involved).  For every support in hgfix.configs_2a / configs_2b with k, l <= 8:
  the three terms of S_q are e_i W_i V_i with W_i in {pi^4k, conj(pi)^4k, p^2j pi^4(k-j), p^2j conj(pi)^4(k-j)};
  their valuations at pi and at conj(pi) are read off the exponents.  Claim (7G-B3): either
    (two-term) at one of the two primes above p the least valuation e is attained once, e is 0 or 2j, and the next
               valuation is e + (4k - 2j)   [so S_q = (one term) modulo P^(e + 4k - 2j)], or
    (forced)   at one of the two primes all three valuations are >= 4k - 2j with j < k, so p^(4k-2j) | c_q, which
               contradicts c_q <= 3 p^2k / q^(2l-2h); or j = k (third line (0, n)) where both descriptions agree.
  The same at q for S_p.  The script counts the supports of each kind and fails if a support is of neither kind.

Part B (exact identities on weighted relations).  Random (p, q, k, l, support, signs, orientation of sigma); the
third line is weighted by the rational number num/den that makes the relation hold (as in the controls of
hgfix).  Then, with weights (den, den, num):
    Im S_q = 0,  q^(4l-2h) | S_q,  |S_q| <= (2 den + |num|) p^2k q^2l,   and the same for S_p;
    the unweighted half-sums (weights 1, 1, 1; not real in general) are never zero.  (A weighted half-sum can be
    zero: the three terms no longer have the same absolute value; such cases are counted.)
Part C.  All weighted relations with p, q in {5, 13, 17, 29}, k, l <= 3 (every support, sign pattern and
orientation of sigma).  For S_q, those whose weight num/den is a unit at p (then the terms have the valuations
at the primes above p of the unweighted problem); for S_p, a unit at q.  The valuations of the three terms are
computed by exact division in Z[i] and compared with the pattern of part A; v_P(c) = e and
S = (least term) modulo P^(e + 4k - 2j) are checked directly (the second is a consequence of the first two
valuations, so it tests the bookkeeping, not a new fact); in the 'forced' pattern P^(4k-2j) | c is checked.
For comparison the size of Yu's upper bound for the same valuation is printed (not a test).

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_baker/two_term.py
"""
import sys, math, random
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bk, hgfix
from bk import gmul, gconj, gauss_prime, gval, gnorm, vint

ok = True
print("Written by an AI model, not read by a person.")

# ---------------------------------------------------------------- Part A
def jh(lines, k, l):
    j = max(k - abs(m) for (m, n) in lines); h = max(l - abs(n) for (m, n) in lines)
    return j, h

def w_vals(m, k):
    """(v_pi, v_conj(pi)) of W(m) = p^(2(k-|m|)) pi^(4m)."""
    j = k - abs(m)
    return (2*j + 4*m, 2*j) if m >= 0 else (2*j, 2*j + 4*(-m))

def classify(vals3, j, k):
    """vals3: list of three pairs (v_pi, v_conj(pi)).  Returns 'two-term e=0', 'two-term e=2j', 'forced' or None."""
    best = None
    for side in (0, 1):
        v = sorted(x[side] for x in vals3)
        if v[0] < v[1] and v[0] in (0, 2*j) and v[1] - v[0] == 4*k - 2*j:
            lab = 'two-term e=0' if v[0] == 0 else 'two-term e=2j'
            if best is None or lab == 'two-term e=0': best = lab
    if best: return best
    for side in (0, 1):
        v = sorted(x[side] for x in vals3)
        if v[0] >= 4*k - 2*j and j < k: return 'forced'
    return None

KL = 8
cntA = {}
nsup = 0
for k in range(1, KL + 1):
    for l in range(1, KL + 1):
        for shape, lst in (('2a', hgfix.configs_2a(k, l)), ('2b', hgfix.configs_2b(k, l))):
            for lines in lst:
                if len(set(lines)) < 3: continue
                nsup += 1
                eps = (1, 1, 1)
                j, h = jh(lines, k, l)
                # at q: orient n >= 0, valuations of the W's at the primes above p
                oq = bk.oriented_q(lines, eps)
                cq = classify([w_vals(m, k) for ((m, n), e) in oq], j, k)
                # at p: orient m >= 0, valuations of the V's at the primes above q (same function, roles exchanged)
                op = bk.oriented_p(lines, eps)
                cp = classify([w_vals(n, l) for ((m, n), e) in op], h, l)
                for side, c in (('q', cq), ('p', cp)):
                    if c is None: ok = False
                    key = (shape, 'S_' + side, str(c))
                    cntA[key] = cntA.get(key, 0) + 1
print("Part A: supports examined (k, l <= %d): %d" % (KL, nsup))
for key in sorted(cntA): print("   ", key, cntA[key])

# ---------------------------------------------------------------- Parts B, C
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
random.seed(20261128)
NB = 4000
nB = 0; nC = 0; nzero = 0; seen = set()
gapstat = {}
maxratio = 0.0
def yu_C(n, d, p):
    return (16*math.e*d)**(2*n + 2) * n**2.5 * math.log(2*n*d) * math.log(2*d) * p / math.log(p)**2
while nB < NB:
    p, q = random.sample(PR, 2); k = random.choice((1, 2, 3, 4)); l = random.choice((1, 2, 3, 4))
    c2a = hgfix.configs_2a(k, l); c2b = hgfix.configs_2b(k, l)
    shape = random.choice(('2a', '2b')) if c2b else '2a'
    lines = random.choice(c2a if shape == '2a' else c2b)
    if len(set(lines)) < 3: continue
    eps = random.choice(hgfix.EPS)
    pi = gauss_prime(p); sg = random.choice((gauss_prime(q), gconj(gauss_prime(q))))
    key = (p, q, k, l, tuple(lines), eps, sg)
    if key in seen: continue
    seen.add(key)
    pw = bk.gpowers(pi, 4*k); sw = bk.gpowers(sg, 4*l)
    xs = [hgfix.xdev(p, k, pw, q, l, sw, m, n) for (m, n) in lines]
    if xs[2] == 0 or eps[0]*xs[0] + eps[1]*xs[1] == 0: continue
    lam = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), eps[2]*xs[2])
    num, den = lam.numerator, lam.denominator
    wts = (den, den, num)
    if hgfix.relation(p, k, pw, q, l, sw, lines, eps, (num, den)) != 0: ok = False
    j, h = jh(lines, k, l)
    nB += 1
    for side, P, a, Q, b, pr in (('q', q, 4*l - 2*h, p, 4*k - 2*j, pi), ('p', p, 4*k - 2*j, q, 4*l - 2*h, sg)):
        S, terms = bk.half_sum(p, k, pw, q, l, sw, lines, eps, wts, side)
        if S[1] != 0: ok = False                       # the relation is Im S = 0
        if S[0] == 0: nzero += 1                       # possible for weights other than +-1 only (see below)
        S1, _ = bk.half_sum(p, k, pw, q, l, sw, lines, eps, (1, 1, 1), side)
        if S1 == (0, 0): ok = False                    # unweighted half-sum: never zero (Lemma 2 of FC)
        if S[0] % P**a: ok = False                     # S = +- c * P^a
        if abs(S[0]) > (2*den + abs(num)) * p**(2*k) * q**(2*l): ok = False

# ---------------------------------------------------------------- Part C (systematic enumeration)
def part_c(p, q, k, l, pi, sg, pw, sw, lines, eps, num, den, j, h):
    """Checks for one weighted relation; returns the number of sides tested."""
    global ok, maxratio
    done = 0
    wts = (den, den, num)
    for side in ('q', 'p'):
        # the congruence for S_q is at a prime above p: the weights must be units at p (and for S_p: at q)
        if side == 'q' and (num*den) % p == 0: continue
        if side == 'p' and (num*den) % q == 0: continue
        S, terms = bk.half_sum(p, k, pw, q, l, sw, lines, eps, wts, side)
        if S == (0, 0): continue
        if side == 'q':
            primes = (pi, gconj(pi)); kk, jj, PP, expo = k, j, p, 4*l - 2*h
            want = classify([w_vals(m, k) for ((m, n), e) in bk.oriented_q(lines, eps)], j, k)
        else:
            primes = (sg, gconj(sg)); kk, jj, PP, expo = l, h, q, 4*k - 2*j
            want = classify([w_vals(n, l) for ((m, n), e) in bk.oriented_p(lines, eps)], h, l)
        found = None
        for pr in primes:
            vs = [gval(t, pr) for t in terms]
            srt = sorted(vs)
            if srt[0] < srt[1] and srt[1] - srt[0] == 4*kk - 2*jj and srt[0] in (0, 2*jj):
                tmin = terms[vs.index(srt[0])]
                diff = (S[0] - tmin[0], S[1] - tmin[1])
                if diff != (0, 0) and gval(diff, pr) < srt[1]: ok = False     # S = (least term) mod P^(e + 4k - 2j)
                if vint(S[0], PP) != srt[0]: ok = False                       # v_P(c) = e
                found = 'two-term e=0' if srt[0] == 0 else 'two-term e=2j'
                if found == 'two-term e=0': break
        if found is None and want != 'forced': ok = False
        if found is not None and want not in (found, 'two-term e=0'): ok = False
        if want == 'forced':
            # then P^(4k-2j) divides the (weighted) c: check it
            if vint(S[0], PP) < 4*kk - 2*jj: ok = False
        gapstat[(side, str(found) if found else 'forced')] = gapstat.get((side, str(found) if found else 'forced'), 0) + 1
        done += 1
        if found is not None and side == 'q':
            # Yu's bound for the same valuation (n = 3, d = 2), for comparison only
            c0 = abs(S[0]) // (q**expo) // (p**(0 if found.endswith('e=0') else 2*j))
            H1 = max(math.log(max(c0, 1)) + h*math.log(q) + math.log(den), 1/(64*math.e**2))
            yu = yu_C(3, 2, p)*H1*0.25*math.log(p)*math.log(q)*math.log(max(3, 4*k, 4*l))
            maxratio = max(maxratio, (4*k - 2*j)/yu)
    return done

CPR = [5, 13, 17, 29]
nCrel = 0; nCsides = 0; nCall = 0
for p in CPR:
    for q in CPR:
        if q == p: continue
        pi = gauss_prime(p)
        for sg in (gauss_prime(q), gconj(gauss_prime(q))):
            for k in (1, 2, 3):
                for l in (1, 2, 3):
                    pw = bk.gpowers(pi, 4*k); sw = bk.gpowers(sg, 4*l)
                    for lines in hgfix.configs_2a(k, l) + hgfix.configs_2b(k, l):
                        if len(set(lines)) < 3: continue
                        xs = [hgfix.xdev(p, k, pw, q, l, sw, m, n) for (m, n) in lines]
                        j, h = jh(lines, k, l)
                        for eps in hgfix.EPS:
                            if xs[2] == 0 or eps[0]*xs[0] + eps[1]*xs[1] == 0: continue
                            nCall += 1
                            lam = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), eps[2]*xs[2])
                            d = part_c(p, q, k, l, pi, sg, pw, sw, lines, eps, lam.numerator, lam.denominator, j, h)
                            nCsides += d; nCrel += bool(d)
                            if lam in (1, -1): ok = False      # would be a seven-square configuration
print("Part B: distinct weighted relations:", nB, "(each: Im S = 0, divisibility and size, for S_q and S_p; unweighted half-sum non-zero)")
print("Part B: weighted half-sums equal to zero (weights other than +-1):", nzero)
print("Part C: weighted relations enumerated (primes %s, k, l <= 3, all supports, signs, orientations):" % CPR, nCall)
print("Part C: relations with the weight a unit at p or at q:", nCrel, "; (relation, side) pairs tested:", nCsides)
for key in sorted(gapstat): print("   ", key, gapstat[key])
print("Part C: largest (4k - 2j) / (Yu's bound) over the q-side cases: %.3g" % maxratio)
print("# matches" if ok else "# DIFFERS")
