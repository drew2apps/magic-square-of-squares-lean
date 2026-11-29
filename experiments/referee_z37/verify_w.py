# Written by an AI model (z37), not read by a person.
"""Event path of the C program: run the weighted copy ./hgm_sweep_w 0 HI d n for each planted weight (d, d, n), confirm
every printed A4 / B / C0 line exactly (own arithmetic), and compare the confirmed relations with centre root <= E
with fc_mine.solve_weighted (Step A: all placements, no identities; Step B: only the placement with the n-weighted
line low, which is what the C covers; C0).  Usage: python3 -I verify_w.py HI E d,d,n ..."""
import sys, os, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fc_mine import solve_weighted, canon_rel, mul, pw, cj, sigma_of, all_prime_1mod4, is_square
from sympy import factorint
HI, E = int(sys.argv[1]), int(sys.argv[2]); allok = True; totev = {'A4': 0, 'B': 0, 'C0': 0}; totconf = 0; totcmp = 0
for wstr in sys.argv[3:]:
    d, d2, n = map(int, wstr.split(',')); assert d == d2; c = (d, d, n)
    out = subprocess.run(['./hgm_sweep_w', '0', str(HI), str(d), str(n)], capture_output=True, text=True, check=True).stdout
    confA, confB, confC0 = set(), set(), set(); ev = {'A4': 0, 'B': 0, 'C0': 0}; bad = 0
    for line in out.splitlines():
        t = line.split()
        if t[0] == 'COUNTERS': cnt = dict(x.split('=') for x in t[1:]); continue
        ev[t[0]] += 1
        if t[0] == 'A4':
            M = int(t[1]); Wa, Wb, Wc = (int(t[2]), int(t[3])), (int(t[4]), int(t[5])), (int(t[6]), int(t[7]))
            s2, s3, root = int(t[8]), int(t[9]), int(t[10])
            f = factorint(root)
            if len(f) != 1: continue
            (q, l), = f.items()
            if q % 4 != 1 or M % q == 0 or (d*n) % q == 0: continue
            a, b = sigma_of(q)
            for sg in ((a, b), (a, -b)):
                xs = [mul(W, pw(sg, 4*l))[1] for W in (Wa, Wb, Wc)]
                if d*xs[0] + s2*d*xs[1] + s3*n*xs[2] == 0:
                    e = M*q**l
                    assert all(is_square(e*e + abs(x)) and is_square(e*e - abs(x)) for x in xs) and len(set(map(abs, xs))) == 3
                    if e <= E: confA.add((M, q, l, canon_rel([(d, xs[0]), (d, s2*xs[1]), (n, s3*xs[2])])))
        elif t[0] == 'B':
            M = int(t[1]); W1 = (int(t[2]), int(t[3])); W2 = (int(t[4]), int(t[5])); s = int(t[6]); q = int(t[7])
            sg = (int(t[8]), int(t[9])); h = int(t[10]); W3 = (int(t[11]), int(t[12])); e3 = int(t[13]); v = int(t[14])
            assert sg[0]**2 + sg[1]**2 == q
            n3 = v // 4; l = h + n3
            x1 = mul(W1, pw(sg, 4*l))[1]; x2 = mul(W2, pw(sg, 4*l))[1]; x3 = q**(2*h) * mul(W3, pw(sg, 4*n3))[1]
            if x3 and d*x1 + s*d*x2 + e3*n*x3 == 0 and (d*n) % q:
                e = M*q**l
                assert all(is_square(e*e + abs(x)) and is_square(e*e - abs(x)) for x in (x1, x2, x3))
                if e <= E: confB.add((M, q, l, canon_rel([(d, x1), (d, s*x2), (n, e3*x3)])))
        elif t[0] == 'C0':
            M, Xa, Xb, sg, X3 = int(t[1]), int(t[2]), int(t[3]), int(t[4]), int(t[5])
            tt = d*(Xb + sg*Xa); assert abs(tt) == n*X3
            confC0.add((M, canon_rel([(d, Xb), (d, sg*Xa), (n, -(1 if tt > 0 else -1)*X3)])))
    # my solver
    myA, myB, myC0 = set(), set(), set()
    for M in range(5, HI + 1):
        if not all_prime_1mod4(M): continue
        o, C0, zA, zB = solve_weighted(M, c, E)
        for (q, l), rels in o.items():
            for rel, tag in rels.items():
                if tag == 'A': myA.add((M, q, l, rel))
                elif tag in ('B@2', 'Bn0@2'): myB.add((M, q, l, rel))
        for rel in C0: myC0.add((M, rel))
    ok = (confA == myA and confB == myB and confC0 == myC0)
    allok &= ok
    for k in ev: totev[k] += ev[k]
    totconf += len(confA) + len(confB) + len(confC0)
    print(f"weights {c}: events {ev}, confirmed (<=E) A {len(confA)} B {len(confB)} C0 {len(confC0)}; mine A {len(myA)} "
          f"B {len(myB)} C0 {len(myC0)}; zero {cnt['zero']} {'equal' if ok else 'DIFFER'}")
print("total events", totev, "confirmed <= E", totconf, "# matches" if allok else "# DIFFERS")
