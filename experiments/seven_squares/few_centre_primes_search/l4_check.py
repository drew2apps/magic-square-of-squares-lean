"""L4: decide the candidate centres that l4_search.c printed, in exact integers. Written by an AI model; not read by a
person. Experiment, not counted; nothing here changes the census.

For each CAND, DEG or COLL line: builds the centre's whole deviation set exactly (l4_exact.dev_set, which also checks
that every value is a deviation) and lists every exact relation u + v = w, nondegenerate and degenerate apart.
For each CASE3 line (twop mode): the four deviations u prime to p and to q (computed exactly), and the twelve sums
w = u + v (v != -u), each tested exactly for being a deviation (w != 0, e^2 - w and e^2 + w squares).
Then the SUMMARY lines of the files, added up.
usage: l4_check.py FILE...   (prints; exits 1 if any exact relation was found)"""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l4_exact

def centre(line):
    d = dict(re.findall(r'(\w)=(\d+)', line))
    fac = [(int(d['p']), int(d['a']))]
    if 'q' in d: fac.append((int(d['q']), int(d['b'])))
    return fac

def main(files):
    kinds = {}; found = []; summ = {}
    seen = set()
    for f in files:
        for line in open(f):
            w = line.split()
            if not w: continue
            if w[0] == 'SUMMARY':
                for k, v in re.findall(r'(\w+)=(\d+)', line):
                    if k in ('centres', 'values', 'signed_values', 'cand', 'deg', 'coll', 'case3', 'prime_pairs'):
                        summ[k] = summ.get(k, 0) + int(v)
                continue
            if w[0] not in ('CAND', 'DEG', 'COLL', 'CASE3'): continue
            kinds[w[0]] = kinds.get(w[0], 0) + 1
            fac = centre(line)
            key = (w[0] == 'CASE3', tuple(fac))
            if key in seen: continue
            seen.add(key)
            if w[0] == 'CASE3':
                e, Bo = l4_exact.corner_values(fac)
                for i in Bo:
                    for j in Bo:
                        if j == l4_exact.mirror(fac, i): continue
                        if l4_exact.is_deviation(e, Bo[i] + Bo[j]): found.append(('CASE3', fac, Bo[i], Bo[j]))
            else:
                e, D = l4_exact.dev_set(fac)
                nd, dg = l4_exact.relations(fac, D)
                for r in nd: found.append(('nondegenerate', fac, r))
                for r in dg: found.append(('degenerate', fac, r))
    print('L4 exact check of %s. Written by an AI model; not read by a person. Experiment, not counted.' % ' '.join(os.path.basename(f) for f in files))
    print('summary lines added up: ' + ' '.join('%s=%d' % kv for kv in sorted(summ.items())))
    print('candidate lines: ' + (' '.join('%s=%d' % kv for kv in sorted(kinds.items())) or 'none'))
    print('distinct centres decided exactly: %d' % len(seen))
    if found:
        for x in found: print('EXACT RELATION', x)
    else:
        print('exact relations u + v = w found at these centres: none (nondegenerate 0, degenerate 0)')
    return 1 if found else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
