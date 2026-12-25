# Written with Claude (an AI model) for this project (PACKW, integration INT095, 24 December 2026 UTC).
"""Small reruns of the three class censuses on W, compared with the committed tables restricted to each window.

Run from the repository root:
    python3 -I -B experiments/exceptional_locus/surface_w/class_census/check_window.py          # compare with check_window.txt
    python3 -I -B experiments/exceptional_locus/surface_w/class_census/check_window.py --write  # rewrite check_window.txt

Needs gcc and numpy (pinned in requirements.txt). About 70 s on 2 cores, under 100 MB of memory.
What is rerun (CLASS_CENSUS.md, "The window check"):
  census 1 (e = 1): c4_census_e1_crt.py and, as a second program, REV_CENSUS's sieve (reviews/checks/rev_census/) on
     3,000,000 < r <= 3,020,000; joint58.py on the fibres found; compared with e1_census_3e6_1e7.tsv.
  census 2 (mixed): fc3 on the chunk 13,001..14,000 and on r = 28,843 (one of the 19 SURVIVOR fibres); compared with
     mixed_chunks.tsv and mixed_survivors_19.txt.
  census 3 (W_k): fc3 on the chunk 10,001..11,000 of k = 5233 and of k = 617; compared with wk_chunks.tsv.
Positive controls (must pass): the degenerate class, exactly checked by fc3 (its option checkdeg = 1), survives on every
fibre of r = 28,843; the fibre tau = 1 (s = 0), which carries the point sigma = 1 with e = 1 (Z1 = Z2 = 1), passes
REV_CENSUS's direct test at every prime of census 1.
Planted faults (must be detected): fc3 with primes l < 100 instead of l < 1000 on r = 28,843; REV_CENSUS's sieve with the
condition on N(Z3) dropped (its mutation 3) on 3,000,000 < r <= 3,001,000; a committed chunk line with one fibre count changed by 1.
The program does not import the census programs; it runs them as separate processes.
"""
import ast, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
REVC = os.path.join(ROOT, 'reviews', 'checks', 'rev_census', 'rev_census.c')
OUT = os.path.join(HERE, 'check_window.txt')


def run(cmd, cwd=None, inp=None):
    t0 = time.time()
    p = subprocess.run(cmd, cwd=cwd, input=inp, capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit('FAILED to run %s: %s' % (' '.join(cmd), p.stderr[-500:]))
    return p.stdout, time.time() - t0


def summary(text):
    """The numbers of fc3's SUMMARY line that the committed tables record."""
    line = [l for l in text.splitlines() if l.startswith('SUMMARY')]
    if len(line) != 1:
        return None
    s = line[0]
    def num(key):
        i = s.index(key) + len(key)
        j = i
        while j < len(s) and s[j].isdigit():
            j += 1
        return int(s[i:j])
    return {'fibres': num('fibres='), 'pairs': num('candidate pairs exact-checked='),
            'surviving': num('surviving classes='), 'std': num('(standard degenerate: '),
            'nondeg': num('FINE CLASS=')}


def table(name):
    rows = []
    for l in open(os.path.join(HERE, name)):
        if l.strip() and not l.startswith('#'):
            rows.append(l.rstrip('\n').split('\t'))
    return rows


def main():
    write = '--write' in sys.argv
    T0 = time.time()
    tmp = tempfile.mkdtemp()
    fc3 = os.path.join(tmp, 'fc3'); rc = os.path.join(tmp, 'rev_census')
    run(['gcc', '-O2', '-o', fc3, os.path.join(HERE, 'fc3.c'), '-lm'])
    run(['gcc', '-O2', '-o', rc, REVC, '-lm'])
    lines = []
    ok = True

    def check(label, cond):
        nonlocal ok
        lines.append(('OK    ' if cond else 'FAIL  ') + label)
        ok = ok and cond

    jobs = {
        'c4': [sys.executable, '-I', '-B', os.path.join(HERE, 'c4_census_e1_crt.py'), '1000', '3000000', '3020000'],
        'w13': [fc3, '1', '0', '13001', '14000', '1000'],
        'w28843': [fc3, '1', '0', '28843', '28843', '1000', '1'],
        'k5233': [fc3, '-7', '72', '10001', '11000', '1000'],
        'k617': [fc3, '19', '16', '10001', '11000', '1000'],
        'rc': [rc, 'sieve', '3000000', '3020000', '1000'],
        'fault_L100': [fc3, '1', '0', '28843', '28843', '100'],
        'fault_mut3': [rc, 'sieve', '3000000', '3001000', '1000', '3'],
    }
    with ThreadPoolExecutor(max_workers=2) as ex:
        fut = {k: ex.submit(run, v) for k, v in jobs.items()}
        res = {k: f.result() for k, f in fut.items()}
    times = {k: v[1] for k, v in res.items()}
    out = {k: v[0] for k, v in res.items()}

    # census 1: the window 3,000,000 < r <= 3,020,000
    e1 = table('e1_census_3e6_1e7.tsv')
    want = [(int(r[0]), int(r[1])) for r in e1 if 3000000 < int(r[0]) <= 3020000]
    c4line = [l for l in out['c4'].splitlines() if l.startswith('census')][0]
    c4n = int(c4line.split('survivors')[1].split()[0])
    c4list = ast.literal_eval(c4line.split('survivors')[1].split(None, 1)[1])   # the program prints at most 20 pairs
    rclist = [tuple(map(int, l.split())) for l in out['rc'].splitlines() if l.strip()]
    check('census 1, window 3e6 < r <= 3.02e6: committed fibres %d' % len(want), len(want) == 8)
    check('census 1: c4_census_e1_crt.py finds the same %d fibres' % c4n, c4n == len(want) and sorted(c4list) == want)
    check('census 1: REV_CENSUS sieve (second program) finds the same %d fibres' % len(rclist), sorted(rclist) == want)
    flist = os.path.join(tmp, 'fibres.txt')
    open(flist, 'w').write(''.join('%d %d\n' % f for f in want))
    j, times['joint58'] = run([sys.executable, '-I', '-B', os.path.join(HERE, 'joint58.py'), flist])
    got = {}
    for l in j.splitlines():
        if ' pairs ' in l:
            w = l.split()
            got[(int(w[0]), int(w[1]))] = (int(w[w.index('pairs') + 1]), int(w[w.index('survivors') + 1]), int(w[w.index('Lmin') + 1]))
    exp = {(int(r[0]), int(r[1])): (int(r[2]), int(r[3]), int(r[5])) for r in e1 if (int(r[0]), int(r[1])) in set(want)}
    check('census 1: joint58.py on the 8 fibres: pairs, survivors (0) and Lmin equal the table', got == exp and all(v[1] == 0 for v in got.values()))
    with open(os.path.join(tmp, 'pc.txt'), 'w') as fh:
        fh.write('1 0\n')
    pc, _ = run([rc, 'check', os.path.join(tmp, 'pc.txt'), '1000'])
    check('positive control: the fibre tau = 1 (point sigma = 1, e = 1) passes the direct test at all 80 primes', pc.split()[2] == 'PASS')

    # census 2: the chunk 13,001..14,000 and r = 28,843
    mc = {(int(r[0]), int(r[1])): r for r in table('mixed_chunks.tsv')}
    row = mc[(13001, 14000)]
    s = summary(out['w13'])
    check('census 2, chunk 13001..14000: fibres %s, pairs %s, surviving %s as committed' % (row[2], row[3], row[4]),
          s is not None and (s['fibres'], s['pairs'], s['surviving'], s['nondeg']) == (int(row[2]), int(row[3]), int(row[4]), int(row[5])))
    surv19 = [l for l in open(os.path.join(HERE, 'mixed_survivors_19.txt')) if l.startswith('SURVIVOR')]
    want28 = [l.rstrip('\n') for l in surv19 if 'tau=28843+' in l]
    got28 = [l for l in out['w28843'].splitlines() if l.startswith('SURVIVOR')]
    check('census 2, r = 28843: the SURVIVOR line equals the committed one (swap class, f = 1, not mixed)', got28 == want28 and len(want28) == 1)
    s = summary(out['w28843'])
    check('positive control: the degenerate class, exactly checked, survives on all %d fibres of r = 28843' % (s['fibres'] if s else -1),
          s is not None and s['std'] == s['fibres'] > 0)

    # census 3
    wk = {(r[0], int(r[2])): r for r in table('wk_chunks.tsv')}
    for key, name in (('k5233', '5233'), ('k617', '617')):
        row = wk[(name, 10001)]
        s = summary(out[key])
        check('census 3, k = %s, chunk 10001..11000: fibres %s, pairs %s, surviving 0 as committed' % (name, row[4], row[5]),
              s is not None and (s['fibres'], s['pairs'], s['surviving'], s['nondeg']) == (int(row[4]), int(row[5]), int(row[6]), int(row[7])))

    # planted faults: each must be detected
    f1 = [l for l in out['fault_L100'].splitlines() if l.startswith('SURVIVOR')]
    check('planted fault detected: fc3 with l < 100 on r = 28843 gives %d SURVIVOR lines, not the committed 1' % len(f1), f1 != want28)
    f2 = sorted(tuple(map(int, l.split())) for l in out['fault_mut3'].splitlines() if l.strip())
    want0 = [f for f in want if f[0] <= 3001000]
    check('planted fault detected: REV_CENSUS sieve without the condition on N(Z3), 3e6 < r <= 3.001e6, gives %d fibres, not the committed %d' % (len(f2), len(want0)), f2 != want0)
    bad = list(mc[(13001, 14000)]); bad[2] = str(int(bad[2]) + 1)
    s = summary(out['w13'])
    check('planted fault detected: a chunk line with one fibre added no longer matches the rerun', s['fibres'] != int(bad[2]))

    lines.append('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')
    text = '# Written with Claude (an AI model) for this project. Output of check_window.py (no timings; they go to stderr).\n' + '\n'.join(lines) + '\n'
    sys.stderr.write('times (s): ' + ', '.join('%s %.1f' % (k, v) for k, v in sorted(times.items())) + '; total %.1f\n' % (time.time() - T0))
    if write:
        open(OUT, 'w').write(text)
        print('written', os.path.relpath(OUT, ROOT))
    else:
        sys.stdout.write(text)
        same = os.path.exists(OUT) and open(OUT).read() == text
        print('check_window: output equals check_window.txt' if same else 'check_window: FAILED, output differs from check_window.txt')
        if not same:
            sys.exit(1)
    if not ok:
        sys.exit(1)


if __name__ == '__main__':
    main()
