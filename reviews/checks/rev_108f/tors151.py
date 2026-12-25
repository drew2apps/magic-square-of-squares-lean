# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_108f. INT094 added this line and made the machine paths relative; nothing else changed.
# rev_108f: elltors over Q(i) of E_D: y^2 = x^3 - D^2 x on all 151 rank-1 E_e0 fibres of B1's r <= 40 list.
# Written with Claude (an AI model).
import json, cypari2
pari = cypari2.Pari(); K = pari.nfinit('w^2+1')
rows = [json.loads(l) for l in open('../../../experiments/exceptional_locus/surface_w/degenerate_f/fibres_f_r40.jsonl')]
r1 = [o for o in rows if o.get('rank') == [1, 1]]
bad = []
for o in r1:
    D = o['D']; t = pari.elltors(pari.ellinit([0, 0, 0, -D*D, 0], K))
    if int(t[0]) != 4 or str(t[1]) != '[2, 2]': bad.append((o['tau'], D, str(t)))
print(len(r1), 'fibres; torsion over Q(i) != Z/2 x Z/2 on:', bad)
