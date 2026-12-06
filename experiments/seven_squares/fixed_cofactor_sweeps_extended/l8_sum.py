# Written by an AI model, not read by a person.
"""L8 (round 20): sums the shipped (HC1) and (HC2) outputs and checks that they are complete.  Experiment, not counted.

usage (repository root):  python3 -I -B experiments/seven_squares/fixed_cofactor_sweeps_extended/l8_sum.py experiments/seven_squares/fixed_cofactor_sweeps_extended/data
Checks, and exits 1 if any fails:
  hc1/  one file per block of 10^6, 10^7 < M <= 10^8, with no gap or overlap; each file is exactly one COUNTERS line
        whose lo, hi match its name; sol0 = flagged = zero = pure = 0 in every block.
  hc2/  k = 1: two parts (0/2, 1/2) for each range 10^9..10^10, then each 10^10 to 10^11; each file one COUNTS line
        with fourth = zeroC = sols = deferred = 0.  k >= 2: one COUNTS line for 10^9 < p^k <= 10^11 with sols = 0.
Prints the totals."""
import os
import sys


def kv(line):
    return dict(t.split('=', 1) for t in line.split()[1:])


def lines_of(path):
    with open(path) as f:
        return [l for l in f.read().split('\n') if l]


def main():
    D = sys.argv[1]
    bad = []
    # (HC1)
    blocks = {}
    for name in os.listdir(os.path.join(D, 'hc1')):
        if not name.startswith('sweep_'): continue
        lo, hi = map(int, name[len('sweep_'):-len('.txt')].split('_'))
        L = lines_of(os.path.join(D, 'hc1', name))
        if len(L) != 1 or not L[0].startswith('COUNTERS '): bad.append('hc1 %s: not one COUNTERS line' % name); continue
        c = kv(L[0])
        if (int(c['lo']), int(c['hi'])) != (lo, hi): bad.append('hc1 %s: lo/hi differ from the name' % name)
        for x in ('sol0', 'flagged', 'zero', 'pure'):
            if c[x] != '0': bad.append('hc1 %s: %s=%s' % (name, x, c[x]))
        blocks[lo] = (hi, c)
    want = list(range(10 ** 7, 10 ** 8, 10 ** 6))
    if sorted(blocks) != want or any(blocks[lo][0] != lo + 10 ** 6 for lo in blocks):
        bad.append('hc1: blocks do not tile 10^7 < M <= 10^8')
    tot1 = {}
    for lo in blocks:
        for x, v in blocks[lo][1].items():
            if x in ('lo', 'hi'): continue
            tot1[x] = max(tot1.get(x, 0), int(v)) if x == 'maxtau' else tot1.get(x, 0) + int(v)
    print('HC1 blocks=%d ' % len(blocks) + ' '.join('%s=%d' % (x, tot1[x]) for x in sorted(tot1)))
    # (HC2), k = 1
    ranges = [(10 ** 9, 10 ** 10)] + [(a * 10 ** 10, (a + 1) * 10 ** 10) for a in range(1, 10)]
    tot2 = {}
    for lo, hi in ranges:
        for j in (0, 1):
            name = 'k1_%d_%d_%d.txt' % (lo, hi, j)
            p = os.path.join(D, 'hc2', name)
            if not os.path.exists(p): bad.append('hc2 %s missing' % name); continue
            L = lines_of(p)
            if len(L) != 1 or not L[0].startswith('COUNTS '): bad.append('hc2 %s: not one COUNTS line' % name); continue
            c = kv(L[0])
            if (int(c['LO']), int(c['HI']), c['part']) != (lo, hi, '%d/2' % j): bad.append('hc2 %s: header' % name)
            for x in ('fourth', 'zeroC', 'sols', 'deferred'):
                if c[x] != '0': bad.append('hc2 %s: %s=%s' % (name, x, c[x]))
            for x in ('pk', 'with_cand', 'cands', 'tests'): tot2[x] = tot2.get(x, 0) + int(c[x])
    print('HC2 k=1 jobs=20 ' + ' '.join('%s=%d' % (x, tot2.get(x, 0)) for x in ('pk', 'with_cand', 'cands', 'tests')))
    L = lines_of(os.path.join(D, 'hc2', 'k2_1e9_1e11.txt'))
    if len(L) != 1 or not L[0].startswith('COUNTS ') or kv(L[0])['sols'] != '0' or kv(L[0])['zeroC'] != '0':
        bad.append('hc2 k2: not one COUNTS line with sols=0 zeroC=0')
    else:
        print('HC2 k>=2 ' + L[0][len('COUNTS '):])
    for b in bad: print('FAIL', b)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
