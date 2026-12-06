# Written by an AI model (z51), not read by a person.
"""z51 task 5: the normal_form that the integrator applied in pub16 (seven_cyclotomic/update_residual.py, text R14)
against the research round-14 one-line patch and against seven_goal_eliminations/elim7.normal_form, on every sign
pattern of every non-side support of the round-10 residual list.  The applied function is extracted from the source
with ast (importing update_residual.py would start its run)."""
import sys, re, ast
from pathlib import Path
_H = Path(__file__).resolve().parent
R = (_H.parents[2] / 'experiments') if _H.parent.name == 'checks' else Path(__import__('os').environ.get('MSS_REPO', '<workspace>/pub16/repo')) / 'experiments'
sys.path.insert(0, str(R / 'seven_squares' / 'seven_goal_eliminations')); sys.path.insert(0, str(R / 'seven_squares' / 'seven_cyclotomic'))
from elim7 import normal_form as nf_13b
src = (R / 'seven_squares' / 'seven_cyclotomic' / 'update_residual.py').read_text()
tree = ast.parse(src)
fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'normal_form'][0]
ns = {}; exec(compile(ast.Module(body=[fn], type_ignores=[]), 'nf_applied', 'exec'), ns); nf_applied = ns['normal_form']
def nf_patch(k, l, vecs, eps, fam):         # research round 14, normal_form.patch
    a, b, c = vecs; ea, eb, ec = eps
    if fam.startswith('2a'): return '2a', (c[0], abs(c[1])), (1, ea*eb, ea*ec)
    if a[1] == -l: a, b, c = (a[0], -a[1]), (b[0], -b[1]), (c[0], -c[1])
    m3, e3 = (c[0], ec) if c[1] == l else (-c[0], -ec)
    return '2b', (b[1], m3), (1, ea*eb, ea*e3)
lines = (R / 'seven_squares' / 'seven_two_primes' / 'residual_k6_l6.txt').read_text().splitlines()
n = a_eq_ref = p_eq_ref = a_eq_p = n0 = 0
for ln in lines:
    f = [x.strip() for x in ln.split('|')]
    if len(f) < 4 or not re.match(r'^\d+ \d+$', f[0]): continue
    k, l = map(int, f[0].split()); fam = f[2]
    if 'side' in fam: continue
    vecs = [ast.literal_eval(v) for v in re.findall(r'\(-?\d+, -?\d+\)', f[1])]
    if fam.startswith('2a') and vecs[2][1] == 0: n0 += 1
    for eps in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]:
        n += 1; ref = nf_13b(k, l, vecs, eps, fam); ap = nf_applied(k, l, vecs, eps, fam); pa = nf_patch(k, l, vecs, eps, fam)
        a_eq_ref += ap == ref; p_eq_ref += pa == ref; a_eq_p += ap == pa
print("Written by an AI model (z51), not read by a person.")
print(f"sign patterns {n}; applied == elim7: {a_eq_ref}; patch == elim7: {p_eq_ref}; applied == patch: {a_eq_p}; 2a supports with n = 0: {n0}")
ok = a_eq_ref == p_eq_ref == a_eq_p == n
print('# matches' if ok else '# DIFFERS'); sys.exit(0 if ok else 1)
