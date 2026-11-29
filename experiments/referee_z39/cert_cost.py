#!/usr/bin/env python3
"""Written by an AI model (z39), not read by a person.

Re-implementation, from lean_rank/LeanRank/RankZeroGen.lean itself (not from the generator or cert_probe.py), of
`Cert.check` for y^2 = x(x - e2)(x - e3), evaluated in Lean's order (List.any and && short-circuit; classesOf S =
prods S ++ negatives, prods (p :: S) = prods S ++ map (p * .) (prods S); classOK = good || realExcluded || tables.any
excludedAt), counting every evaluation of a residue test `(...) % M == 0` (the cost unit of cert_probe.py's "work").
It reports (i) whether the check passes, (ii) the exact number of residue tests the kernel would evaluate, and
(iii) cert_probe.py's figure, which counts only the excluding table of each class at 2|L|^3.

Data: the certificate of CERTIFICATE_LIST.md item 2 for (195,28): e2 = 77618, e3 = 49729, S1 = [2, 197, 223],
S2 = [2, 167, 197], good = [(1,1), (1,-1), (2,2), (2,-2)], tables mod 4, 8, 16, 32, 167, 197 in cost order.
"""
import sys


def prods(S):
    if not S:
        return [1]
    rest = prods(S[1:])
    return rest + [S[0] * x for x in rest]


def classesOf(S):
    P = prods(S)
    return P + [-x for x in P]


def sqs(M):
    return sorted({k * k % M for k in range(M)})


def realExcluded(e2, e3, d1, d2):
    rl = [(0, 0 < d1), (e2, 0 < d2), (e3, 0 < d1 * d2)]
    return any(u[1] and (not w[1]) and w[0] <= u[0] for u in rl for w in rl)


def excludedAt_count(e2, e3, d1, d2, p, M, L):
    """Returns (excluded?, number of residue tests evaluated), in Lean's evaluation order."""
    n = len(L)
    # first inner any: first r in L with (d1 s - e2 q - d2 r) % M == 0 ; index lookup by value x = (d1 s - e2 q) % M
    first1 = {}
    for i, r in enumerate(L):
        first1.setdefault((d2 * r) % M, i)
    pos2 = {r: i for i, r in enumerate(L)}
    tests = 0
    for s in L:
        for q in L:
            tests += 0  # the primitivity test `(d1*s) % p == 0 && q % p == 0` is not a residue test mod M
            if (d1 * s) % p == 0 and q % p == 0:
                continue
            x = (d1 * s - e2 * q) % M
            i1 = first1.get(x)
            if i1 is None:
                tests += n
                continue
            tests += i1 + 1
            y = (d1 * d2 * (d1 * s - e3 * q)) % M
            i2 = pos2.get(y)
            if i2 is None:
                tests += n
                continue
            tests += i2 + 1
            return False, tests  # a pair passes: not excluded
    return True, tests


def check(e2, e3, S1, S2, good, mods):
    tables = []
    for M in mods:
        p = min(q for q in range(2, M + 1) if M % q == 0)
        tables.append((p, M, sqs(M)))
    total = 0
    probe_work = 0
    ok = True
    left = []
    for d1 in classesOf(S1):
        for d2 in classesOf(S2):
            if (d1, d2) in good:
                left.append((d1, d2))
                continue
            if realExcluded(e2, e3, d1, d2):
                continue
            hit = False
            for (p, M, L) in tables:
                ex, t = excludedAt_count(e2, e3, d1, d2, p, M, L)
                total += t
                if ex:
                    hit = True
                    probe_work += 2 * len(L) ** 3
                    break
            if not hit:
                ok = False
                left.append((d1, d2, "NOT EXCLUDED"))
    return ok, total, probe_work, left


if __name__ == "__main__":
    print("Written by an AI model (z39), not read by a person.  Output of cert_cost.py.")
    e2, e3 = 77618, 49729
    S1, S2 = [2, 197, 223], [2, 167, 197]
    good = [(1, 1), (1, -1), (2, 2), (2, -2)]
    mods = [4, 8, 16, 32, 167, 197]
    ok, total, pw, left = check(e2, e3, S1, S2, good, mods)
    print(f"(195,28) closing curve y^2 = x(x - {e2})(x - {e3}); S1 = {S1}, S2 = {S2}; good = {good}; tables mod {mods}")
    print(f"  Cert.check passes: {ok}; classes not excluded and not in good: {[c for c in left if len(c) == 3]}")
    print(f"  residue tests evaluated in Lean's order (exact count): {total}")
    print(f"  cert_probe.py's 'work bound' (excluding table only, 2|L|^3 per class): {pw}")
    # sanity: the predicate must not exclude the torsion classes
    for c in good:
        res = [excludedAt_count(e2, e3, c[0], c[1], (2 if M in (4, 8, 16, 32) else M), M, sqs(M))[0] for M in mods]
        print(f"  good class {c}: excluded by some table? {any(res)}; real place? {realExcluded(e2, e3, *c)}")
