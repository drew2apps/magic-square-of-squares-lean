# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder wildA (an input of the reviewed programs). INT094 added this line and made the machine paths relative; nothing else changed.
# Closed-form Q-models: M4a(+-) = (y^2 = x^3 - 27 I4 x - 27 J4)^(+-ab), M6(+-) = (y^2 = x^3 + 27 I6 x + 27 J6/i)^(+-2ab)
# (the descent of M6 from Q(i) to Q is a twist by i = 2 mod squares).
# Written with Claude (an AI model), agent WILDA. Tier D (sympy + PARI).
import sympy as sp, pickle, cypari2, sys, json, math
pari = cypari2.Pari(); pari.allocatemem(10**9)
r, s = sp.symbols('r s')
import os
models = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models46.pkl'), 'rb'))  # INT094: path from this file's folder (it is imported from other folders)
F = {k: (sp.lambdify((r, s), A4, 'math'), sp.lambdify((r, s), A6, 'math'), sp.Poly(A4, r, s), sp.Poly(A6, r, s)) for k, (A4, A6) in models.items()}
def ev(P, R, S): return sum(int(c) * R**i * S**j for (i, j), c in P.terms())
def curves(R, S):
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S; d = a*b
    out = {}
    for k, (_, _, P4, P6) in F.items():
        A4, A6 = ev(P4, R, S), ev(P6, R, S)
        for sg in (1, -1):
            dd = sg*d*(2 if k == 'M6' else 1)
            out[(k, sg)] = pari.ellinit([0, 0, 0, A4*dd**2, A6*dd**3])
    return out
if __name__ == '__main__':
    # compare with the trace-matched data (root numbers per twist) on fibres r <= 20
    data = {}
    for l in open('id46_r120.jsonl'):
        d = json.loads(l)
        if d['st'] == 'ok': data[(d['r'], d['s'])] = d['o']['detail']
    bad = 0; n = 0
    for (R, S), det in list(data.items())[:40]:
        C = curves(R, S)
        for k in ('M4a', 'M6'):
            mine = sorted(int(pari.ellrootno(C[(k, sg)])) for sg in (1, -1))
            theirs = sorted(det[k + sg]['w'] for sg in '+-')
            n += 1
            if mine != theirs: bad += 1; print('mismatch', R, S, k, mine, theirs)
        # isomorphism check of one twist by j and a_p
    print('compared', n, 'pairs; mismatches', bad)
    # also check a_p equality up to the +- twist for 2+i against the trace-matched model
