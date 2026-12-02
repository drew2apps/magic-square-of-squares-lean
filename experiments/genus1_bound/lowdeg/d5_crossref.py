"""Written by an AI model (g1f), not read by a person.
Cross-reference of the quintic (and quartic) odd-point configuration lists after the fix of canon() (REFG1B M1).
Checks, with the corrected key (label, image point as the set of cell lines through it, odd set) and the same D4:
  (1) configs_d5all_v3.json (fixed enumeration): 48 classes, pairwise inequivalent;
  (2) G1C's v2 list (39, run in Magma by g1c) is a subset of v3; v3 minus v2 = REFG1B's 9 (configs_d5_missing9.json);
  (3) the S1 = 1 configuration (configs_d5.json) is in v3; the old 35-list (configs_d5all.json) is in v3;
  (4) degree 4: the old configs_d4.json and the fixed configs_d4_v2.json give the same 21 classes;
  (5) transcript g1c_raw.txt: every v2 class has a 'unit' verdict in a request whose input contains it (for the
      four centre-line classes: both cases 'e_1 <> 0' and 'e_1 = 0, e_4 <> 0');
  (6) kill test: the OLD key (label, odd set) merges classes of v3 -> must give 39, and must merge exactly the 9.
  (7) the minimal S1 of each class (T, T2: branch multiplicity >= 1; T1: >= 2; D, D1, S: 0).
usage: python3 d5_crossref.py > d5_crossref.txt"""
import itertools, json, re, sys
from collections import Counter
from fractions import Fraction as Fr
H = __import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/'  # was /home/claude/conductor/g1f/lowdeg/ (i20)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def normp(v):
    lead = next(x for x in v if x != 0); return tuple(Fr(x)/lead for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(normp(cross((1,)+c1, (1,)+c2)), set()).update({c1, c2})
assert sorted(Counter(len(s) for s in pts.values()).items()) == [(2, 12), (3, 8)]
G = []
for sw in (0, 1):
    for si in (1, -1):
        for sj in (1, -1):
            G.append(lambda c, sw=sw, si=si, sj=sj: (si*(c[1] if sw else c[0]), sj*(c[0] if sw else c[1])))
def parse(entry):
    out = []
    for lab, Pstr, odd in entry:
        odd = frozenset(tuple(o) for o in odd)
        if lab == 'S':
            assert len(odd) == 1; thr = odd
        else:
            P = normp(tuple(int(x) for x in Pstr.strip('()').split(',')))
            thr = frozenset(pts[P]); assert odd <= thr, (Pstr, odd)
            n, k = len(thr), len(odd)
            assert lab == {(3, 3): 'T', (3, 2): 'T2', (3, 1): 'T1', (2, 2): 'D', (2, 1): 'D1'}[(n, k)], (lab, n, k)
        out.append((lab, thr, odd))
    return out
def key_new(cf):
    return min(tuple(sorted((lab, tuple(sorted(g(c) for c in thr)), tuple(sorted(g(c) for c in odd))) for lab, thr, odd in cf)) for g in G)
def key_old(cf):
    return min(tuple(sorted((lab,) + tuple(sorted(g(c) for c in odd)) for lab, thr, odd in cf)) for g in G)
def load(fn): return [parse(e) for e in json.load(open(fn))['configs']]
v3 = load(H + 'configs_d5all_v3.json'); v2 = load(H + 'configs_d5all_v2.json'); v1 = load(H + 'configs_d5all.json')
m9 = load(H + 'refg1b_m9/orig_configs_d5_missing9.json'); s1 = load(H + 'configs_d5.json')
K3 = [key_new(c) for c in v3]; K2 = [key_new(c) for c in v2]; K1 = [key_new(c) for c in v1]; KM = [key_new(c) for c in m9]
print('Written by an AI model (g1f), not read by a person. Output of d5_crossref.py.')
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond); print('%-80s %s' % (name, 'OK' if cond else 'FAIL'))
# parity sanity of every v3 class (degree 5: every cell line has an odd number of odd points)
check('(0) every v3 class has an odd number of odd points on every cell line', all(all(Counter(c for _, _, o in cf for c in o)[c] % 2 == 1 for c in CELLS) for cf in v3))
check('(1) v3: 48 classes, pairwise inequivalent', len(v3) == 48 and len(set(K3)) == 48)
check('(2a) v2 (39 run by g1c) pairwise inequivalent and contained in v3', len(set(K2)) == 39 and set(K2) <= set(K3))
check('(2b) v3 minus v2 = REFG1B missing 9 (as sets of classes)', set(K3) - set(K2) == set(KM) and len(set(KM)) == 9)
check('(3a) S1 = 1 configuration (configs_d5.json) in v3', all(key_new(c) in set(K3) for c in s1))
check('(3b) old 35-list (configs_d5all.json, no T1) in v3 and in v2', set(K1) <= set(K2) and len(set(K1)) == 35)
d4o = load(H + 'configs_d4.json'); d4n = load(H + 'configs_d4_v2.json')
check('(4) degree 4: old list and fixed list = the same 21 classes', len(d4n) == 21 and set(map(key_new, d4o)) == set(map(key_new, d4n)) and len(set(map(key_new, d4o))) == 21)
# (5) transcript
raw = open(H + 'magma/g1c_raw.txt').read()
reqs = raw.split('\n=== ')[1:]
verd = {}
for rq in reqs:
    ts = rq.split('\n', 1)[0]
    inp, _, resp = rq.partition('--- response')
    dm = re.search(r'^d := (\d+);', inp, re.M)
    if not dm or dm.group(1) != '5':
        continue
    lines_ = [l.replace('&lt;', '<').replace('&gt;', '>') for l in re.findall(r'<line>([^<]*)</line>', resp)]
    for idx, js in re.findall(r'^// configuration (\d+): (\[.*\])$', inp, re.M):
        k = key_new(parse(json.loads(js)))
        for ln in lines_:
            if re.match(r'degree 5 config %s[:,]' % idx, ln) and 'unit' in ln:
                verd.setdefault(k, set()).add(ln.split(':', 1)[0].split(',', 1)[1].strip() if ',' in ln.split(':')[0] else 'direct')
def closed(v):
    return v is not None and ('direct' in v or ('case e_1 <> 0' in v and 'case e_1 = 0, e_4 <> 0' in v))
check('(5a) every v2 class has a unit verdict (direct, or both e_1 cases) in a request containing it', all(closed(verd.get(k)) for k in K2))
check('(5b) none of the 9 new classes occurs in g1c\'s transcript', all(k not in verd for k in KM))
cs = [K2.index(k) for k in K2 if 'direct' not in verd.get(k, ())]
print('     v2 classes closed only by the e_1 case split:', cs)
# (6) kill test: the old key merges
old = Counter(key_old(c) for c in v3)
check('(6a) kill test: the old key on the 48 classes gives 39 keys', len(old) == 39)
merged = [c for c in v3 if old[key_old(c)] > 1]
check('(6b) every class sharing an old key with another one has a T1 or D1 point', all(any(l in ('T1', 'D1') for l, _, _ in c) for c in merged))
# negative control for key_new: two configurations differing only by the image of a T1 point must get different keys
a = parse([['T1', '(1, 1, 0)', [[-1, -1]]], ['T2', '(1, 1, 0)', [[-1, 0], [-1, 1]]], ['T', '(0, 1, 0)', [[0, -1], [0, 0], [0, 1]]], ['T', '(1, -1, 0)', [[1, -1], [1, 0], [1, 1]]]])
b = parse([['T1', '(1, 0, 1)', [[-1, -1]]], ['T2', '(1, 1, 0)', [[-1, 0], [-1, 1]]], ['T', '(0, 1, 0)', [[0, -1], [0, 0], [0, 1]]], ['T', '(1, -1, 0)', [[1, -1], [1, 0], [1, 1]]]])
check('(6c) control: T1 at (1:1:0) vs T1 at (1:0:1) on the same line: new keys differ, old keys agree', key_new(a) != key_new(b) and key_old(a) == key_old(b))
# (7) minimal S1
def mins1(cf): return sum({'T': 1, 'T2': 1, 'T1': 2}.get(l, 0) for l, _, _ in cf)
print('(7) minimal S1 over the 48 classes:', sorted(Counter(map(mins1, v3)).items()), '; over the new 9:', sorted(Counter(map(mins1, m9)).items()))
print('    v3 index of each REFG1B missing configuration #1..#9:', [K3.index(k) for k in KM])
print('    v3 index -> v2 index:', {i: (K2.index(k) if k in K2 else 'new') for i, k in enumerate(K3)})
print('ALL CHECKS', 'PASS' if ok else 'FAIL')
