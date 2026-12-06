"""Written by an AI model (z47), not read by a person. Tally of z47's own stage 2 over the files given: distinct
(key, kappa) covered out of the checkpoint's 968, admissible points, undecided cases, agreement with the authors,
elimination variable used, constants with no finite rational point."""
import sys, re, json, collections
ck = json.loads(open(sys.argv[1]).read().split('\n', 1)[1])
want = {(k, c) for k, v in ck.items() for c in v['survivors']}
seen = {}
for f in sys.argv[2:]:
    for ln in open(f):
        m = re.match(r'(.*) kappa=(-?\d+): eliminated (\w+); all finite rational points (.*); admissible (.*); authors \(admissible only\) ([^;]*)(?:; ([\d.]+) s)?$', ln.strip())
        if not m: continue
        key, kap = m.group(1), int(m.group(2))
        seen[(key, kap)] = (m.group(3), m.group(4), m.group(5), m.group(6))
print("Written by an AI model (z47), not read by a person.")
print("constants in the checkpoint:", len(want), " covered by z47:", len(want & set(seen)), " missing:", sorted(want - set(seen))[:5])
adm = [x for x, v in seen.items() if v[2] != '[]']; und = [x for x, v in seen.items() if v[1] == 'None']
print("admissible points found:", len(adm), " undecided:", len(und), " authors' entry [] for all covered:", all(v[3] == '[]' for v in seen.values()))
print("elimination variable used:", dict(collections.Counter(v[0] for v in seen.values())))
nf = [x for x, v in seen.items() if v[1] == '[]']
print("constants with no finite rational point:", len(nf))
open('stage2_nofinite_sel.txt', 'w').write('\n'.join(f"{k}|{c}" for k, c in sorted(nf)) + '\n')
