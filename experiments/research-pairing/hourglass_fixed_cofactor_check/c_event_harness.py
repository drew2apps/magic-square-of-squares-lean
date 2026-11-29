# Written by an AI model, not read by a person.
"""Review script 3: does the event path of hgm_sweep.c (lines A4 and B) fire on a genuine positive, and does the
arithmetic of verify_flags.py confirm it?

No positive exists for the real problem in the range tested, so the same weakening as in check_brute_vs_solveM.py
is used: a weight num/den on the third line.  This script
  1. makes a copy of ../hourglass_fixed_cofactor/hgm_sweep.c in a temporary directory with THREE textual changes
     (each pattern must occur exactly once in the source, otherwise the script stops):
       a. the Step-A loop header gets a loop over the three positions of the weighted line (as hgm.solve_M does),
       b. the Step-A sum H becomes   WD*(W_i + s2 W_j) + WN*s3*W_k,
       c. the Step-B sum H' becomes  WD*base + WN*e3*W_t,
       d. the l = 0 test "X[a] + X[b] is a deviation" becomes "WD*(X[a] + X[b])/WN is a deviation";
     everything else (factor base, square-factor search, rotation, fourth-power test, filters, printing) is the
     original text;
  2. makes a copy of verify_flags.py with the two corresponding changes (the sum H in the A4 branch, the final
     relation in the B branch) and the import path of hgm;
  3. for nine weights taken from the brute-force comparison (three with Step-A positives, three with Step-B
     positives whose third line has n = 0, three with 0 < n < l) compiles and runs the C copy on 0 < M <= 700, runs
     the verify copy on its output, and compares
       - the C counters with the sums of the counters of hgm.solve_M(M, coef3) over the same M,
       - the set of configurations confirmed from C event lines with the set returned by hgm.solve_M;
  4. for five weights (the reduced fractions (x1 + x2)/x3 with the smallest max(num, den) that occur between three
     distinct deviations of one centre root M <= 700, read from brute_lines.txt, l = 0) compares the C0 lines of the
     C copy with the brute-force list of pairs (hgm.solve_M has no weighted l = 0 step, so the reference here is the
     brute force only).
The original programs are not modified.  Needs gcc.
Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/c_event_harness.py"""
import sys, pathlib, subprocess, tempfile, shutil
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / 'hourglass_fixed_cofactor'
sys.path.insert(0, str(SRC)); sys.path.insert(0, str(HERE))
import hgm, math, os
from bf_common import load_cases

def replace_once(text, old, new):
    assert text.count(old) == 1, ("pattern must occur exactly once", old, text.count(old))
    return text.replace(old, new)

c = (SRC / 'hgm_sweep.c').read_text()
c = replace_once(c,
    "for(int i=0;i<T;i++) for(int j=i+1;j<T;j++) for(int k=j+1;k<T;k++) for(int s2=1;s2>=-1;s2-=2) for(int s3=1;s3>=-1;s3-=2){\n    c_triples++;",
    "for(int i0=0;i0<T;i0++) for(int j0=i0+1;j0<T;j0++) for(int k0=j0+1;k0<T;k0++) for(int pm=0;pm<3;pm++) for(int s2=1;s2>=-1;s2-=2) for(int s3=1;s3>=-1;s3-=2){\n"
    "    int i=(pm<2?i0:j0), j=(pm==0?j0:k0), k=(pm==0?k0:(pm==1?j0:i0));\n    c_triples++;")
c = replace_once(c, "i64 hr=W[i].re+s2*W[j].re+s3*W[k].re, hi=W[i].im+s2*W[j].im+s3*W[k].im;",
                    "i64 hr=WD*(W[i].re+s2*W[j].re)+WN*s3*W[k].re, hi=WD*(W[i].im+s2*W[j].im)+WN*s3*W[k].im;")
c = replace_once(c, "i64 hr=base.re+e3*W[t].re, hi=base.im+e3*W[t].im;",
                    "i64 hr=WD*base.re+WN*e3*W[t].re, hi=WD*base.im+WN*e3*W[t].im;")
c = replace_once(c, "u64 s=X[a]+X[b];", "u64 s=(X[a]+X[b])*WD; if(s%WN) continue; s/=WN;")
v = (SRC / 'verify_flags.py').read_text()
v = replace_once(v, "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))",
                    "sys.path.insert(0, %r); WN = int(os.environ['WN']); WD = int(os.environ['WD'])" % str(SRC))
v = replace_once(v, "H = (W[0][0] + s2*W[1][0] + s3*W[2][0], W[0][1] + s2*W[1][1] + s3*W[2][1])",
                    "H = (WD*(W[0][0] + s2*W[1][0]) + WN*s3*W[2][0], WD*(W[0][1] + s2*W[1][1]) + WN*s3*W[2][1])")
v = replace_once(v, "if x3 != 0 and x1 + s*x2 + e3*x3 == 0: sols.append(line.strip())",
                    "if x3 != 0 and WD*(x1 + s*x2) + WN*e3*x3 == 0: sols.append(line.strip())")

WEIGHTS = [(6, 7), (5, 8), (10, 7), (46, 75), (79, 264), (61, 289), (11, 21), (183, 196), (178, 273)]
HI = 700
tmp = pathlib.Path(tempfile.mkdtemp())
ok = True
try:
    (tmp / 'w.c').write_text(c); (tmp / 'vf.py').write_text(v)
    elig = [(M, hgm.eligible(M)) for M in range(5, HI + 1)]; elig = [(M, f) for M, f in elig if f]
    grand = dict(A4=0, B=0, conf=0, py=0)
    for (nu, de) in WEIGHTS:
        exe = tmp / ('w_%d_%d' % (nu, de))
        subprocess.run(['gcc', '-O2', '-DWN=%dLL' % nu, '-DWD=%dLL' % de, '-o', str(exe), str(tmp / 'w.c'), '-lm'], check=True)
        out = subprocess.run([str(exe), '0', str(HI)], check=True, capture_output=True, text=True).stdout
        (tmp / 'out.txt').write_text(out)
        env = dict(os.environ, WN=str(nu), WD=str(de))
        vout = subprocess.run([sys.executable, '-I', str(tmp / 'vf.py'), str(tmp / 'out.txt')], capture_output=True, text=True, env=env).stdout
        # configurations confirmed from C event lines, as (M, q, l, {x1, x2}, x3)
        conf = set(); nA4 = sum(1 for ln in out.splitlines() if ln.startswith('A4 ')); nB = sum(1 for ln in out.splitlines() if ln.startswith('B '))
        for ln in vout.splitlines():
            if not ln.startswith('SOLUTION '): continue
            t = ln.split()[1:]
            if t[0] == 'A4':
                M = int(t[1]); Ws = [(int(t[2]), int(t[3])), (int(t[4]), int(t[5])), (int(t[6]), int(t[7]))]
                s2, s3, root = int(t[8]), int(t[9]), int(t[10])
                l = int(hgm.pari.isprimepower(root)); q = int(hgm.pari.sqrtnint(root, l))
                H = (de*(Ws[0][0] + s2*Ws[1][0]) + nu*s3*Ws[2][0], de*(Ws[0][1] + s2*Ws[1][1]) + nu*s3*Ws[2][1])
                for sg in (hgm.gauss_prime(q), hgm.gconj(hgm.gauss_prime(q))):
                    if hgm.gmul(hgm.gpow(sg, 4*l), H)[1] == 0:
                        x = [abs(hgm.gmul(Wx, hgm.gpow(sg, 4*l))[1]) for Wx in Ws]
                        conf.add((M, q, l, frozenset(x[:2]), x[2]))
            elif t[0] == 'B':
                M = int(t[1]); W1 = (int(t[2]), int(t[3])); W2 = (int(t[4]), int(t[5])); q = int(t[7])
                sg = (int(t[8]), int(t[9])); h = int(t[10]); W3 = (int(t[11]), int(t[12])); vv = int(t[14]); n3 = vv//4; l = h + n3
                x = [abs(hgm.gmul(W1, hgm.gpow(sg, 4*l))[1]), abs(hgm.gmul(W2, hgm.gpow(sg, 4*l))[1]),
                     q**(2*h)*abs(hgm.gmul(W3, hgm.gpow(sg, 4*n3))[1])]
                conf.add((M, q, l, frozenset(x[:2]), x[2]))
        # the reference
        py = set(); st_tot = {}
        for M, fac in elig:
            sols, st = hgm.solve_M(M, fac, coef3=(nu, de))
            for k2, v2 in st.items(): st_tot[k2] = st_tot.get(k2, 0) + v2
            for sol in sols:
                q, l, sg = sol['q'], sol['l'], sol['sigma']
                x = [q**(2*(l - n)) * abs(hgm.gmul(Wx, hgm.gpow(sg, 4*n))[1]) for (Wx, n) in sol['lines']]
                py.add((M, q, l, frozenset(x[:2]), x[2]))
        cl = [ln for ln in out.splitlines() if ln.startswith('COUNTERS')][-1].split()
        cc = dict(x.split('=') for x in cl[1:])
        same = all(int(cc[a]) == st_tot[b] for a, b in (('triples', 'triples'), ('fourth', 'fourth'), ('pairs', 'pairs'), ('cand', 'cand'),
                                                         ('testsB', 'testsB'), ('flagged', 'flagged'), ('zero', 'zero'), ('vsum', 'vsum'), ('pure', 'pure')))
        nsol = sum(1 for ln in vout.splitlines() if ln.startswith('SOLUTION '))
        print("weight %d/%d: C event lines A4 %d, B %d; confirmed by the verify copy %d lines = %d configurations; solve_M configurations %d; sets equal: %s; 9 counters equal: %s"
              % (nu, de, nA4, nB, nsol, len(conf), len(py), conf == py, same))
        grand['A4'] += nA4; grand['B'] += nB; grand['conf'] += len(conf); grand['py'] += len(py)
        if conf != py or not same or not py: ok = False
    print("total over", len(WEIGHTS), "weights, M <=", HI, ": A4 lines", grand['A4'], ", B lines", grand['B'],
          ", confirmed configurations", grand['conf'], ", solve_M configurations", grand['py'])
    # ---- part 4: the l = 0 event (C0)
    cases = load_cases(HERE / 'brute_lines.txt'); dev0 = {M: sorted(2*u*w for (u, w) in L) for (M, q, l), L in cases.items() if l == 0}
    ratios = set()
    for M, X in dev0.items():
        for a in range(len(X)):
            for b in range(a+1, len(X)):
                for cix in range(len(X)):
                    if cix in (a, b): continue
                    g = math.gcd(X[a] + X[b], X[cix]); ratios.add(((X[a] + X[b])//g, X[cix]//g))
    W0 = sorted(ratios, key=lambda t: (max(t), t))[:5]; g0 = 0
    for (nu, de) in W0:
        exe = tmp / ('w0_%d_%d' % (nu, de))
        subprocess.run(['gcc', '-O2', '-DWN=%dLL' % nu, '-DWD=%dLL' % de, '-o', str(exe), str(tmp / 'w.c'), '-lm'], check=True)
        out = subprocess.run([str(exe), '0', str(HI)], check=True, capture_output=True, text=True).stdout
        got = set(tuple(map(int, ln.split()[1:])) for ln in out.splitlines() if ln.startswith('C0 '))
        exp = set()
        for M, X in dev0.items():
            S = set(X)
            for a in range(len(X)):
                for b in range(a+1, len(X)):
                    t = (X[a] + X[b])*de
                    if t % nu == 0 and t//nu in S: exp.add((M, X[a], X[b]))
        print("weight %d/%d at l = 0: C0 lines %d; brute-force pairs %d; sets equal: %s" % (nu, de, len(got), len(exp), got == exp))
        g0 += len(got)
        if got != exp or not exp: ok = False
    print("total C0 lines over", len(W0), "weights:", g0)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("# matches" if ok else "# DIFFERS")
