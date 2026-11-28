"""Written by an AI model (z28), not read by a person.
Review z28. Independent re-implementation of SUNIT_R2.md sec 1-3 (Step U, shapes, rules C L F I P Q E), from the prose only.
Support = multiset of three nonzero vectors (alpha,beta) mod sign, normalised alpha>=0 (alpha=0 => beta>0),
in the box |alpha|<=k, |beta|<=l, primitive: max alpha = k and max |beta| = l. Signs eps are NOT part of the
support; a support is 'closed' iff every sign pattern is closed.
"""
from itertools import combinations_with_replacement, permutations, product
from math import gcd
from fractions import Fraction
from collections import Counter, defaultdict
import sys, json

def norm(v):
    a, b = v
    if a < 0 or (a == 0 and b < 0):
        return (-a, -b)
    return (a, b)

def hp(k, l):
    return [(a, b) for a in range(0, k + 1) for b in range(-l, l + 1) if not (a == 0 and b <= 0)]

def rule_L(S):
    for s in product((1, -1), repeat=3):
        if all(sum(s[i] * S[i][c] for i in range(3)) == 0 for c in range(2)):
            return True
    return False

def rule_F(S):
    for i, j, kk in permutations(range(3)):
        for s1 in (1, -1):
            for s2 in (1, -1):
                if all(S[i][c] + s1 * S[j][c] == s2 * 2 * S[kk][c] for c in range(2)):
                    return True
    return False

def P_exception(k, a):
    fr = Fraction(2 * k, a)
    N, D = fr.numerator, fr.denominator
    return N % 2 == 1 and D % 2 == 1 and ((N - D) % 32 == 0 or (N + D) % 32 == 0)

def classify(S, k, l):
    """Return (shape, closing_rule or None, info)."""
    nA = sum(1 for v in S if v[0] == k)
    nB = sum(1 for v in S if abs(v[1]) == l)
    if nA < 2 or nB < 2:
        return ('U', 'U', None)
    # flip sigma if needed so that (k,l) present
    if (k, l) not in S:
        S = tuple(sorted(norm((a, -b)) for (a, b) in S))
        assert (k, l) in S
    if len(set(S)) < 3:
        return ('2c', 'C', S)
    if (k, -l) in S:
        shape = '2a'
        vc = [v for v in S if v not in ((k, l), (k, -l))]
        assert len(vc) == 1
        vc = vc[0]
        info = vc
    else:
        others = list(S)
        others.remove((k, l))
        A = [v for v in others if v[0] == k]
        B = [v for v in others if abs(v[1]) == l]
        assert len(A) == 1 and len(B) == 1 and A[0] != B[0], (S, k, l)
        shape = '2b'
        vb, vc = A[0], B[0]
        info = (vb, vc)
    if rule_L(S):
        return (shape, 'L', S)
    if rule_F(S):
        return (shape, 'F', S)
    if shape == '2b':
        vb, vc = info
        g = k - vc[0]
        u = l - vb[1]
        h = l - abs(vb[1])
        up = g if vc[1] == l else 2 * k - g
        if 4 * g * h >= u * up:
            return (shape, 'I', S)
        return (shape, None, S)
    # 2a: two types
    a, b = vc
    sc = []  # rules closing sin-cos type
    cs = []  # rules closing cos-sin type
    if b == 0 and 0 < a < k:
        if not P_exception(k, a):
            sc.append('P')
        if (a // gcd(k, a)) % 2 == 1:
            cs.append('Q')
        if k == 3 and a == 2:
            cs.append('E')
    if a == 0 and 0 < b < l:
        if not P_exception(l, b):
            cs.append('P')
        if (b // gcd(l, b)) % 2 == 1:
            sc.append('Q')
        if l == 3 and b == 2:
            sc.append('E')
    if sc and cs:
        return (shape, sc[0] + '+' + cs[0], S)
    return (shape, None, (S, 'sc closed by ' + (sc[0] if sc else '-'), 'cs closed by ' + (cs[0] if cs else '-')))

if __name__ == "__main__":  # (stand-alone table, not used by z28_patterns.py)
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    tot = Counter()
    per = {}
    openlist = []
    for k in range(1, K + 1):
        for l in range(1, K + 1):
            V = hp(k, l)
            c = Counter()
            for S in combinations_with_replacement(V, 3):
                if max(v[0] for v in S) != k or max(abs(v[1]) for v in S) != l:
                    continue
                shape, rule, info = classify(S, k, l)
                c['all'] += 1
                c[shape] += 1
                c['rule ' + str(rule)] += 1
                if rule is None:
                    openlist.append((k, l, S, shape, str(info)))
            per[(k, l)] = c
            tot.update(c)
    print('total', dict(tot))
    for (k, l), c in sorted(per.items()):
        print(k, l, 'supports', c['all'], 'U', c['U'], '2c', c['2c'], '2a', c['2a'], '2b', c['2b'], 'open', c['rule None'],
              {r: v for r, v in c.items() if r.startswith('rule') and r not in ('rule U', 'rule None')})
