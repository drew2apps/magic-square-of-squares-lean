# Written by an AI model (z52), not read by a person.
"""z52: compare z52's own counts with the shipped (HC1), (HC2) outputs.
usage (repository root): python3 -I -B z52_l8_compare.py HC1COUNT PI41_A PI41_B
  HC1COUNT: output of `z52_hc1_count 100000000` (one line per block of 10^6: M, tau, maxtau, triples, pairs);
     compared with the COUNTERS lines of the ten blocks M <= 10^7 (seven_squares/hourglass_fixed_cofactor/) and the
     90 blocks 10^7 < M <= 10^8 (fixed_cofactor_sweeps_extended/data/hc1/).
  PI41_A, PI41_B: output of `z52_pi41 1e9 1e10 9e9` and `z52_pi41 1e10 1e11 1e10` (primes p = 1 mod 4 per range);
     compared with the sum of pk over the two parts of each range in l8-hc-extend/data/hc2/.
Exit 1 on any difference."""
import sys, os, re

def kv(line): return dict(t.split('=', 1) for t in line.split()[1:] if '=' in t)

def main():
    ok = True
    mine = {}
    for line in open(sys.argv[1]):
        c = dict(t.split('=', 1) for t in line.split())
        mine[int(c['lo'])] = c
    files = []
    d0 = 'experiments/seven_squares/hourglass_fixed_cofactor'
    d1 = 'experiments/seven_squares/fixed_cofactor_sweeps_extended/data/hc1'
    for lo in range(0, 10 ** 8, 10 ** 6):
        f = os.path.join(d0 if lo < 10 ** 7 else d1, 'sweep_%d_%d.txt' % (lo, lo + 10 ** 6))
        line = [l for l in open(f) if l.startswith('COUNTERS')][-1]
        c = kv(line)
        for k in ('M', 'tau', 'maxtau', 'triples', 'pairs'):
            if c[k] != mine[lo][k]:
                ok = False; print('HC1 DIFF', f, k, c[k], mine[lo][k])
        files.append(f)
    totM = sum(int(mine[lo]['M']) for lo in mine if lo >= 10 ** 7)
    print('HC1: %d blocks compared (M, tau, maxtau, triples, pairs): %s; eligible M in (10^7, 10^8]: %d; in (0, 10^8]: %d'
          % (len(files), 'all equal' if ok else 'DIFFERENCES', totM, sum(int(mine[lo]['M']) for lo in mine)))
    pi = {}
    for f in sys.argv[2:4]:
        for line in open(f):
            m = re.match(r'\((\d+), (\d+)\] (\d+)', line)
            if m: pi[(int(m.group(1)), int(m.group(2)))] = int(m.group(3))
    ranges = [(10 ** 9, 10 ** 10)] + [(a * 10 ** 10, (a + 1) * 10 ** 10) for a in range(1, 10)]
    tot = 0; ok2 = True
    for lo, hi in ranges:
        s = 0
        for j in (0, 1):
            line = open('experiments/seven_squares/fixed_cofactor_sweeps_extended/data/hc2/k1_%d_%d_%d.txt' % (lo, hi, j)).read().split('\n')[0]
            s += int(kv(line)['pk'])
        tot += s
        if pi.get((lo, hi)) != s: ok2 = False; print('HC2 DIFF', lo, hi, s, pi.get((lo, hi)))
    print('HC2 k = 1: 10 ranges compared: %s; primes p = 1 (mod 4) in (10^9, 10^11]: %d (sieve) / %d (files)'
          % ('all equal' if ok2 else 'DIFFERENCES', sum(pi[r] for r in ranges if r in pi), tot))
    sys.exit(0 if ok and ok2 else 1)

if __name__ == '__main__':
    main()
