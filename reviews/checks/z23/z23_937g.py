"""Written by an AI model (z23), not read by a person. G (my S'/Theta) on the 937 ratios of explore4 and on the 57
ratios of keepers57.txt; tier A with my own code."""
import sys, json, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z, z23_g as G
CL = collections.defaultdict(set)
for l in open(Z.REPO + '/scripts/census/g1_full/modp_classes.txt'):
    p, r = map(int, l.split()); CL[p].add(r)
def tierA(m, n):
    if any(n % p and (m * pow(n, -1, p)) % p in CL[p] for p in CL): return True
    return any(q % 8 == 5 and e % 2 for q, e in Z.fac(m * m + n * n).items())
RP = Z.REPO + '/experiments/local_laws_and_pairings/'
c = collections.Counter()
for f in ('out_997.jsonl', 'out_15000_0.jsonl', 'out_15000_1.jsonl'):
    for l in open(RP + 'explore4/' + f):
        if not l.startswith('{'): continue
        r = json.loads(l); m, n = r['m'], r['n']; s = G.crit(m, n)
        c['937: ratios'] += 1; c['937: G on a side'] += 'G' in s; pa = not tierA(m, n)
        c['937: pass tier A'] += pa; c['937: G on a side and pass tier A'] += pa and 'G' in s
        c['937: E on a side'] += 'E' in s
for l in open(RP + 'pairing_conjecture/keepers57.txt'):
    if l[0] == '#': continue
    m, n = map(int, l.split()[0].split(',')); s = G.crit(m, n)
    c['57: ratios'] += 1; c['57: G on a side'] += 'G' in s; c['57: E on a side'] += 'E' in s; c['57: pass tier A'] += not tierA(m, n)
for k, v in sorted(c.items()): print(k, v)
exp = {'937: ratios': 937, '937: G on a side': 608, '937: pass tier A': 71, '937: G on a side and pass tier A': 54,
       '937: E on a side': 0, '57: ratios': 57, '57: G on a side': 40, '57: E on a side': 0, '57: pass tier A': 57}
print('# matches' if all(c[k] == v for k, v in exp.items()) else '# DIFFERS')
