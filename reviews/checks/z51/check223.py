# Written by an AI model (z51), not read by a person.
"""z51, task 3: the new second route for (223,167) of NINE_RATIOS.md (NR-1 with quartic 1346 = L1L3L4L6, d = -223):
the quartic's class at s = 0 and its root, the Jacobian of Y^2 = d Q(s) (PARI ellfromeqn) against the stated curve
y^2 = (x - 15782522781480)(x - 17684119744200)(x - 62848260361965), its torsion and PARI ellrank; the mirror case."""
import json, sys, pathlib
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
_H = pathlib.Path(__file__).resolve().parent
R = (_H.parents[2] / 'experiments') if _H.parent.name == 'checks' else pathlib.Path(__import__('os').environ.get('MSS_REPO', '<workspace>/pub16/repo')) / 'experiments'
d = json.load(open(R / 'census' / 'nine_ratios_routes' / 'NR_sheets.json'))['223_167']
print("Written by an AI model (z51), not read by a person.")
e = d['own_descents']['E_roots']
Est = pari.ellinit([0, -sum(e), 0, e[0]*e[1] + e[0]*e[2] + e[1]*e[2], -e[0]*e[1]*e[2]])
ok = True
for case in ('case_0', 'case_infinity'):
    c = d[case]; Q = [int(x) for x in c['Q_coefficients_constant_first']]; dd = c['d']; r = Fr(c['root_r'])
    Qr = sum(Fr(q) * r**i for i, q in enumerate(Q))
    poly = pari('(%s)' % ' + '.join('(%d)*x^%d' % (dd * q, i) for i, q in enumerate(Q)))
    E = pari.ellinit(pari.ellfromeqn(pari('y^2') - poly))
    iso = bool(pari.ellisisom(E, Est)) if hasattr(pari, 'ellisisom') else None
    jeq = E[12] == Est[12]
    c0 = dd * Q[0] if case == 'case_0' else dd * Q[-1]
    sq = pari.issquare(abs(c0))
    print(case, ': Q(root) =', Qr, '; d*Q(c) =', c0, '(|.| square: %s)' % bool(sq), '; j equal to the stated curve:', jeq)
    # isomorphism over Q: compare minimal models
    mE, mS = pari.ellminimalmodel(E), pari.ellminimalmodel(Est)
    same = [mE[i] for i in range(5)] == [mS[i] for i in range(5)]
    twist = None
    if not same:
        for t in (-1, 2, -2):
            Et = pari.ellminimalmodel(pari.ellinit(pari.elltwist(E, t)))
            if [Et[i] for i in range(5)] == [mS[i] for i in range(5)]: twist = t
    print('   minimal model of Jac(Y^2 = dQ) equal to that of the stated curve:', same, '; else equal after the twist by:', twist)
    ok &= (Qr == 0) and bool(sq) and (same or twist == -1)
R_ = pari.ellrank(Est); tors = pari.elltors(Est)
print('stated curve: ellrank [lo, hi, s] =', [int(R_[0]), int(R_[1]), int(R_[2])], '; torsion', tors[1], '; conductor primes', pari.factor(pari.ellglobalred(Est)[0])[0])
ok &= int(R_[1]) == 0 and int(R_[2]) == 0
C0 = pari.ellinit([0, 37241*(13**4 + 15**4), 0, 37241**2 * 13**4 * 15**4, 0])   # 2-isogenous to the chain's curve (review z46)
ps = [int(q) for q in pari.primes(25) if 37241*13*15*223*167*197*30 % int(q)]
same_ap = all(int(pari.ellap(C0, q)) == int(pari.ellap(Est, q)) for q in ps)
print('same a_p as the chain curve class (2-isogenous to RankZero223.Einv) at the good primes up to', ps[-1], ':', same_ap,
      '; conductors equal:', pari.ellglobalred(C0)[0] == pari.ellglobalred(Est)[0])
print('# matches' if ok else '# DIFFERS'); sys.exit(0 if ok else 1)
