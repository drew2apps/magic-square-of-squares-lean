# Copied into the repository by the integrator (I14, run 14), unchanged apart from this line.
"""z31: an independent re-implementation of the L4 search, from the prose of NOTES_L4.md, without the Gaussian-power
parametrisation. Written by an AI model (z31), not read by a person. Experiment, not counted.

For each centre root e, every solution of s^2 + t^2 = 2 e^2 is obtained from PARI's qfbsolve(x^2 + y^2, 2 e^2, 3)
(all solutions, primitive and not, up to the rotations of the form), and the signed deviation set is
D = { e^2 - s^2, e^2 - t^2 } minus 0. Then, in exact integers:
  - |D| = (2a + 1)(2b + 1) - 1 (Lemma 1's count), every x in D has e^2 - x, e^2 + x squares;
  - Lemma 3's divisibility count: #{x in D : p does not divide x} = 2(2b + 1), the same for q, and |Bo| = 4;
  - every relation u + v = w in D, nondegenerate (|u|, |v|, |w| distinct) and degenerate, counted (unpruned);
  - the checksum sum x^2 mod 2^61 - 1 over D, as l4_search.c prints in modes one and two;
  - the CASE3 condition of twop (u, v in Bo, v != -u, p | u + v and q | u + v), from the exact set.
usage: z31_indep.py two Q A B | one P A      (prints one line per range, and the CASE3 centres to a file)"""
import sys, math
import cypari2
pari = cypari2.Pari()

M = (1 << 61) - 1
FORM = pari('Qfb(1,0,1)')

def primes1(Q):
    return [p for p in range(5, Q, 4) if all(p % d for d in range(2, math.isqrt(p) + 1))]

def devset(e):
    n = 2 * e * e
    sols = pari.qfbsolve(FORM, n, 3)
    E2 = e * e
    D = set()
    for st in sols:
        s, t = int(st[0]), int(st[1])
        assert s * s + t * t == n
        for x in (E2 - s * s, E2 - t * t):
            if x: D.add(x)
    for x in D:
        a, b = E2 - x, E2 + x
        assert a >= 0 and math.isqrt(a) ** 2 == a and math.isqrt(b) ** 2 == b
        assert -x in D
    return D

def relations(D):
    nd = dg = 0
    L = list(D)
    for u in L:
        for v in L:
            w = u + v
            if w in D:
                if len({abs(u), abs(v), abs(w)}) == 3: nd += 1
                else: dg += 1
    return nd, dg

def main():
    mode = sys.argv[1]
    if mode == 'one':
        P, A = int(sys.argv[2]), int(sys.argv[3])
        pr = primes1(P); chk = 0; nd = dg = 0; cent = 0; nv = 0; badcount = 0
        for p in pr:
            for a in range(1, A + 1):
                e = p ** a; D = devset(e); cent += 1; nv += len(D)
                if len(D) != 2 * a: badcount += 1
                # Lemma 3, one prime: exactly two deviations (k1 in {0, 2a}) are prime to p
                if sum(1 for x in D if x % p) != 2: badcount += 1
                for x in D: chk = (chk + x * x) % M
                r = relations(D); nd += r[0]; dg += r[1]
        print('z31 one P=%d A=%d primes=%d centres=%d signed_values=%d checksum=%d nondeg=%d deg=%d count_or_lemma3_failures=%d'
              % (P, A, len(pr), cent, nv, chk, nd, dg, badcount))
    else:
        Q, A, B = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        out = open(sys.argv[5], 'w') if len(sys.argv) > 5 else None
        pr = primes1(Q); chk = 0; nd = dg = 0; cent = 0; nv = 0; badcount = 0; case3 = 0; pairs = 0
        for j, q in enumerate(pr):
            for p in pr[:j]:
                pairs += 1
                for a in range(1, A + 1):
                    for b in range(1, B + 1):
                        e = p ** a * q ** b; D = devset(e); cent += 1; nv += len(D)
                        if len(D) != (2 * a + 1) * (2 * b + 1) - 1: badcount += 1
                        Pp = [x for x in D if x % p]; Qq = [x for x in D if x % q]; Bo = [x for x in Pp if x % q]
                        if (len(Pp), len(Qq), len(Bo)) != (2 * (2 * b + 1), 2 * (2 * a + 1), 4): badcount += 1
                        for x in D: chk = (chk + x * x) % M
                        r = relations(D); nd += r[0]; dg += r[1]
                        if any((u + v) % p == 0 and (u + v) % q == 0 for u in Bo for v in Bo if v != -u):
                            case3 += 1
                            if out: out.write('CASE3 p=%d q=%d a=%d b=%d\n' % (p, q, a, b))
        print('z31 two Q=%d A=%d B=%d primes=%d prime_pairs=%d centres=%d values=%d checksum=%d nondeg=%d deg=%d case3=%d count_or_lemma3_failures=%d'
              % (Q, A, B, len(pr), pairs, cent, nv, chk, nd, dg, case3, badcount))

main()
