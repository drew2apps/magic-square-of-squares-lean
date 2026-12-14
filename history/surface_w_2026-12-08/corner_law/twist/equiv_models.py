# Written with Claude (an AI model). push4_twist: consistency check of the global pruning. A fibre over T is
# isomorphic to the fibres over conj(T) (with conj(pi)) and over iT (s1 + i s2 -> -s2 + i s1, same pi); the descent
# is run on these differently-coefficiented models of every fibre that was emptied by the GLOBAL pruning (locally
# soluble at every prime used) and must again give an empty set.
import sys, json, glob
sys.path.insert(0, '.')
from twist_sel import forms_twist, selmer_staged
done = agree = bad = 0
for f in sorted(glob.glob('census_k*_r40.jsonl')):
    for x in open(f):
        d = json.loads(x)
        if d['insol'] or d['nsel']: continue
        k = d['k']; c, dd = d['pi']; s1, s2 = d['s']
        for (S1, S2, P) in [(s1, -s2, (c, -dd)), (-s2, s1, (c, dd))]:
            fl = forms_twist(S1, S2, P)
            sel, n0, used, dropped, insol = selmer_staged(fl, S1, S2, k, 200)
            done += 1
            if not sel and not dropped: agree += 1
            else: bad += 1; print('MISMATCH', k, d['tau'], (S1, S2), P, len(sel), insol, dropped)
print('equivalent models of globally-emptied fibres (r <= 40, four k):', done, 'runs, empty', agree, ', non-empty or undetermined', bad)
