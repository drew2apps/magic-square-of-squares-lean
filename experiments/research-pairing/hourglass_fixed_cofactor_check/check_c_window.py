# Written by an AI model, not read by a person.
"""Review script 3, second part: the unmodified hgm_sweep.c against hgm.solve_M at the top of the ranges
(compare_c.py of the reviewed folder compares them on M <= 4000 only).  Windows: (999000, 1000000] (top of the
sweep of (HC1)) and (9999000, 9999300] (top of the range for which the C source says its 128-bit arithmetic is
meant).  Compiles the original C file into a temporary directory, runs it on each window and compares the twelve
counters (M, tau, pairs0, triples, fourth, pairs, cand, testsB, flagged, zero, vsum, pure) with the sums of the
counters of solve_M over the same cofactors, and the number of event lines / solutions (0 expected on both sides).
Needs gcc.  Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_c_window.py"""
import sys, pathlib, subprocess, tempfile, shutil
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / 'hourglass_fixed_cofactor'
sys.path.insert(0, str(SRC))
import hgm
tmp = pathlib.Path(tempfile.mkdtemp()); ok = True
try:
    exe = tmp / 'hgm_sweep'
    subprocess.run(['gcc', '-O2', '-o', str(exe), str(SRC / 'hgm_sweep.c'), '-lm'], check=True)
    for lo, hi in ((999000, 1000000), (9999000, 9999300)):
        out = subprocess.run([str(exe), str(lo), str(hi)], check=True, capture_output=True, text=True).stdout.splitlines()
        c = dict(x.split('=') for x in out[-1].split()[1:]); events = len(out) - 1
        tot = dict(M=0, tau=0, pairs0=0, triples=0, fourth=0, pairs=0, cand=0, testsB=0, flagged=0, zero=0, vsum=0, pure=0); nsol = 0
        for M in range(lo + 1, hi + 1):
            fac = hgm.eligible(M)
            if not fac: continue
            sols, st = hgm.solve_M(M, fac); nsol += len(sols); tot['M'] += 1; tot['pairs0'] += st.get('pairs0', 0)
            for k in ('tau', 'triples', 'fourth', 'pairs', 'cand', 'testsB', 'flagged', 'zero', 'vsum', 'pure'): tot[k] += st[k]
        same = all(int(c[k]) == v for k, v in tot.items())
        print("window (%d, %d]: cofactors %d, max tau %s, triples %d, Step-B tests %d, vsum %d; 12 counters equal: %s; C event lines %d; solve_M solutions %d"
              % (lo, hi, tot['M'], c['maxtau'], tot['triples'], tot['testsB'], tot['vsum'], same, events, nsol))
        ok &= same and events == 0 and nsol == 0 and tot['vsum'] > 0 and tot['fourth'] > 0
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("# matches" if ok else "# DIFFERS")
