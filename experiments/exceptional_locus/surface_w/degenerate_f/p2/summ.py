# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
import json, sys
for fn in sys.argv[1:]:
    for l in open(fn):
        if not l.startswith('{'): continue
        o = json.loads(l)
        if 'err' in o: print(o['r'],o['s'],o['X0'],'ERR', o['err']); continue
        print(o['r'], o['s'], o['X0'], 'v', o['pred']['v'], 'v2(X+1)', o['pred']['v2Xp1'], 'v2(X-c)', o['pred']['v2Xc'], 'pred', o['pred']['pred_abs_g2'], '| g2(1)', o['g2']['1'], 'g2(i)', o['g2']['i'], 'psi_i %.4f'%o['psi']['i'], '| g3', o['g3']['1'], o['g3']['i'], 'v3', o['v3'], o['ok2'], o['ok3'])
