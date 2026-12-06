# Written by an AI model, not read by a person.
"""L8 (round 18, after review z48), (HC2): the rerun of hourglass_fixed_prime_power/sweep.py B lo without the
original Python.  Experiment (tier D), not counted.  It adds
  * the COUNTS lines of hgfix_k1 sweep parts for k = 1 (all parts 0..NP-1 of lo..B must be given),
  * the COUNTS line of `hc2_indep.py range lo B 2` (k >= 2), and
  * hc2_indep.search(p, 1) for every prime the C code deferred (run here),
and prints the lines of sweep.py in its words, so the output can be compared byte for byte with the committed
sweep_0_1e8.txt and sweep_1e8_1e9.txt.  Nothing from hgfix.py or PARI is used.
usage (repository root): python3 -I experiments/seven_squares/fixed_cofactor_sweeps_extended/hc2_rerun.py B LO INDEP_K2_FILE C_PART..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hc2_indep
B, LO, IND = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
tot = dict(pk=0, with_cand=0, cands=0, fourth=0, tests=0, zeroC=0, sols=0); maxk = 0
sols, deferred, parts, NP = [], [], set(), None
for f in sys.argv[4:]:
    for line in open(f):
        if line.startswith('DEFER '): deferred.append(int(line.split()[1]))
        elif line.startswith('SOL '): sols.append(line.strip())
        elif line.startswith('COUNTS '):
            d = dict(x.split('=') for x in line.split()[1:])
            assert int(d['LO']) == LO and int(d['HI']) == B, (f, d)
            j, n = (int(x) for x in d['part'].split('/')); NP = NP or n
            assert n == NP and j not in parts, f; parts.add(j)
            for x in tot: tot[x] += int(d[x])
            if int(d['pk']): maxk = max(maxk, 1)
assert NP and parts == set(range(NP)), 'missing C parts'
for p in sorted(set(deferred)):
    s, st = hc2_indep.search(p, 1)
    tot['pk'] += 1; tot['with_cand'] += st['cands'] > 0
    for x in ('cands', 'fourth', 'tests', 'zeroC'): tot[x] += st[x]
    tot['sols'] += len(s); sols += ['SOLUTION %s' % (t,) for t in s]
seen = 0
for line in open(IND):
    if line.startswith('COUNTS '):
        d = dict(x.split('=') for x in line.split()[1:]); seen += 1
        for x in tot: tot[x] += int(d[x])
        maxk = max(maxk, int(d['maxk']))
    elif line.startswith('SOL '): sols.append(line.strip())
assert seen == 1, IND
print("Written by an AI model, not read by a person.")
print("B =", B, "lo =", LO)
print("prime powers p^k treated:", tot['pk'], " largest k:", maxk)
print("p^k with at least one candidate prime q:", tot['with_cand'], " candidate (p^k, q) pairs:", tot['cands'])
print("fourth-power norms met in the q-free step:", tot['fourth'])
print("exact relation evaluations:", tot['tests'], " zero C (must be 0):", tot['zeroC'])
print("configurations found:", tot['sols'])
for s in sols: print(s if s.startswith('SOLUTION') else 'SOLUTION ' + s)
print("# matches" if tot['sols'] == 0 and tot['zeroC'] == 0 else "# DIFFERS")
print("primes deferred by hgfix_k1 to hc2_indep.search: %d   C parts: %d" % (len(set(deferred)), NP), file=sys.stderr)
