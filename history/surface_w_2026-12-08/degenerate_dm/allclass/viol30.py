# Written with Claude (an AI model). push4_allclass: the 30 both-odd violation survivors (V1500, both_odd = 1 in
# next/push3/shared/survivors_after_cong.txt) and the status of each side's class in push3_search mw_results. Tier D.
import json
ROOT = '../../'
mw = {}
for line in open(ROOT + 'search/census/mw_results.jsonl'):
    j = json.loads(line); key = (tuple(j['tau']), j['g'])
    if key not in mw or (j.get('ngens', 0) and not mw[key].get('ngens', 0)): mw[key] = j
rows = []
for line in open(ROOT + 'degenerate_dm/heights/survivors_after_cong.txt'):
    if line.startswith('#'): continue
    f = line.split()
    if f[0] != 'V1500' or f[-2] != '1': continue
    tau = (int(f[1]), int(f[2])); sig = (int(f[3]), int(f[4])); g, g2 = int(f[5]), int(f[6])
    n1, rk1, n2, rk2 = int(f[7]), f[9], int(f[10]), f[12]
    s1 = mw.get((tau, g), {}); s2 = mw.get((sig, g2), {})
    rows.append({'tau': tau, 'sigma': sig, 'g': g, 'g2': g2, 'n1': n1, 'rk1': rk1, 'n2': n2, 'rk2': rk2,
                 'gen1': s1.get('gens') if s1.get('ngens') else None, 'gen2': s2.get('gens') if s2.get('ngens') else None,
                 'h1': s1.get('heights'), 'h2': s2.get('heights'), 'halves1': s1.get('halves'), 'halves2': s2.get('halves')})
json.dump(rows, open('viol30.json', 'w'), indent=0, default=list)
for r in rows: print(r['tau'], r['sigma'], r['g'], r['g2'], r['n1'], r['rk1'], 'gen' if r['gen1'] else '-', r['h1'], '|', r['n2'], r['rk2'], 'gen' if r['gen2'] else '-', r['h2'])
