# Written with Claude (an AI model). For the fibres where the bad-prime criterion leaves extra classes, intersect
# with the pair images at good primes p = 1 mod 4 below a bound (F_p enumeration, goodimg.py) and record which good
# primes are needed. Candidates are pairs (g_A, g_B) in K_A x K_B (the kernels of lawcrit.py).
# Usage: extra.py crit.json PMAX out.json
import sys, json, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from goodimg import good_pair_image, is_good, sqrt_tab, chi

def span(basis):
    out = set()
    for k in range(len(basis) + 1):
        for c in itertools.combinations(basis, k):
            m = 1
            for v in c:
                for q in v: m *= q
            # squarefree reduce
            out.add(m)
    return sorted(out)

def sqf(m):
    import cypari2
    return m  # products of distinct basis vectors may repeat primes; handled by residue symbols (squares drop out)

if __name__ == '__main__':
    crit = json.load(open(sys.argv[1])); PMAX = int(sys.argv[2])
    primes = [p for p in range(5, PMAX, 4) if all(p % k for k in range(2, int(p**.5) + 1))]
    tabs = {}
    res = {}; nA = nB = 0; unresolved = []
    for key, C in crit.items():
        if not (C['kA'] or C['kB']): continue
        r, s = map(int, key.split(','))
        GA, GB = span(C['bA']), span(C['bB'])
        cands = {(ga, gb) for ga in GA for gb in GB} - {(1, 1)}
        used = []
        for p in primes:
            if not cands: break
            if not is_good(r, s, p): continue
            sym = {c: (chi(c[0], p), chi(c[1], p)) for c in cands}
            if all(v == (0, 0) for v in sym.values()): continue
            if p not in tabs: tabs[p] = sqrt_tab(p)
            img = good_pair_image(r, s, p, tabs[p])
            kill = {c for c in cands if sym[c] not in img}
            if kill: used.append((p, len(kill))); cands -= kill
        okA = all(c[0] == 1 for c in cands); okB = all(c[1] == 1 for c in cands)
        res[key] = dict(kA=C['kA'], kB=C['kB'], used=used, left=sorted(cands), okA=okA, okB=okB)
        if not okA or not okB:
            unresolved.append(key)
        print(key, 'kA', C['kA'], 'kB', C['kB'], 'good primes used', used, 'left', sorted(cands), flush=True)
    print('unresolved (extra class survives all good p < %d):' % PMAX, len(unresolved), unresolved)
    json.dump(res, open(sys.argv[3], 'w'))
