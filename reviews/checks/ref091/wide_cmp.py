# Written with Claude (an AI model): a program of the separate AI referee REF091, 6 December 2026 (UTC), of the 0.9.1
# candidate; copied by INT31b (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REF091 scratch: with rank_second.WIDE_LOCAL_XS = True (repository's DFull, its own sqrt_mod_p, not patched), does DFull's
# pairing <c, s> agree with round 27's cassels_own.py on the Selmer basis at a sample of the 107 reproducer ratios?
import sys, os, random, time
repo = sys.argv[1]; k = int(sys.argv[2]); seed = int(sys.argv[3])
sys.path.insert(0, os.path.join(repo, 'scripts/census/g1_full'))
sys.path.insert(1, os.path.join(repo, 'experiments/fibre_arithmetic_and_selmer/forced_class/programs'))
import rank_second as RS
from cassels_own import pairing
RS.WIDE_LOCAL_XS = True
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(repo, 'scripts/census/g1_full/local_xs_reproducers.tsv')) if not l.startswith('#')][1:]
rng = random.Random(seed)
pick = [r for r in rows if r[3] != '2'] + rng.sample([r for r in rows if r[3] == '2'], k)
tot = agree = 0
for r in pick:
    m, n = int(r[0]), int(r[1]); t0 = time.time()
    b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    sel = RS.full_selmer2(es, random.Random(1))[2]
    cls = (1, RS.RI.sqfree_part(2*b))
    D = RS.DFull(es, cls)
    for s in sel:
        s = tuple(s); a = D.pairing(s)[0]; o = pairing(m, n, s, seed=1)
        tot += 1; agree += (a == o)
        print(m, n, 'p', r[3], s, 'DFull(wide)', a, 'cassels_own', o, 'AGREE' if a == o else 'DIFF', flush=True)
    print('#', m, n, 'done in %.0f s' % (time.time() - t0), flush=True)
print('total', tot, 'agree', agree)
