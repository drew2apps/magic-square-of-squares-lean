# rev_108f: summary of own points. Written with Claude (an AI model).
import json, sys
for l in open('pts.log'):
    if not l.startswith('{'): continue
    o = json.loads(l); c1 = o['ident']['1']; ci = o['ident']['i']; pr = o['pred']
    print('tau=%d+%di d=%s m=%s,%s n=%d v=%d | c=1: log2 %s (resid %.1e) [odd: %s] | pred(-2G0) %s pred(+2G0) %s | places %s | c=i: log2 %s (resid %.1e) odd %s | Psi_i %.4f' % (
        o['r'], o['s'], o['d'], o['m0'], o['m1'], o['n'], pr['v'], c1['coeff'].get('2'), c1['resid'] or -1,
        {p: c for p, c in c1['coeff'].items() if p != '2' and c != '0'}, pr['pred_coeff_log2_c1'], pr['pred_plus2G0'],
        [(p['sgn'], p['absval'], p['v2Xm3p2i'], p['v2Xb2']) for p in pr['places']], ci['coeff'].get('2'), ci['resid'] or -1,
        {p: c for p, c in ci['coeff'].items() if p != '2' and c != '0'}, o['psi']['i']))
