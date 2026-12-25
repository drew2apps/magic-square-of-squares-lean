# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S5 data: on fibres r <= 40, which routes are parity-available and which are certified.
# CM routes (Theorem 108-sym for E_n, B1 for E_e0) need w = -1; the R6 quadruple always has an odd member.
# Written with Claude (an AI model), agent RANKSTONES. Tier D.
import json, collections
roots = {}
for l in open('inputs/roots_r60.jsonl'):
    d = json.loads(l)
    if d['status'] == 'ok': roots[(d['r'], d['s'])] = d['res']
sel = {(d['r'], d['s']): d['o'] for d in map(json.loads, open('inputs/sel_r40.jsonl')) if d['st'] == 'ok'}
bat = {}
for l in open('inputs/batch_r26.jsonl'):
    d = json.loads(l)
    if d['status'] == 'ok': bat[(d['r'], d['s'])] = d['res']
c = collections.Counter(); lst = []
for k, o in sel.items():
    if k not in roots: continue
    wn = list(roots[k]['En'].values())[0][0]; wf = list(roots[k]['Ef'].values())[0][0]
    cm_par = (wn == -1) or (wf == -1)
    odd = [t for t, v in o.items() if v['w'] == -1]
    quad = any(o[t]['hi'] <= o[t]['mu'] - 1 for t in odd)
    c[('CM parity-available' if cm_par else 'CM parity-EXCLUDED', 'quadruple certified' if quad else 'quadruple not certified')] += 1
    if not cm_par and not quad: lst.append(k)
print(dict(c)); print('CM-excluded and quadruple not certified:', lst)
# for r <= 26, what rescues those fibres (BACKWARDS' batch: other factors)
for k in lst:
    if k in bat:
        b = bat[k]; print(k, {f: [tuple(x[:2]) for x in v['ranks'].values()] for f, v in b.items() if 'ranks' in v})
