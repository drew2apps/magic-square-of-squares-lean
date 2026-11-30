"""Written by an AI model, not read by a person.

Reproduces the round-12 closures by "pinch" (../seven_cyclotomic/closed_round12.txt: every sign pattern marked
7C-pinch or 7C-C2+pinch) with the engine of this folder (coprime exponents, modular certificate 7G-E-1, resultants
only for the surviving constants), twice:
  (a) with the normal form of round 12 (for 2a supports the third sign is put to +1): the verdict and the set of
      methods must be identical to round 12;
  (b) with the true third sign (elim7.normal_form): the verdict must again be "closed".
Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_eliminations/repro_round12.py
"""
import sys, pathlib, re, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_elim
run_elim.ckpt.clear(); run_elim.save = lambda: None        # own empty table of systems, nothing written to disk
from elim7 import normal_form
print("Written by an AI model, not read by a person.")
n = same_a = closed_b = 0; sup = set(); t0 = time.time()
for ln in (HERE.parent / 'seven_cyclotomic' / 'closed_round12.txt').read_text().splitlines():
    if '|' not in ln or not re.match(r'\s*\d', ln) or 'pinch' not in ln: continue
    f = [x.strip() for x in ln.split('|')]
    k, l = map(int, f[0].split()); vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', f[1])]; fam = f[2]
    for pt in f[3].split(';'):
        m = re.match(r'\s*\(([-\d, ]+)\):(.*)', pt); eps = tuple(map(int, m.group(1).split(','))); st = m.group(2).strip()
        if 'pinch' not in st: continue
        ref = st.replace('7C-', '')
        shape, data, e = normal_form(k, l, vecs, eps, fam)
        e12 = (1, e[1], 1) if shape == '2a' else e
        ra = run_elim.analyse(shape, k, l, data, e12, [])
        rb = run_elim.analyse(shape, k, l, data, e, [])
        n += 1; sup.add((k, l, f[1]))
        va = '+'.join(ra[1]) if ra[0] == 'closed' else 'open'; vb = '+'.join(rb[1]) if rb[0] == 'closed' else 'open'
        same_a += (va == ref); closed_b += (rb[0] == 'closed')
        print(f"{k} {l} | {f[1]} | {eps}: round 12: {ref}; here, round-12 normal form {e12}: {va}; true signs {e}: {vb}")
ck = run_elim.ckpt
print(f"sign patterns: {n} on {len(sup)} supports; identical verdict and methods in the round-12 normal form: {same_a}; closed with the true signs: {closed_b}")
print(f"systems: {len(ck)}; constants: {sum(v['nconst'] for v in ck.values())}; sent to resultants: {sum(len(v['survivors']) for v in ck.values())}")
print(f"(run time {time.time()-t0:.0f} s is printed on stderr only)", file=sys.stderr)
print("# matches" if n >= 10 and same_a == n and closed_b == n else "# DIFFERS")
