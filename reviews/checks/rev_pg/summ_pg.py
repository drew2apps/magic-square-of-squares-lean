Written with Claude (an AI model)
# REV_PG: summarise out_*.jsonl.  python3 -I -c "$(tail -n +2 summ_pg.py)" out_A.jsonl ...
import sys, json
for fn in sys.argv[1:]:
    rows = []
    for l in open(fn):
        l = l.split(' | ', 1)[1] if l.startswith('Written') else l
        rows.append(json.loads(l))
    nonempty = [r for r in rows if r['nbase'] > 0]
    bad = [r for r in nonempty if r['verdict_Gp'] != 'ok' or r['verdict_beta'] != 'ok' or r['idfail'] or r['i3fail']]
    nb = sum(r['nbase'] for r in rows); ne = sum(r['nev'] for r in rows); nu = sum(r['nund'] for r in rows)
    print(fn, 'jobs', len(rows), 'nonempty', len(nonempty), 'base pts', nb, 'evals', ne, 'undetermined', nu,
          'bad', len(bad), 'idfail', sum(r['idfail'] for r in rows), 'I3fail', sum(r['i3fail'] for r in rows))
    for r in bad:
        print('   BAD', r['k'], r['d'], r['p'], r['pi'], 'Gp', r['seen']['Gp'], 'pred', r['pred_Gp'], r['verdict_Gp'],
              'beta', r['seen']['beta'], r['pred_beta'], r['verdict_beta'], 'ex', {k: v for k, v in r['ex'].items() if k.startswith('Gp') or k.startswith('beta')})
    emp = [(r['k'], r['d'], r['p']) for r in rows if r['nbase'] == 0]
    print('   empty (no point found):', emp[:60], '...' if len(emp) > 60 else '')
    # naive / G1 non-constancy as a control
    nc = [(r['k'], r['d'], r['p']) for r in nonempty if len(r['seen']['naive']) > 1]
    print('   control: naive class non-constant at', len(nc), 'jobs, e.g.', nc[:12])
    modes = {}
    for r in rows:
        for k_, v_ in r['modes'].items(): modes[k_] = modes.get(k_, 0) + v_
    print('   base points by mode:', modes)
