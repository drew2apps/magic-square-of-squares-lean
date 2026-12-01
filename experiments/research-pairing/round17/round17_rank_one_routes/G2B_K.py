"""Written by an AI model, not read by a person.

G2B_K.py: for every exceptional pair (r, s) in a range and each of the five routes V, W, B+, B-, D
(G2B_routes.py): PARI's proved upper bound for the rank (ellrank, effort 1; the lower bound is NOT stored: it
depends on PARI's random state, review item 1), the root number, and where the upper bound is 1:
torsion, hhat(section), the 2-part of the section, divisibility of the candidate generator by the primes <= 19
modulo torsion, the values of the 2-isogeny map, K.  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_K.py RMIN RMAX PART NPARTS [--list=r,s;...] [--tag=NAME] [--step=K]

Appends JSON lines to G2B_ranks_data/K_<tag>.jsonl (checkpoint: pairs already there are skipped).
Needs cypari2.  The stored values (upper bound, root number, torsion, heights, K, divisibility) do not depend on
PARI's random state.  About 0.5 s per pair.
"""
print('Written by an AI model, not read by a person.')
import sys
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
import G2B_routes as RT  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith('--')]
rmin, rmax, part, nparts = int(args[0]), int(args[1]), int(args[2]), int(args[3])
plist = G.pairs(rmax, rmin)
tag = '%d_%d_%d' % (rmin, rmax, part)
for a in sys.argv[1:]:
    if a.startswith('--list='):
        plist = [tuple(int(v) for v in q.split(',')) for q in a[7:].split(';')]
    if a.startswith('--tag='):
        tag = a[6:]
    if a.startswith('--step='):
        plist = plist[::int(a[7:])]
d = HERE / 'G2B_ranks_data'
d.mkdir(exist_ok=True)
f = d / ('K_%s.jsonl' % tag)
done = set()
if f.exists():
    for line in f.read_text().splitlines():
        j = json.loads(line); done.add((j['r'], j['s']))
with open(f, 'a') as fh:
    for i, (r, s) in enumerate(plist):
        if i % nparts != part or (r, s) in done:
            continue
        row = {'r': r, 's': s}
        for name in ('V', 'W', 'B+', 'B-', 'D'):
            A = RT.analyse(name, r, s, only_rank1=True)
            del A['route'], A['r'], A['s']
            row[name] = A
        fh.write(json.dumps(row, sort_keys=True) + '\n'); fh.flush()
print('# matches')
