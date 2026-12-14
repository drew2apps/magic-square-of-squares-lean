# Written with Claude (an AI model). Targeted search: is a given unit tuple of classes in the local image at l?
# Split l: split-model charts (localimg.split chart code); inert l: circle charts (verify_all.points). Every hit is an
# explicit l-adic point; a miss after N samples is NOT a proof of absence.
import sys, random, json
sys.path.insert(0, '.')
import cypari2
from verify_all import points
from circimg import red_cls
pari = cypari2.Pari()

def unit_str(k):  # 'e,1,1,1' style from red_cls output
    return k
def search(l, targets, N, seed=1):
    found = {}
    for (A, B, D, E), info in points(l, N, seed=seed, pv0=0.85):
        key = ','.join(red_cls(c[2], l) for c in (A, B, D, E))
        if key in targets and key not in found:
            found[key] = [str(pari.truncate(info[1] + pari(f"O({l}^8)"))), str(pari.truncate(info[2] + pari(f"O({l}^8)"))), info[0]]
            if len(found) == len(targets): break
    return found

if __name__ == '__main__':
    lo, hi, N = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    targets = sys.argv[4].split(';')
    res = {}
    for l in range(lo, hi+1):
        if l < 3 or any(l % q == 0 for q in range(2, int(l**0.5)+1)) or l % 8 not in (1, 7): continue
        f = search(l, set(targets), N)
        res[l] = f
        print(l, l % 8, 'found:', sorted(f), 'missing:', sorted(set(targets) - set(f)), flush=True)
    json.dump(res, open(f'target_{lo}_{hi}.json', 'w'))
