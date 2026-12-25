# Written with Claude (an AI model), agent C4K. Per-fibre closure inequality of Theorem 108-f^k (independent of Lemmas B3/B4):
# C0*_f = |(C1, Ci)|, 8 C1 = X_i + 2 log (s1 s2)_odd + B2, 8 Ci = X_1 + 2 log(k N^2) + B2 (B1's transported labels),
# X_c = c0sym's certified archimedean bound at rho_f = min(|a|,|b|)/max, B2 = (2 + 2 v_2(s2)) log 2 (P2, both labels),
# against T h(P1') with PARI's h(P1'); T = 72.5 (box N(mu) < 145) and T = 10 (N(mu) < 20).
import sys, json, math; sys.dont_write_bytecode = True
sys.path.insert(0, '../degenerate_sym/classes'); sys.path.insert(0, '../degenerate_sym')
src = open('../degenerate_sym/classes/allclass_sym.py').read().split('rows = []')[0]
ns = {}; exec(compile(src, 'allclass_sym_Xsym', 'exec'), ns); Xsym = ns['Xsym']
sys.path.insert(0, '.')
from ct import fibres
for k in [977, 2753, 1513, 5233, 617, 67609]:
    F = {(r, s): (s1, s2) for (r, s, s1, s2) in fibres(k, 2, 40)}
    worst = 0; n = 0; ok72 = ok10 = 0
    for l in open(f'fibres_fk_k{k}_r2-40.jsonl'):
        o = json.loads(l)
        if not o.get('H'): continue
        s1, s2 = F[tuple(o['tau'])]; a, b = s1 + s2, s1 - s2
        X1, Xi, how = Xsym(abs(a), abs(b)); X1 = float(X1.upper()); Xi = float(Xi.upper())
        mo = abs(s1*s2)
        while mo % 2 == 0: mo //= 2
        v2 = 0; t_ = abs(s2)
        while t_ % 2 == 0: t_ //= 2; v2 += 1
        B2 = (2 + 2*v2)*math.log(2)
        C1 = (Xi + 2*math.log(mo) + B2)/8; Ci = (X1 + 2*math.log(s1*s1 + s2*s2) + B2)/8
        ratio = math.hypot(C1, Ci)/o['h']; worst = max(worst, ratio); n += 1
        ok72 += ratio < 72.5; ok10 += ratio < 10
    print(f'k={k}: H-fibres {n}; max C0*/h(P1\') = {worst:.3f}; < 72.5 on {ok72}; < 10 on {ok10}', flush=True)
