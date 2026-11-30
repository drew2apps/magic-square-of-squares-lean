"""Written by an AI model, not read by a person.

Round 13 update of the residual list for seven squares with centre root p^k q^l, k, l <= 6: applies statement
7G-M-1a of ../seven_goal_modular (mod 8: the side sign patterns with third sign -1 have no solution) to
../seven_cyclotomic/residual_k6_l6_round12.txt, and checks the result one-to-one against the list in
../seven_goal_modular/mod8.txt.  Run from the repository root:
    python3 -I experiments/research-pairing/seven_goal_residual/update13.py
"""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE.parent / 'seven_cyclotomic' / 'residual_k6_l6_round12.txt').read_text().splitlines()
mod8 = (HERE.parent / 'seven_goal_modular' / 'mod8.txt').read_text().splitlines()
closed_ref = set()
for ln in mod8:
    m = re.match(r'\s*(\d+) (\d+) \| (.*?) \| signs \(([-\d, ]+)\) \| .*CLOSED 7G-M-1a', ln)
    if m: closed_ref.add((int(m.group(1)), int(m.group(2)), m.group(3).strip(), tuple(map(int, m.group(4).split(',')))))
out = ["Written by an AI model, not read by a person.",
       "Residual supports, k <= 6, l <= 6, one representative per sigma <-> sigmabar class, after round 13.",
       "Columns as in residual_k6_l6_round12.txt; new: 'r13 CLOSED 7G-M-1a' (mod 8), and 'mu = +3' on the side patterns left."]
closed_here = set(); sup = {}; pat_open = 0; pat_side_open = 0
for ln in src:
    if '|' not in ln or not re.match(r'\s*\d', ln): continue
    f = [x.strip() for x in ln.split('|')]
    k, l = map(int, f[0].split()); fam = f[2]; newp = []
    for pt in f[3].split(';'):
        pt = pt.strip(); m = re.match(r'\(([-\d, ]+)\):(.*)', pt); eps = tuple(map(int, m.group(1).split(','))); st = m.group(2)
        if 'side' in fam and st.startswith('OPEN-side(mu in +-[3])'):
            if eps[2] == -1:
                newp.append(f"{eps}:r13 CLOSED 7G-M-1a"); closed_here.add((k, l, f[1], eps)); continue
            st = 'OPEN-side(mu = +3)'
        if st.startswith('OPEN'):
            pat_open += 1; pat_side_open += ('side' in fam)
        newp.append(f"{eps}:{st}")
    assert any(':OPEN' in x for x in newp), ln       # 7G-M-1a closes no whole support
    key = 'side' if 'side' in fam else fam
    sup[key] = sup.get(key, 0) + 1
    out.append(f"{k} {l} | {f[1]} | {fam} | " + '; '.join(newp))
(HERE / 'residual_k6_l6_round13.txt').write_text('\n'.join(out) + '\n')
same = closed_here == closed_ref
print("supports still open:", sum(sup.values()), sup)
print("side sign patterns closed by 7G-M-1a here:", len(closed_here), "; in mod8.txt:", len(closed_ref), "; same set:", same)
print("open sign patterns left:", pat_open, "of which on side supports:", pat_side_open)
print("# matches" if same and len(closed_here) == 20 and sum(sup.values()) == 86 else "# DIFFERS")
