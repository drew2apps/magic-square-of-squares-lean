"""Written by an AI model (z28), not read by a person.
Tests the ultrametric mechanism behind Step U and the 'first step' (S2(b)) on NON-solutions: for every multiset of
three vectors in the box and every sign pattern, R = sum eps_x Im(G_x^2) is a nonzero integer; predict v_p(R) and
v_q(R) from the support alone (plus v_p(Re/Im sigma^{2u})) and compare.
  |S_A| = 1 (unique vector with the largest alpha = A > 0): v_p(R) = 2(k - A) exactly;
  |S_A| = 2, third alpha_c < A: v_p(R) = min(2(k-A) + T, V_c) when the two differ and the min < 2(k+A),
        T = v_p(Re sigma^{2u}) if eps_a = eps_b else v_p(Im sigma^{2u}), u = |beta_a - beta_b| (after normalising
        alpha >= 0, flipping eps with the vector), V_c = 2(k - alpha_c) if alpha_c > 0 else v_p(x_c).
The q side: the same with (alpha, pi, k) and (beta, sigma, l) exchanged (vectors renormalised to beta >= 0), which
is where u' = g or 2k - g of shape 2b comes from.
Review z28. Run from this directory:  python3 -I z28_ultra.py   (about 20 s; cypari2): Bremner's square (e = 425) in
detail, then all ordered pairs of primes below 40 with 1 <= k, l <= 4. Ends '# matches' or '# DIFFERS'.
"""
import sys
from itertools import combinations_with_replacement, product
from collections import Counter
import cypari2
pari = cypari2.Pari()
def gm(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def gpw(a, n):
    r = (1, 0)
    for _ in range(n): r = gm(r, a)
    return r
QF = pari('Qfb(1,0,1)')
def gprime(p):
    s = pari.qfbsolve(QF, p); return (abs(int(s[0])), abs(int(s[1])))
def val(n, p):
    if n == 0: return 10**9
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def table(pi, si, k, l):
    pb = (pi[0], -pi[1]); sb = (si[0], -si[1]); t = {}
    for a in range(-k, k+1):
        for b in range(-l, l+1):
            G = gm(gm(gpw(pi, k+a), gpw(pb, k-a)), gm(gpw(si, l+b), gpw(sb, l-b)))
            t[(a, b)] = gm(G, G)[1]
    return t
def predict(vs, eps, k, p, sig, xval):
    """vs: list of 3 vectors (first coord = the prime p's exponent), eps signs. sig: Gaussian prime of the OTHER prime.
    xval(v) = signed Im(G_v^2). Returns predicted v_p(R) or None."""
    w = []
    for v, e in zip(vs, eps):
        if v[0] < 0 or (v[0] == 0 and v[1] < 0): w.append(((-v[0], -v[1]), -e))
        else: w.append((v, e))
    A = max(v[0] for v, _ in w)
    if A == 0: return None
    top = [(v, e) for v, e in w if v[0] == A]
    rest = [(v, e) for v, e in w if v[0] < A]
    if len(top) == 1: return 2 * (k - A)
    if len(top) == 2:
        (va, ea), (vb, eb) = top
        u = abs(va[1] - vb[1])
        if u == 0: return None
        s2u = gpw(sig, 2 * u)
        T = val(s2u[0] if ea == eb else s2u[1], p)
        V1 = 2 * (k - A) + T
        vc, ec = rest[0]
        V2 = 2 * (k - vc[0]) if vc[0] > 0 else val(xval(vc), p)
        if V1 != V2 and min(V1, V2) < 2 * (k + A): return min(V1, V2)
        return None
    return None
def run(p, q, k, l, stats, detail=False):
    pi, si = gprime(p), gprime(q); t = table(pi, si, k, l)
    hp = [(a, b) for a in range(0, k+1) for b in range(-l, l+1) if not (a == 0 and b <= 0)]
    for S in combinations_with_replacement(hp, 3):
        for eps in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)):
            R = sum(e * t[v] for v, e in zip(S, eps))
            stats['triples'] += 1
            if R == 0:
                stats['ZERO'] += 1; continue
            # p side
            pr = predict(list(S), eps, k, p, si, lambda v: t[v])
            if pr is not None:
                stats['p predicted'] += 1
                if val(R, p) != pr: stats['p WRONG'] += 1; print('p WRONG', p, q, k, l, S, eps, R, pr)
            # q side: swap coordinates
            Ssw = [(v[1], v[0]) for v in S]
            pr = predict(Ssw, eps, l, q, pi, lambda v: t[(v[1], v[0])])
            if pr is not None:
                stats['q predicted'] += 1
                if val(R, q) != pr: stats['q WRONG'] += 1; print('q WRONG', p, q, k, l, S, eps, R, pr)
            if detail:
                stats['detail'].append((abs(R), S, eps, val(R, p), val(R, q)))
if __name__ == '__main__':
    # Bremner's square
    st = Counter(); st['detail'] = []
    pi, si = gprime(5), gprime(17); t = table(pi, si, 2, 1)
    inv = {}
    for v, x in t.items():
        if v[0] > 0 or (v[0] == 0 and v[1] > 0): inv[abs(x)] = v
    print('e = 425, pi =', pi, 'sigma =', si, '; x -> (alpha, beta):', sorted(inv.items()))
    print('  Bremner full lines 97104 ->', inv.get(97104), ', 138600 ->', inv.get(138600),
          '; 41496 in x-set:', 41496 in inv, '; 180096 in x-set:', 180096 in inv)
    run(5, 17, 2, 1, st, detail=True)
    det = sorted(st['detail'])
    print('  all multisets x signs for e = 425:', st['triples'], 'zero R:', st['ZERO'], '; p-predictions', st['p predicted'],
          'wrong', st['p WRONG'], '; q-predictions', st['q predicted'], 'wrong', st['q WRONG'])
    print('  five smallest |R| (=|x1+-x2+-x3|): ')
    for d in det[:5]: print('   ', d)
    # triples containing both Bremner vectors
    print('  completions of Bremner pair (2,0),(1,-1):')
    for d in det:
        if (2, 0) in d[1] and (1, -1) in d[1]: print('   ', d)
    okB = (inv.get(97104), inv.get(138600), 41496 in inv, 180096 in inv, det[0][0], st['ZERO'], st['p WRONG'], st['q WRONG']) == ((2, 0), (1, -1), False, False, 1704, 0, 0, 0)
    B, KM = 40, 4
    ps = [int(x) for x in pari.primes([5, B]) if int(x) % 4 == 1]
    st = Counter()
    for p in ps:
        for q in ps:
            if p == q: continue
            for k in range(1, KM+1):
                for l in range(1, KM+1):
                    run(p, q, k, l, st)
    print('general test: primes below', B, 'ordered pairs', len(ps)*(len(ps)-1), 'k,l <=', KM, sorted(st.items()))
    ok = okB and st['ZERO'] == 0 and st['p WRONG'] == 0 and st['q WRONG'] == 0 and st['p predicted'] > 0 and st['q predicted'] > 0
    print('# matches' if ok else '# DIFFERS')
