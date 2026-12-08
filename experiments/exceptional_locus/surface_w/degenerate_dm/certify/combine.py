# Written with Claude (an AI model). Tier D. Combine the certified archimedean sups (batch_results.jsonl) with the
# non-archimedean bounds of heights.md F8 (p != 2 proof sketch, p = 2 sketch) into C0* and check C0* < 2.5 h(G).
#   8 C0(1) <= X1 + 2 log c_h,   8 C0(i) <= Xi + 2 log|ab|,   C0* = sqrt(C0(1)^2 + C0(i)^2)
# h(G): PARI ellheight (absolute, PARI normalisation; heights/ghat.json) and the proved lower bound
# h(G) >= (1/2) log(c_h/2) (heights.md C3, from Chan (2.3)). Arithmetic in arb (upper bounds).
# Release 0.9.2 (R092): combines the certified sups (batch_results.jsonl) with h(G) into certified_table_m1.0.md.
# Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import json, math, sys
from flint import arb, ctx
ctx.prec = 128
margin = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
gh = {o['tau']: o for o in json.load(open('../heights/ghat.json'))}
taus = [tuple(map(int, a.split(','))) for a in open('../heights/taus.txt').read().split()]
res = {}
for line in open('batch_results.jsonl'):
    o = json.loads(line)
    if o.get('margin') == margin and o.get('version') == 2: res[o['tau']] = o
gaps = []; rows = []; nok = 0; nok_proved = 0; missing = []; errors = []
for (r, s) in taus:
    tau = f'{r}+{s}i'
    o = res.get(tau)
    if o is None: missing.append(tau); continue
    if 'error' in o or o.get('uncovered', 1) != 0: errors.append((tau, o.get('error'), o.get('uncovered'))); continue
    if not all(d.get('m0') for d in o['discs']) or len(o['discs']) != 4: errors.append((tau, 'disc', None)); continue
    s1, s2 = r*r - s*s, 2*r*s; ab = abs(s1*s1 - s2*s2); ch = s1*s1 + s2*s2
    X1 = arb(o['sup1'])*(1 + arb(2)**-40); Xi = arb(o['supi'])*(1 + arb(2)**-40)   # float -> safe upper bound
    C1 = (X1 + 2*arb(ch).log())/8; Ci = (Xi + 2*arb(ab).log())/8
    Cs = (C1*C1 + Ci*Ci).sqrt()
    hG = gh[tau]['hG']; hl = arb(ch/2).log()/2
    q_pari = Cs/arb(hG); q_proved = Cs/hl
    ok = bool(q_pari < 2.5); okp = bool(q_proved < 2.5)
    nok += ok; nok_proved += okp
    S1 = abs(4*hG - 2*math.log(ch)); Si = 2*math.log((s1 + s2)/abs(s1 - s2))
    gaps.append((o['sup1'] - S1, o['supi'] - Si, tau))
    rows.append((tau, o['sup1'], o['supi'], float(C1.upper()), float(Ci.upper()), float(Cs.upper()), hG,
                 float(hl.lower()), float(q_pari.upper()), float(q_proved.upper()), ok, okp, o['nbox'], round(o['time'], 1)))
print(f'margin {margin}: fibres with results {len(rows)}, missing {len(missing)}, errors {errors}')
print(f'C0* < 2.5 h(G) (PARI h(G)): {nok}/{len(rows)};  C0* < 2.5 * (1/2)log(c_h/2) (proved lower bound): {nok_proved}/{len(rows)}')
if rows:
    print('max C0*/h(G) =', max(x[8] for x in rows), 'at', max(rows, key=lambda x: x[8])[0],
          '; max C0*/((1/2)log(c_h/2)) =', max(x[9] for x in rows), 'at', max(rows, key=lambda x: x[9])[0])
with open(f'certified_table_m{margin}.md', 'w') as f:
    f.write('# Written with Claude (an AI model). Tier D. Certified sup|g_oo^(c)| (ball arithmetic) and C0* per fibre.\n\n')
    f.write('| tau | sup abs g_oo^(1) <= | sup abs g_oo^(i) <= | C0(1) <= | C0(i) <= | C0* <= | h(G) PARI | (1/2)log(c_h/2) | C0*/h(G) | C0*/((1/2)log(c_h/2)) | < 2.5 (PARI) | < 2.5 (proved lb) | boxes | s |\n')
    f.write('|' + '---|'*14 + '\n')
    # upper bounds are rounded up, the proved lower bound (1/2)log(c_h/2) down; h(G) PARI is a numerical value
    for x in rows:
        up = lambda v: f'{math.ceil(v*1e4)/1e4:.4f}'; dn = lambda v: f'{math.floor(v*1e4)/1e4:.4f}'
        cols = [up(x[1]), up(x[2]), up(x[3]), up(x[4]), up(x[5]), f'{x[6]:.4f}', dn(x[7]), up(x[8]), up(x[9])]
        f.write('| ' + ' | '.join([x[0]] + cols + [str(x[10]), str(x[11]), str(x[12]), str(x[13])]) + ' |\n')
print('wrote', f'certified_table_m{margin}.md')
if gaps:
    print('certified sup minus sampled formula: c=1 in [%.4f, %.4f], c=i in [%.4f, %.4f]' % (
        min(g[0] for g in gaps), max(g[0] for g in gaps), min(g[1] for g in gaps), max(g[1] for g in gaps)))
    print('max C0*/h(G) over fibres vs the 110 h(G) threshold of review_r3c: %.3f' % max(x[8] for x in rows))
    print('total boxes %d, total time %.0f s' % (sum(x[12] for x in rows), sum(x[13] for x in rows)))
