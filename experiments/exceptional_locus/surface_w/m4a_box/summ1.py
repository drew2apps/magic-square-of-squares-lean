# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
import json, sys
from collections import Counter
rows=[json.loads(l) for f in sys.argv[1:] for l in open(f)]
err=[r for r in rows if 'err' in r]; ok=[r for r in rows if 'err' not in r]
print('fibres', len(rows), 'errors', len(err), [ (r['r'],r['s'],r['err'][:60]) for r in err][:5])
print('nondeg real candidates:', sum(len(r['nondeg']) for r in ok))
print('real-count per fibre', Counter(len(r['real']) for r in ok), '| X values', Counter(x['X'] for r in ok for x in r['real']))
print('(al,be,T) of real pts', Counter((x['al'],x['be'],x['T']) for r in ok for x in r['real']))
print('deg flags at X=1', Counter((x['deg'],x['L'],x['B'],x['C']) for r in ok for x in r['real'] if x['X']=='1'))
print('flags at X=-1', Counter((x['deg'],x['L'],x['sqX'],x['B'],x['C']) for r in ok for x in r['real'] if x['X']=='-1'))
print('P_M in 2M(K):', Counter(r['P_half_in_K'] for r in ok), '| 2-sat defect of <G+,H>:', Counter(len(r['Ksat_defect']) for r in ok))
print('torsion over K', Counter(str(r['torsK']) for r in ok))
for t in '+-':
    v=[r.get('idx'+t) for r in ok if r.get('idx'+t) is not None]
    print('index G'+t, Counter(v), 'over', len(v), 'rank-1 twists')
rat=[r['hG'+t]/r['logN'] for r in ok for t in '+-' if r.get('idx'+t)==1.0]
if rat: print('h(G)/logN range', round(min(rat),4), round(max(rat),4))
print('both twists rank 1:', sum(1 for r in ok if r.get('idx+')==1.0 and r.get('idx-')==1.0), '| ncase per fibre', Counter(r['ncase'] for r in ok))
print('r range', min(r['r'] for r in ok), max(r['r'] for r in ok), 'max t', max(r['t'] for r in ok))
