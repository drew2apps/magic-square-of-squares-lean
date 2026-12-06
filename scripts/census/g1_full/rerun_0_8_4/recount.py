#!/usr/bin/env python3
"""Written by an AI model (ft), not read by a person.

The Magma tier recounted from the files of int21_i21 at a2cdc25 (release 0.8.3), for the integrator I21.
For every one of the 425 counted census ratios: is it covered by a Lean theorem (tier A) or by computation only;
its tier-B method; the upper rank bound that method needs; and which programs give that bound.
Reads only committed files of the repository (default: the checkout this file is in); standard library only.

    python3 -I recount.py            the summary on stdout; the table compared with recount.tsv (next to this file)
    python3 -I recount.py --write    rewrite recount.tsv
    python3 -I recount.py --root DIR  the same on a checkout DIR of the repository (recount.tsv written to $RECOUNT_OUT or .)
    python3 -I recount.py --negative altered inputs that must change the summary or be refused (kill tests)

Sources (paths relative to the repository root):
  census list           MagicSquareOfSquares/G1Census1000.lean, exceptions1000
  Lean lists            MagicSquareOfSquares/CoverDescentTable.lean (ratios); lean_rank/LeanRank/HeadlineCensus.lean
                        (nineRatios, computationOnly192); CensusClosureMSS.lean (censusClosureRatios); CensusRowsB*.lean
                        (ratios of the eight batches = CensusRows.ratiosAll)
  tier-B method         scripts/census/g1_full/open_pairs_1000.txt (the 157 not closed by rank 0), dm_closures.txt,
                        scripts/checks/check_counts_data.json (sigma18, two_cover), closing_curves_192.tsv
  rank bounds           dm_evidence.txt (PARI [1,1] unless upper=magma), magma_check.txt (Magma TPIDRB, 122 lines),
                        eclib_check.txt, sigma_evidence.txt (PARI, Magma, eclib per curve), rank_indep_all.txt (exact
                        isogeny descent + second descent), dm4_log.jsonl / magma_e0l.txt (four points), census_lvalue_
                        exact.txt (19 L-value closures), experiments/census/second_programs/second_program.tsv (h18),
                        experiments/census_extended/phantoms_and_survivor_hunt/h7/h7_e04_rank.txt (tier D), the RESULT lines of the Theta_4 outputs
                        rank_fisher_theta4.txt, rank_fisher_theta4_gen_*.txt (tier C)
"""
import os, re, sys, json
from fractions import Fraction as Fr

FT = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.abspath(os.path.join(FT, '..', '..', '..', '..'))  # the repository root (this file: scripts/census/g1_full/rerun_0_8_4/)
G = os.path.join(SNAP, 'scripts', 'census', 'g1_full')
OUTDIR = FT
if '--root' in sys.argv:  # a checkout of the repository (all files at their repository paths)
    SNAP = os.path.abspath(sys.argv[sys.argv.index('--root') + 1])
    G = os.path.join(SNAP, 'scripts', 'census', 'g1_full')
    OUTDIR = os.environ.get('RECOUNT_OUT', os.getcwd())


def rd(path):
    return open(path, encoding='utf-8').read()


def pairs_in(text):
    return [(int(a), int(b)) for a, b in re.findall(r'\((\d+),\s*(\d+)\)', text)]


def lean_list(path, name):
    t = rd(path)
    m = re.search(r'def ' + re.escape(name) + r'\s*:\s*List \([^)]*\)\s*:=\s*\[(.*?)\]', t, re.S)
    if not m:
        raise SystemExit('list %s not found in %s' % (name, path))
    return pairs_in(m.group(1))


def load(alter=None):
    """Read every source; `alter` (kill tests) names one source to corrupt in memory."""
    D = {}
    D['census'] = lean_list(os.path.join(SNAP, 'MagicSquareOfSquares/G1Census1000.lean'), 'exceptions1000')
    D['cover'] = lean_list(os.path.join(SNAP, 'MagicSquareOfSquares/CoverDescentTable.lean'), 'ratios')
    H = os.path.join(SNAP, 'lean_rank/LeanRank/HeadlineCensus.lean')
    D['nine'] = lean_list(H, 'nineRatios')
    D['co192'] = lean_list(H, 'computationOnly192')
    D['closure6'] = lean_list(os.path.join(SNAP, 'lean_rank/LeanRank/CensusClosureMSS.lean'), 'censusClosureRatios')
    rows = []
    for b in ['B1', 'B2', 'B3', 'B4', 'B6', 'B7', 'B8', 'B9']:
        rows += lean_list(os.path.join(SNAP, 'lean_rank/LeanRank/CensusRows%s.lean' % b), 'ratios')
    D['rows'] = rows
    # open_pairs_1000.txt: pairs not closed by a congruence or a rank-0 quotient
    op = [l for l in rd(os.path.join(G, 'open_pairs_1000.txt')).splitlines() if l and not l.startswith('#')]
    D['open157'] = [tuple(map(int, w.split(','))) for l in op for w in l.split()]
    # dm_closures.txt
    dmc = {}
    for l in rd(os.path.join(G, 'dm_closures.txt')).splitlines():
        w = l.split()
        if len(w) == 4 and not l.startswith('#') and w[2] in ('E04', 'D1', 'E0L', 'E0L4'):
            dmc[tuple(map(int, w[0].split(',')))] = (tuple(map(int, w[1].split(','))), w[2], w[3])
    D['dm_closures'] = dmc
    cc = json.load(open(os.path.join(SNAP, 'scripts/checks/check_counts_data.json')))
    D['sigma18'] = [tuple(p) for p in cc['sigma18']]
    D['two_cover'] = [tuple(p) for p in cc['two_cover']]
    # dm_evidence.txt (122 Demjanenko-Manin lines)
    ev = {}
    for l in rd(os.path.join(G, 'dm_evidence.txt')).splitlines():
        if l.startswith('#') or not l.strip():
            continue
        w = l.split()
        ev[tuple(map(int, w[0].split(',')))] = dict(run=tuple(map(int, w[1].split(','))), curve=w[2],
                                                     upper_magma=('upper=magma' in l))
    D['dm_evidence'] = ev
    mc = {}
    for l in rd(os.path.join(G, 'magma_check.txt')).splitlines():
        m = re.match(r'(\d+),(\d+) (\d+),(\d+) (\S+) rank <= (\d+)', l)
        if m:
            mc[(int(m.group(1)), int(m.group(2)))] = int(m.group(6))
    D['magma_check'] = mc
    # eclib_check.txt: E04 lines where eclib does not reach 1 are listed with "eclib [1, 3]"
    ec = rd(os.path.join(G, 'eclib_check.txt'))
    D['eclib_not1'] = set(tuple(map(int, p.split(','))) for p in re.findall(r'^\s+(\d+,\d+) \(run [^)]*\): eclib \[1, [2-9]\]', ec, re.M))
    D['eclib_text'] = ec
    # sigma_evidence.txt: per curve the PARI bounds, Magma, eclib
    se = {}
    for l in rd(os.path.join(G, 'sigma_evidence.txt')).splitlines():
        if l.startswith('#') or not l.strip():
            continue
        w = l.split()
        key = (tuple(map(int, w[0].split(','))), w[1])
        rk = re.search(r'rank=(\S+)', l).group(1)
        pari = tuple(map(int, re.search(r'PARI\[(\d+),(\d+)\]', rk).groups()))
        mag = int(re.search(r'Magma_TwoPowerIsogenyDescentRankBound:(\d+)', rk).group(1))
        ecl = re.search(r'eclib:(\S+)', rk).group(1).split(';')[0]
        se[key] = dict(pari=pari, magma=mag, eclib=ecl)
    D['sigma_evidence'] = se
    ri = {}
    for l in rd(os.path.join(G, 'rank_indep_all.txt')).splitlines():
        m = re.match(r'(\d+),(\d+) (E[+-]): rank <= (\d+) \(exact', l)
        if m:
            ri[((int(m.group(1)), int(m.group(2))), m.group(3))] = int(m.group(4))
    D['rank_indep'] = ri
    # closing_curves_192.tsv
    cl = {}
    for l in rd(os.path.join(G, 'closing_curves_192.tsv')).splitlines():
        if l.startswith('#') or l.startswith('row\t') or not l.strip():
            continue
        w = l.split('\t')
        p = (int(w[1]), int(w[2]))
        cl.setdefault(p, []).append(dict(method=w[3], run=tuple(map(int, w[4].split(','))), curve=w[5],
                                         model=json.loads(w[6])))
    D['closing'] = cl
    # four points: dm4_log.jsonl rank bounds (PARI) and magma_e0l.txt
    d4 = {}
    for l in open(os.path.join(G, 'dm4_log.jsonl')):
        r = json.loads(l)
        d4[tuple(r['pair'])] = tuple(r['rank_bounds'])
    D['dm4'] = d4
    dx = {}
    for l in open(os.path.join(G, 'dm4_cross.jsonl')):
        r = json.loads(l)
        dx[tuple(r['pair'])] = tuple(r['rank_bounds'])
    D['dm4_cross'] = dx
    me = {}
    for l in rd(os.path.join(G, 'magma_e0l.txt')).splitlines():
        m = re.match(r'(\d+),(\d+)(?: \(and (\d+),(\d+)\))? E0L rank <= (\d+)', l)
        if m:
            me[(int(m.group(1)), int(m.group(2)))] = int(m.group(5))
            if m.group(3):
                me[(int(m.group(3)), int(m.group(4)))] = int(m.group(5))
    D['magma_e0l'] = me
    # the 19 L-value closures
    lv = set()
    for l in rd(os.path.join(G, 'census_lvalue_exact.txt')).splitlines():
        m = re.match(r'(\d+) (\d+)\s+w\*', l)
        if m and ('certified' in l or 'L(E,1) in' in l):
            lv.add((int(m.group(1)), int(m.group(2))))
    D['lvalue19'] = lv
    # h18's second programs for the 192
    sp = {}
    for l in rd(os.path.join(SNAP, 'experiments/census/second_programs/second_program.tsv')).splitlines():
        if l.startswith('#') or not l.strip():
            continue
        w = l.split('\t')
        sp[tuple(map(int, w[0].split(',')))] = (w[1], w[2])
    D['second'] = sp
    # h7 (tier D): exact rank <= 1 for E04 lines
    h7 = rd(os.path.join(SNAP, 'experiments/census_extended/phantoms_and_survivor_hunt/h7/h7_e04_rank.txt'))
    D['h7_uncovered'] = set(tuple(map(int, p.split(','))) for p in re.findall(r'not covered: ([\d,]+)', h7))
    D['h7_curves'] = set(tuple(map(int, p.split(','))) for p in re.findall(r'^(\d+,\d+) E04: .*so rank = 1$', h7, re.M))
    # Theta_4 RESULT lines (tier C): curve -> (file, bound)
    th = {}
    for f in sorted(os.listdir(G)):
        if not (f.startswith('rank_fisher_theta4') and f.endswith('.txt')) or 'negative' in f:
            continue
        t = rd(os.path.join(G, f))
        for m in re.finditer(r'RESULT: Theta_4\(([^)]*)\) on (\d+),(\d+) (E\+|D1) = 1/2 \(non-zero\).*?\n\s*=>.*?rank <= [^=]*= 1;', t):
            th.setdefault(((int(m.group(2)), int(m.group(3))), m.group(4)), []).append(f)
        if f == 'rank_fisher_theta4.txt' and re.search(r'RESULT: Theta_4\(y0, y1\).*= 1/2 \(non-zero\).*\n.*rank E\(Q\) <= 1 \+ 2 - 2 = 1;.*E\+ of \(72,65\)', t):
            th.setdefault(((72, 65), 'E+'), []).append(f)
    D['theta4'] = th
    if alter:
        alter(D)
    return D


def analyse(D):
    census = D['census']
    S = set(census)
    lean = {}
    for p in D['cover']:
        lean.setdefault(p, []).append('CoverDescent (IsMSS.ratio_ne_of_coverDescent; census form HeadlineCensus.no_mss_coverDescent)')
    for p in D['closure6']:
        lean.setdefault(p, []).append('CensusClosureMSS.no_mss_census')
    for p in D['rows']:
        lean.setdefault(p, []).append('CensusRows.no_mss_rows (census form CensusRowsCensus.no_mss_rows_census)')
    for p in D['nine']:
        lean.setdefault(p, []).append('second-descent chain (HeadlineCensus.no_mss_nine)')
    leanS = set(p for p in lean if p in S)
    co = sorted(S - leanS)
    checks = []
    checks.append(('425 census pairs, no repeat', len(census) == 425 and len(S) == 425))
    checks.append(('Lean-covered census pairs = 233', len(leanS) == 233))
    checks.append(('computation-only = HeadlineCensus.computationOnly192 (192)', set(co) == set(D['co192']) and len(co) == 192))
    open157 = set(D['open157'])
    checks.append(('open_pairs_1000.txt lists 157 census pairs', len(open157) == 157 and open157 <= S))
    rank0 = S - open157
    ev = D['dm_evidence']
    dm = set(ev)
    sig = set(D['sigma18'])
    two = set(D['two_cover'])
    nine = set(D['nine'])
    four = set(p for p, v in D['dm_closures'].items() if v[1] == 'E0L4') - sig
    four_all = set(p for p, v in D['dm_closures'].items() if v[1] in ('E0L4',))
    checks.append(('methods partition the 157: 122 DM + 18 sigma + 6 four-point + 2 two-cover + 9 Lean',
                   len(dm) == 122 and len(sig) == 18 and len(four) == 6 and len(two) == 2 and len(nine) == 9 and
                   dm | sig | four | two | nine == open157 and
                   len(dm) + len(sig) + len(four) + len(two) + len(nine) == 157))
    checks.append(('268 rank 0', len(rank0) == 268))
    rows = []
    for p in sorted(S):
        m, n = p
        s2 = m * m + n * n
        r = int(round(s2 ** 0.5))
        typ = 'square' if r * r == s2 else ('twice a square' if s2 % 2 == 0 and int(round((s2 // 2) ** 0.5)) ** 2 == s2 // 2 else 'no square')
        tier = 'Lean' if p in leanS else 'computation only'
        progs, need, method, curves, flag = [], '', '', '', ''
        if p in nine:
            method, need = 'Lean, end to end (second-descent chain)', 'none (Lean)'
            progs = ['Lean (kernel); rank 0 of the chain curves inside Lean (Stoll\'s EllipticCurves) or not needed']
        elif p in rank0:
            method, need = 'rank 0', 'rank 0'
            progs = ['PARI ellrank (global.py)']
            if p in D['lvalue19']:
                progs.append('L(E,1) != 0 without PARI (census_lvalue_exact.py; Kolyvagin, modularity)')
            if p in D['second'] and 'Magma' in D['second'][p][1]:
                progs.append('Magma (h18: Cassels-Tate or TwoPowerIsogenyDescentRankBound = 0)')
            if p in D['second'] and 'L(E,1)' in D['second'][p][1]:
                progs.append('L(E,1) > 0 without PARI (h18, rank0_lvalue.py)')
            if p in leanS:
                progs.append('rank 0 not needed for the count: Lean')
        elif p in dm:
            e = ev[p]
            method = 'Demjanenko-Manin, %s of %s' % (e['curve'], '%d,%d' % e['run'])
            need = 'rank <= 1'
            curves = '%s of %d,%d' % (e['curve'], e['run'][0], e['run'][1])
            if not e['upper_magma']:
                progs.append('PARI ellrank [1, 1]')
            else:
                progs.append('(PARI ellrank [1, 3]: not enough)')
            if D['magma_check'].get(p) == 1:
                progs.append('Magma TwoPowerIsogenyDescentRankBound 1')
            if e['curve'] == 'E04' and p not in D['eclib_not1']:
                progs.append('eclib (E04 line not listed as [1, 3] in eclib_check.txt)')
            if e['curve'] == 'E04' and p not in D['h7_uncovered']:
                progs.append('rank_second / h7 exact 2-descent + Cassels-Tate (tier D, not counted)')
            key = (e['run'], 'D1') if e['curve'] == 'D1' else None
            if key and key in D['theta4']:
                progs.append('Fisher Theta_4 (tier C: %s)' % ', '.join(D['theta4'][key]))
        elif p in sig:
            method, need = 'Demjanenko-Manin, curves of F0.F8.GL', 'rank <= 1 on the closing curve(s)'
            cls = [c for c in D['closing'].get(p, []) if c['method'].startswith('Demjanenko-Manin, F0 F8 GL')]
            curves = '; '.join('%s of %d,%d' % (c['curve'], c['run'][0], c['run'][1]) for c in cls)
            per = []
            for c in cls:
                key = (c['run'], c['curve'])
                se = D['sigma_evidence'][key]
                q = []
                if se['pari'][1] <= 1:
                    q.append('PARI [1, 1]')
                else:
                    q.append('(PARI [1, %d]: not enough)' % se['pari'][1])
                if se['magma'] <= 1:
                    q.append('Magma TPIDRB 1')
                if se['eclib'] == 'upper_bound_1':
                    q.append('eclib 1')
                if D['rank_indep'].get(key) == 1:
                    q.append('rank_indep exact 1 (no PARI, no Magma)')
                if key in D['theta4']:
                    q.append('Fisher Theta_4 (tier C: %s)' % ', '.join(D['theta4'][key]))
                per.append('%s %d,%d: %s' % (c['curve'], c['run'][0], c['run'][1], '; '.join(q)))
            progs = per
        elif p in four:
            method, need = 'four points on E0L (rank 3)', 'rank <= 3'
            b = D['dm4'].get(p)
            if b and b[1] <= 3:
                progs.append('PARI ellrank %s' % list(b))
            if D['magma_e0l'].get(p, 99) <= 3:
                progs.append('Magma TPIDRB %d' % D['magma_e0l'][p])
        elif p in two:
            method, need = "Magma's two-cover descent (genus 2)", 'no rank bound: empty fake 2-Selmer set'
            progs = ['Magma two-cover descent (transcript scripts/census/gauss_descent/magma_twocover_raw.txt)']
        # classify the needed bound: tier-B programs other than Magma (PARI, eclib, the exact L-value certificate,
        # rank_indep's exact descent), Magma, Fisher's Theta_4 (tier C), h7 (tier D)
        def kinds(items):
            k = set()
            for x in items:
                x = x.strip()
                if not x or x.startswith('(') or 'not needed' in x:
                    continue
                if 'Theta_4' in x:
                    k.add('theta')
                elif 'tier D' in x:
                    k.add('D')
                elif x.startswith('Magma') or x.startswith('Magma'):
                    k.add('magma')
                else:
                    k.add('B')
            return k
        def label(k):
            if 'B' in k:
                return 'PARI/eclib/exact (tier B)'
            if 'magma' in k and 'theta' in k:
                return 'Magma + Theta_4 (tier C) only'
            if 'magma' in k and 'D' in k:
                return 'Magma + tier D only'
            if 'magma' in k:
                return 'MAGMA ALONE'
            return 'NO SOURCE'
        if p in sig:
            # Result 4: the closure needs one quotient of rank exactly 1; take the best curve
            order = ['PARI/eclib/exact (tier B)', 'Magma + Theta_4 (tier C) only', 'Magma + tier D only', 'MAGMA ALONE', 'NO SOURCE']
            labs = [label(kinds(c.split(': ', 1)[1].split('; '))) for c in progs]
            flag = min(labs, key=order.index) if labs else 'NO SOURCE'
        elif p in two:
            flag = 'Magma two-cover'
        elif p in nine:
            flag = 'Lean'
        else:
            flag = label(kinds(progs))
        other = []
        if p not in four:
            for src, tab in (('dm4_log.jsonl', D['dm4']), ('dm4_cross.jsonl', D['dm4_cross'])):
                if p in tab and tab[p][0] == tab[p][1]:
                    other.append('four points on E0L, PARI bounds [%d, %d] (%s; the four-point method, not the counted route)' % (tab[p][0], tab[p][1], src))
        if p in leanS and p not in nine:
            other.append('Lean: ' + '; '.join(lean[p]))
        rows.append(dict(m=m, n=n, type=typ, tier=tier, lean='; '.join(lean.get(p, [])), method=method,
                         curves=curves, need=need, programs=' | '.join(progs), bound_rests_on=flag,
                         other_routes=' | '.join(other)))
    return rows, checks


def summary(rows, checks):
    out = []
    for name, ok in checks:
        out.append('check: %s: %s' % (name, 'ok' if ok else 'FAILED'))
    from collections import Counter
    for tier in ('computation only', 'Lean'):
        c = Counter(r['bound_rests_on'] for r in rows if r['tier'] == tier)
        out.append('%s (%d): %s' % (tier, sum(c.values()), ', '.join('%s %d' % kv for kv in sorted(c.items()))))
    for flag in ('MAGMA ALONE', 'Magma + Theta_4 (tier C) only', 'Magma + tier D only', 'Magma two-cover', 'NO SOURCE'):
        for tier in ('computation only', 'Lean'):
            ps = [(r['m'], r['n']) for r in rows if r['bound_rests_on'] == flag and r['tier'] == tier]
            if ps:
                out.append('%s, %s: %d: %s' % (flag, tier, len(ps), ' '.join('%d,%d' % p for p in ps)))
                alt = [(r['m'], r['n']) for r in rows if r['bound_rests_on'] == flag and r['tier'] == tier and 'four points' in r['other_routes']]
                if alt:
                    out.append('   of these, also closed by the four-point argument on PARI\'s bound (not the counted route): %d: %s' % (len(alt), ' '.join('%d,%d' % p for p in alt)))
    return '\n'.join(out)


def main():
    if '--negative' in sys.argv:
        return negative()
    D = load()
    rows, checks = analyse(D)
    cols = ['m', 'n', 'type', 'tier', 'lean', 'method', 'curves', 'need', 'programs', 'bound_rests_on', 'other_routes']
    text = ('# Written by an AI model (ft), not read by a person. recount.py on the release tree 0.8.3 (a2cdc25; the same at e3141e9): one row per counted ratio.\n'
            + '\t'.join(cols) + '\n' + ''.join('\t'.join(str(r[c]) for c in cols) + '\n' for r in rows))
    path = os.path.join(OUTDIR, 'recount.tsv')
    if '--write' in sys.argv:
        open(path, 'w', encoding='utf-8').write(text)
    else:
        same = os.path.exists(path) and open(path, encoding='utf-8').read() == text
        checks.append(('recount.tsv equal to the committed file (rewrite with --write)', same))
    print(summary(rows, checks))
    print('Theta_4 curves (RESULT lines): ' + '; '.join('%s %d,%d <- %s' % (k[1], k[0][0], k[0][1], ', '.join(v)) for k, v in sorted(D['theta4'].items())))
    if not all(ok for _, ok in checks):
        sys.exit(1)


def negative():
    """Kill tests: each alteration of one source must change the summary (or fail a check)."""
    base = summary(*analyse(load()))
    tests = []
    def t(name, f):
        tests.append((name, f))
    t('drop the Theta_4 line of (945,248)', lambda D: D['theta4'].pop(((945, 248), 'E+')))
    t('drop the Theta_4 lines of D1 (631,71)', lambda D: D['theta4'].pop(((631, 71), 'D1')))
    t('PARI [1,3] -> [1,1] on E+ (760,39)', lambda D: D['sigma_evidence'][((760, 39), 'E+')].update(pari=(1, 1)))
    t('mark (99,20) (D1) upper=magma', lambda D: D['dm_evidence'][(99, 20)].update(upper_magma=True))
    t('mark (15,8) (E04) upper=magma, eclib [1,3], h7 left', lambda D: (D['dm_evidence'][(15, 8)].update(upper_magma=True), D['eclib_not1'].add((15, 8))))
    t('E+ (91,60) and E- (91,60): PARI and eclib and rank_indep gone', lambda D: [D['sigma_evidence'][((91, 60), c)].update(pari=(1, 3), eclib='x') or D['rank_indep'].pop(((91, 60), c)) for c in ('E+', 'E-')])
    t('remove (820,799) from CoverDescent.ratios', lambda D: D['cover'].remove((820, 799)))
    t('add (72,65) to the CensusRows ratios', lambda D: D['rows'].append((72, 65)))
    t('drop (40,9) from open_pairs_1000', lambda D: D['open157'].append((40, 9)))
    t('Magma bound 3 for (631,71)', lambda D: D['magma_check'].update({(631, 71): 3}))
    bad = 0
    for name, f in tests:
        try:
            s = summary(*analyse(load(f)))
            changed = s != base
        except Exception as e:  # refused
            changed, s = True, 'refused: %r' % e
        print('%-45s %s' % (name, 'detected' if changed else 'NOT DETECTED'))
        bad += not changed
    print('negative tests: %d of %d detected' % (len(tests) - bad, len(tests)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
