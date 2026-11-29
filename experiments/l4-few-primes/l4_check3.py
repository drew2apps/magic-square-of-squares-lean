"""L4-3: decide the candidate centres that l4_three.c printed, in exact integers. Written by an AI model; not read by a
person. Experiment, not counted; nothing here changes the census.

For each CAND, NINE or COLL line: builds the centre's whole deviation set exactly (l4_exact.dev_set, which also checks
that every value is a deviation), lists every exact relation u + v = w (seven squares; nondegenerate and degenerate
apart) and every exact nine-square relation (u + v and u - v both in D, four distinct classes).
For each CASEA line: the eight deviations prime to p, q and r (computed exactly), and every sum w = u + v (v != -u),
each tested exactly for being a deviation.
Then the SUMMARY lines of the files, added up.
usage: l4_check3.py FILE...   (prints; exits 1 if any exact relation was found)"""
import sys, re, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l4_exact


def centre(line):
    d = dict(re.findall(r'\b(\w)=(\d+)', line))
    return [(int(d['p']), int(d['a'])), (int(d['q']), int(d['b'])), (int(d['r']), int(d['c']))]


def corner_values(fac):
    """{index: x} for the eight indices with every k_j in {0, 2 a_j}, exactly, without the rest of the set."""
    e = 1
    for p, a in fac: e *= p ** a
    ends = []
    for p, a in fac:
        u, v = l4_exact.two_squares(p)
        ends.append({0: l4_exact.gpow((u, -v), 4 * a), 2 * a: l4_exact.gpow((u, v), 4 * a)})
    out = {}
    for idx in itertools.product(*[(0, 2 * a) for _, a in fac]):
        w = (1, 0)
        for j, k in enumerate(idx): w = l4_exact.gmul(w, ends[j][k])
        out[idx] = w[1]
    return e, out


def nine_relations(fac, D):
    cls = {i: min(i, l4_exact.mirror(fac, i)) for i in D}
    byval = {x: i for i, x in D.items()}
    out = []
    for i, x in D.items():
        for j, y in D.items():
            k, m = byval.get(x + y), byval.get(x - y)
            if k is None or m is None: continue
            if len({cls[i], cls[j], cls[k], cls[m]}) == 4: out.append((x, y))
    return out


def main(files):
    kinds = {}; found = []; summ = {}; seen = set()
    for f in files:
        for line in open(f):
            w = line.split()
            if not w: continue
            if w[0] == 'SUMMARY':
                for k, v in re.findall(r'(\w+)=(\d+)\b', line):
                    if k in ('prime_triples', 'centres', 'values', 'cand', 'nine', 'coll', 'casea'):
                        summ[k] = summ.get(k, 0) + int(v)
                continue
            if w[0] not in ('CAND', 'NINE', 'COLL', 'CASEA'): continue
            kinds[w[0]] = kinds.get(w[0], 0) + 1
            fac = centre(line)
            key = (w[0] == 'CASEA', tuple(fac))
            if key in seen: continue
            seen.add(key)
            if w[0] == 'CASEA':
                e, Co = corner_values(fac)
                for i in Co:
                    for j in Co:
                        if j == l4_exact.mirror(fac, i): continue
                        if l4_exact.is_deviation(e, Co[i] + Co[j]): found.append(('CASEA', fac, Co[i], Co[j]))
            else:
                e, D = l4_exact.dev_set(fac)
                nd, dg = l4_exact.relations(fac, D)
                for r in nd: found.append(('seven, nondegenerate', fac, r))
                for r in dg: found.append(('seven, degenerate', fac, r))
                for r in nine_relations(fac, D): found.append(('nine', fac, r))
    print('L4-3 exact check of %s. Written by an AI model; not read by a person. Experiment, not counted.'
          % ' '.join(os.path.basename(f) for f in files))
    print('summary lines added up: ' + ' '.join('%s=%d' % kv for kv in sorted(summ.items())))
    print('candidate lines: ' + (' '.join('%s=%d' % kv for kv in sorted(kinds.items())) or 'none'))
    print('distinct centres decided exactly: %d' % len(seen))
    if found:
        for x in found: print('EXACT RELATION', x)
    else:
        print('exact relations at these centres: none (seven squares: nondegenerate 0, degenerate 0; nine squares 0)')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
