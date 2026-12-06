"""Written by an AI model, not read by a person.

M2b_class_step.py (follow-up, precondition 0(i)): the class step with FIVE classes at the pair (r, s) = (56, 5),
by the repository's programs, run as subprocesses in their own directories (nothing of theirs is modified):
  twice-square member (3671, 2551): experiments/census/nine_ratios_routes/NR_step3.py (its own test, and
      through it scripts/census/second_descent/indep_class.py and scripts/census/gauss_descent/gauss_descent.py);
  square-type member (3111, 560):   scripts/census/second_descent/indep_class.py and scripts/census/gauss_descent/gauss_descent.py
      (NR_step3.py's own test is written for the twice-square type only).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_class_step.py
Prints the deciding lines of each program and "# matches" iff every program leaves exactly the two degenerate
tuples.  About 4 minutes.  Deterministic.
"""
import sys
import subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def run(rel, script, args):
    r = subprocess.run([sys.executable, '-I', script] + args, cwd=str(ROOT / rel), capture_output=True, text=True)
    return r.stdout


ok = True
o = run('experiments/census/nine_ratios_routes', 'NR_step3.py', ['3671,2551'])
keep = [l for l in o.splitlines() if any(k in l for k in ('ratio (', 'tuples left', 'last prime', 'left ==', 'repository', 'the two tuples', '# '))]
print('## (3671, 2551), NR_step3.py'); print('\n'.join(l[:230] for l in keep))
ok = ok and 'left == {tau_0, tau_infinity}, distinct: True' in o and 'equal to the degenerate tuples: True' in o and o.strip().endswith('# matches')
o = run('scripts/census/second_descent', 'indep_class.py', ['3111,560'])
keep = [l for l in o.splitlines() if any(k in l for k in ('tuples left', 'degenerate', 'left =='))]
print('## (3111, 560), indep_class.py'); print('\n'.join(l[:230] for l in keep[-8:]))
ok = ok and 'ALL: left == degenerate tuples for every ratio: True' in o
o = run('scripts/census/gauss_descent', 'gauss_descent.py', ['3111,560'])
last = [l for l in o.splitlines() if 'tuples left' in l]
print('## (3111, 560), gauss_descent.py'); print('\n'.join(l[:230] for l in last[-1:]))
ok = ok and bool(last) and 'tuples left 2 ' in last[-1] and 'degenerate solutions present: kept' in last[-1]
print('# matches' if ok else '# DIFFERS')
