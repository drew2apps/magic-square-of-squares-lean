#!/usr/bin/env python3
"""Written by an AI model (d18, run 18; the column "closing curve" and the second programs of run 18 added by h18; tier labels i21;
LR78's 4-descent batches by INT33, release 0.9.1), not read by a person.

The census table: docs/CENSUS_TABLE.md, one row for each of the 425 pairs of the census of edge ratios m <= 1000, so
that a reader can check the census without trusting the prose.  Every cell is read from the repository's own files
(pure Python, no PARI, Sage or Magma; under ten seconds):

  * the 425 pairs: `exceptions1000` of MagicSquareOfSquares/G1Census1000.lean;
  * the tier-B method, partitioned exactly as scripts/checks/check_counts.py does it: the 157 pairs left by rank 0 in
    scripts/census/g1_full/open_pairs_1000.txt (so the other 268 are "rank 0"); the 131 lines of scripts/census/g1_full/dm_closures.txt
    (curves E04, D1, E0L: Demjanenko-Manin on three curves; E0L4: four points); the 18 of "sigma18" and the 2 of
    "two_cover" and the nine counted on Lean ("closed_by_lean_run16", "closed_by_lean_run17", "closed_by_lean_run17_three")
    of scripts/checks/check_counts_data.json;
  * the Lean theorem: CoverDescent.ratios (MagicSquareOfSquares/CoverDescentTable.lean, the 119 pairs with m^2 + n^2
    neither a square nor twice a square), censusClosureRatios (lean_rank/LeanRank/CensusClosureMSS.lean), the batches of
    CensusRows.ratiosAll (lean_rank/LeanRank/CensusRowsB*.lean, by the `import` lines of CensusRows.lean), since 0.9.1
    the 4-descent batches of LR78 (`ratios` of lean_rank/LeanRank/QF78/Rows1-Rows11.lean, by the `import` lines of
    QF78/Census.lean; 60 census pairs), the nine; each theorem name is looked up in its file (`theorem <name>`), and the
    script stops if it is not there;
  * the programs: dm_evidence.txt (the run pair, the curve, `upper=magma`), magma_check.txt (Magma's bound for every
    line), magma_raw.txt (which of those answers are kept verbatim), eclib_check.txt (the E04 lines eclib did not
    reach), census_lvalue_identify.txt (the 19 rank-0 closures by L(E,1)), rank_indep_heights.txt (where the rank 1 of
    each curve of F0*F8*GL comes from), rank_fisher_theta4*.txt (Fisher's Theta_4, tier C), dm4_log.jsonl;
  * (h18) the closing curve of each computation-only closure: the row numbers of scripts/census/g1_full/closing_curves_192.tsv;
    the second programs of run 18: experiments/census/second_programs/second_program.tsv (written by
    check_second_program.py from the verbatim Magma transcript, the own 2-descent and the exact L-values).

It checks its totals against scripts/checks/check_counts_data.json and against the census sentence of experiments/census/README.md
(since 0.9.1; README.md until then) (268 / 122 +
18 / 6 / 2 / 9; since 0.9.1 293 with Lean, 132 on computations only), and stops with an error if one differs.

Usage (from the repository root, or with --root):
    python3 -I -B scripts/tools/census_table.py                 # prints the table
    python3 -I -B scripts/tools/census_table.py | cmp - docs/CENSUS_TABLE.md      # the CI check (job quick)
"""
import glob
import json
import math
import os
import re
import sys
WEAKEST = []   # 0.9.1 (POL): the weakest tier-B rows of the last build (DR26 §9)
CENSUS_PAGE = 'experiments/census/README.md'   # 0.9.1: the census paragraph (in README.md until 0.9.1)

HERE = os.path.dirname(os.path.abspath(__file__))
G1 = 'scripts/census/g1_full'


def die(msg):
    sys.exit(f'census_table: {msg}')


def read(root, rel):
    with open(os.path.join(root, rel), encoding='utf-8') as f:
        return f.read()


def pairs_in(text):
    return [tuple(map(int, p)) for p in re.findall(r'\((\d+),\s*(\d+)\)', text)]


def strip_comments(text):
    """Lean source without its comments: block comments `/- … -/` (docstrings included; nested ones too, as Lean nests
    them) and line comments `-- …` (run 18: review r18h, gap G5; nesting after review REF18, F6). A list inside a
    comment must not be read as the definition."""
    out, i, depth, n = [], 0, 0, len(text)
    while i < n:
        if text.startswith('/-', i):
            depth, i = depth + 1, i + 2
        elif depth and text.startswith('-/', i):
            depth, i = depth - 1, i + 2
        elif depth == 0 and text.startswith('--', i):
            j = text.find('\n', i)
            i = n if j < 0 else j
        else:
            if depth == 0:
                out.append(text[i])
            i += 1
    return ''.join(out)


def lean_list(text, name):
    text = strip_comments(text)
    m = re.search(r'def ' + re.escape(name) + r'\s*:\s*List \([^)]*\)\s*:=\s*\[(.*?)\]', text, re.S)
    if not m:
        return None
    return pairs_in(m.group(1))


def is_sq(x):
    return x >= 0 and math.isqrt(x) ** 2 == x


def kind(p):
    s = p[0] ** 2 + p[1] ** 2
    if is_sq(s):
        return 'square'
    if s % 2 == 0 and is_sq(s // 2):
        return 'twice a square'
    return 'no square'


def partner(m, n):
    return (m + n, m - n) if (m + n) % 2 else ((m + n) // 2, (m - n) // 2)


def has_theorem(root, rel, name):
    return re.search(r'^theorem ' + re.escape(name) + r'\b', read(root, rel), re.M) is not None


def pq(p):
    return f'{p[0]},{p[1]}'


# --------------------------------------------------------------------------------------------------- the data
def load(root):
    D = json.loads(read(root, 'scripts/checks/check_counts_data.json'))
    src = D['sources']
    census = lean_list(read(root, src['census_list']), 'exceptions1000')
    if census is None or len(census) != D['census']['listed'] or len(set(census)) != len(census):
        die('the census list of G1Census1000.lean')
    S = set(census)
    # the tier-B partition, as in check_counts.py
    left = set()
    for line in read(root, src['open_pairs']).split('\n'):
        if line and not line.startswith('#'):
            left |= {tuple(map(int, x.split(','))) for x in line.split()}
    rank0 = S - left
    dm_line, fp_line = {}, {}
    for line in read(root, src['dm_closures']).split('\n'):
        f = line.split()
        if line.startswith('#') or len(f) != 4:
            continue
        p = tuple(map(int, f[0].split(',')))
        run = tuple(map(int, f[1].split(',')))
        (fp_line if f[2] == 'E0L4' else dm_line)[p] = (run, f[2], int(f[3]))
    sig = {tuple(p) for p in D['sigma18']}
    tc = {tuple(p) for p in D['two_cover']}
    nine16 = [tuple(p) for p in D['closed_by_lean_run16']]
    nine17 = [tuple(p) for p in D['closed_by_lean_run17']]
    nine17c = [tuple(p) for p in D['closed_by_lean_run17_three']]
    nine = nine16 + nine17 + nine17c
    opn = {tuple(p) for p in D['open_ratios']}
    fp = set(fp_line) - sig
    groups = {'rank0': rank0, 'dm_three_curves': set(dm_line), 'sigma18': sig, 'four_point': fp, 'two_cover': tc,
              'lean9': set(nine), 'open': opn}
    allg = set().union(*groups.values())
    if allg != S or sum(len(g) for g in groups.values()) != len(S):
        die('the methods do not partition the 425 pairs (as scripts/checks/check_counts.py checks)')
    method = {}
    for k, g in groups.items():
        for p in g:
            method[p] = k
    # the Lean lists
    nondeg = {p for p in S if kind(p) == 'no square'}
    cdt = lean_list(read(root, src['cover_descent_table']), 'ratios')
    if cdt is None or set(cdt) != nondeg:
        die('CoverDescent.ratios is not the set of census pairs with m^2 + n^2 neither a square nor twice a square')
    cc = lean_list(read(root, src['census_closure']), 'censusClosureRatios')
    if cc is None or len(cc) != 6:
        die('censusClosureRatios')
    rows = {}
    rows_all = []
    for mod in re.findall(r'^import (LeanRank\.CensusRowsB\d+)$', read(root, src['census_rows']), re.M):
        rel = os.path.join('lean_rank', *mod.split('.')) + '.lean'
        lst = lean_list(read(root, rel), 'ratios')
        if lst is None:
            die(f'{rel}: no ratios list')
        rows_all += lst
        for p in lst:
            if p in S:
                rows[p] = (mod.split('.')[-1], rel)
    if len(rows_all) != 144 or len(set(rows_all)) != 144:
        die('CensusRows.ratiosAll does not have 144 distinct ratios')
    # 0.9.1 (LR78, INT33): the 4-descent batches LeanRank.QF78.Rows1-Rows11, by the import lines of QF78/Census.lean
    qrows, q_all = {}, []
    for mod in re.findall(r'^import (LeanRank\.QF78\.Rows\d+)$', read(root, src['qf78_census']), re.M):
        rel = os.path.join('lean_rank', *mod.split('.')) + '.lean'
        lst = lean_list(read(root, rel), 'ratios')
        if lst is None:
            die(f'{rel}: no ratios list')
        q_all += lst
        for p in lst:
            if p in S:
                qrows[p] = (mod.split('.')[-1], rel)
    if len(q_all) != D['breakdown']['qf78_ratios'] or len(set(q_all)) != len(q_all) or len(qrows) != D['breakdown']['lean_qf78']:
        die('the QF78 batches do not have the ratios and census pairs of scripts/checks/check_counts_data.json')
    return D, census, S, method, dm_line, fp_line, nondeg, set(cc), rows, nine16, nine17, nine17c, qrows


# --------------------------------------------------------------------------------------- the programs, per line
def dm_programs(root):
    """For each line of dm_evidence.txt: the curve, the run pair, upper=magma; Magma's bound (and whether verbatim);
    eclib's answer for the E04 lines."""
    ev = {}
    for line in read(root, f'{G1}/dm_evidence.txt').split('\n'):
        if not line.strip() or line.startswith('#'):
            continue
        r = line.split()
        p = tuple(map(int, r[0].split(',')))
        ev[p] = dict(run=tuple(map(int, r[1].split(','))), curve=r[2], upper_magma=('upper=magma' in r[3:]))
    magma, curves = {}, set()
    for line in read(root, f'{G1}/magma_check.txt').split('\n'):
        mt = re.match(r'^(\d+),(\d+) (\d+),(\d+) (\S+) rank <= (\d+)$', line.strip())
        if mt:
            magma[(int(mt.group(1)), int(mt.group(2)))] = int(mt.group(6))
            curves.add((mt.group(5), int(mt.group(3)), int(mt.group(4))))
    verbatim = {}
    for b in read(root, f'{G1}/magma_raw.txt').split('=== ')[1:]:
        if '--- input\n' not in b or '--- response' not in b:
            continue
        inp = b.split('--- input\n')[1].split('--- response')[0]
        bounds = {int(a): int(c) for a, c in re.findall(r'BOUNDS (\d+) (\d+)', b.split('--- response')[1])}
        for l in inp.split('\n'):
            mm = re.match(r'm:=(\d+); n:=(\d+);', l)
            tag = re.search(r'print "BOUNDS", (\d+), hi;', l)
            if mm and tag and bounds.get(int(tag.group(1))) == 1:
                k = 'E0L' if 'HyperellipticCurve' in l else ('D1' if 'D2:=' in l else 'E04')
                verbatim[(k, int(mm.group(1)), int(mm.group(2)))] = True
    eclib_txt = read(root, f'{G1}/eclib_check.txt')
    eclib_none = {tuple(map(int, a.split(','))) for a in re.findall(r'^\s+(\d+,\d+) \(run [^)]*\): eclib \[1, 3\]', eclib_txt, re.M)}
    mt = re.search(r'E04 lines: (\d+); eclib gives rank <= 1 on the curve: (\d+); on an isogenous curve: (\d+); not reached: (\d+)', eclib_txt)
    if not mt or len(eclib_none) != int(mt.group(4)):
        die('eclib_check.txt: the summary line and the list of lines not reached do not agree')
    if len(ev) != 122 or set(ev) - set(magma):
        die('dm_evidence.txt has not 122 lines, or a line has no answer of Magma in magma_check.txt')
    # the text says "kept verbatim in magma_raw.txt for 42 of the 88 curves" (run 18, review REF18, F12)
    if len(curves) != 88 or len(verbatim) != 42 or set(verbatim) - curves:
        die(f'magma_check.txt / magma_raw.txt: {len(verbatim)} verbatim of {len(curves)} curves, not 42 of 88')
    return ev, magma, verbatim, eclib_none


def theta4_files(root):
    """(run pair, curve) -> file, for Fisher's Theta_4 (tier C) outputs that end with a rank bound 1."""
    out = {}
    for path in sorted(glob.glob(os.path.join(root, G1, 'rank_fisher_theta4*.txt'))):
        rel = os.path.relpath(path, root)
        if '_negative' in rel:
            continue
        t = read(root, rel)
        first = re.match(r"rank_fisher_theta4(?:_gen)?\.py: Fisher's Theta_4(?:\(y0, y1\))? on (?:E\+ of \()?(\d+),(\d+)\)? ?(E\+|E-|D1)?", t)
        if not first or 'RESULT: Theta_4' not in t or not re.search(r'gives rank(?: E\(Q\))? <= [0-9 +-]*= 1\b', t):
            continue
        curve = first.group(3) or 'E+'
        key = ((int(first.group(1)), int(first.group(2))), curve)
        out.setdefault(key, []).append(os.path.basename(rel))
    return out


def sigma_programs(root):
    """run pair -> list of (curve, rank source) from rank_indep_heights.txt."""
    out = {}
    for line in read(root, f'{G1}/rank_indep_heights.txt').split('\n'):
        mt = re.match(r'^(\d+),(\d+) (E[+-]): ', line)
        if not mt:
            continue
        run = (int(mt.group(1)), int(mt.group(2)))
        if 'exact rank bound 1 (rank_indep.py)' in line:
            how = 'exact rank bound 1 (`rank_indep.py`, no PARI or Magma)'
        else:
            r = re.search(r'rank 1 rests on PARI\[(\d),\s?(\d)\];Magma TwoPowerIsogenyDescentRankBound:1', line)
            if not r:
                die(f'rank_indep_heights.txt: no rank source for {line[:30]}')
            how = (f'rank ≤ 1 from PARI [{r.group(1)}, {r.group(2)}] and Magma' if r.group(2) == '1'
                   else f'rank ≤ 1 from Magma (PARI [{r.group(1)}, {r.group(2)}])')
        out.setdefault(run, []).append((mt.group(3), how))
    if sum(len(v) for v in out.values()) != 12:
        die('rank_indep_heights.txt: not 12 curves')
    return out


def lvalue_pairs(root):
    out = {}
    for line in read(root, f'{G1}/census_lvalue_identify.txt').split('\n'):
        mt = re.match(r'^\s+closed by L \([^)]*\): (.*)$', line)
        mp = re.match(r'^(\d+) (\d+)\s+rank-0 by ellrank', line)
        if mp:
            cur = (int(mp.group(1)), int(mp.group(2)))
        if mt:
            out[cur] = ', '.join(re.findall(r'(w\*\S+|\S+\*K) N=', mt.group(1)))
    if len(out) != 19:
        die('census_lvalue_identify.txt: not 19 closures by L(E,1)')
    return out


def closing_rows(root):
    """(h18) pair -> the row numbers of scripts/census/g1_full/closing_curves_192.tsv"""
    out = {}
    for line in read(root, f'{G1}/closing_curves_192.tsv').split('\n'):
        f = line.split('\t')
        if line.startswith('#') or len(f) < 6 or f[0] == 'row':
            continue
        out.setdefault((int(f[1]), int(f[2])), []).append(int(f[0]))
    return out


def second_h18(root):
    """(h18) pair -> (method, the second programs of run 18), from experiments/census/second_programs/second_program.tsv"""
    out = {}
    for line in read(root, 'experiments/census/second_programs/second_program.tsv').split('\n'):
        f = line.split('\t')
        if line.startswith('#') or len(f) != 3:
            continue
        m, n = map(int, f[0].split(','))
        out[(m, n)] = (f[1], f[2])
    return out


def rows_text(rs):
    rs = sorted(rs)
    if len(rs) == 1:
        return f'row {rs[0]}'
    if rs == list(range(rs[0], rs[-1] + 1)):
        return f'rows {rs[0]}–{rs[-1]}'
    return 'rows ' + ', '.join(map(str, rs))


# --------------------------------------------------------------------------------------------------- the table
NINE = {
    (195, 28): ('NoMSS195Census', ['no_mss_195_28_census'], 'lean_rank/LeanRank/NoMSS195Census.lean'),
    (223, 167): ('NoMSS195Census', ['no_mss_223_167_census'], 'lean_rank/LeanRank/NoMSS195Census.lean'),
    (991, 263): ('NoMSS991Census', ['no_mss_991_263_abs', 'no_mss_991_263_abs_rev'], 'lean_rank/LeanRank/NoMSS991Census.lean'),
    (627, 364): ('NoMSS991Census', ['no_mss_627_364_abs', 'no_mss_627_364_abs_rev'], 'lean_rank/LeanRank/NoMSS991Census.lean'),
    (719, 161): ('NoMSS719Census', ['no_mss_719_161_abs', 'no_mss_719_161_abs_rev'], 'lean_rank/LeanRank/NoMSS719Census.lean'),
    (440, 279): ('NoMSS719Census', ['no_mss_440_279_abs', 'no_mss_440_279_abs_rev'], 'lean_rank/LeanRank/NoMSS719Census.lean'),
    (861, 620): ('NoMSS861Final', ['no_mss_861_620_abs', 'no_mss_861_620_abs_rev'], 'lean_rank/LeanRank/NoMSS861Final.lean'),
    (809, 409): ('NoMSS809Closed', ['no_mss_809_409_abs', 'no_mss_809_409_abs_rev'], 'lean_rank/LeanRank/NoMSS809Closed.lean'),
    (609, 200): ('NoMSS809Closed', ['no_mss_609_200_abs', 'no_mss_609_200_abs_rev'], 'lean_rank/LeanRank/NoMSS809Closed.lean'),
}
# the routes that the census does not count, from LEDGER.md (tier B, the paragraph after the table) and
# docs/SECOND_DESCENT_CHAIN.md ("A second route for four of the seven")
NINE_OTHER = {
    (627, 364): 'Theorem A (tier C, `docs/LAST_PAIR.md`)',
    (991, 263): 'Theorem A (tier C, `docs/LAST_PAIR.md`)',
}
EA_DM = {(195, 28), (223, 167), (609, 200), (809, 409)}


def build(root):
    D, census, S, method, dm_line, fp_line, nondeg, cc, rows, nine16, nine17, nine17c, qrows = load(root)
    ev, magma, verbatim, eclib_none = dm_programs(root)
    th4 = theta4_files(root)
    sigp = sigma_programs(root)
    lval = lvalue_pairs(root)
    dm4 = {tuple(json.loads(l)['pair']) for l in read(root, f'{G1}/dm4_log.jsonl').split('\n') if l.strip()}
    dm4x = {tuple(json.loads(l)['pair']) for l in read(root, f'{G1}/dm4_cross.jsonl').split('\n') if l.strip()}
    if len(dm4x) != 43:
        die('dm4_cross.jsonl: not 43 pairs')
    ccrows = closing_rows(root)
    sec = second_h18(root)
    for p in lval:
        if method.get(p) != 'rank0':
            die(f'{p}: an L(E,1) closure that is not in the row of rank 0')
    for (nm, names, rel) in NINE.values():
        for nme in names:
            if not has_theorem(root, rel, nme):
                die(f'{rel}: no theorem {nme}')
    cdt_rel = D['sources']['cover_descent_table']
    if not has_theorem(root, cdt_rel, 'IsMSS.ratio_ne_of_coverDescent'):
        die('no IsMSS.ratio_ne_of_coverDescent')
    cc_rel = D['sources']['census_closure']
    rows_census_rel = 'lean_rank/LeanRank/CensusRowsCensus.lean'
    if not has_theorem(root, rows_census_rel, 'no_mss_rows_census'):
        die('no CensusRowsCensus.no_mss_rows_census')
    lvalue_rel = f'{G1}/census_lvalue_exact.txt'
    lex = {}
    for line in read(root, lvalue_rel).split('\n'):
        mt = re.match(r'^(\d+) (\d+)\s+\S+\s+N = ', line)
        if mt:
            lex[(int(mt.group(1)), int(mt.group(2)))] = line
    if len(lex) != 19 or set(lex) != set(lval):
        die(f'{lvalue_rel}: not the 19 pairs of census_lvalue_identify.txt')

    out_rows = []
    del WEAKEST[:]
    weakest = WEAKEST
    tally = {}
    for idx, p in enumerate(sorted(census), 1):
        m, n = p
        k = method[p]
        typ = kind(p)
        lean = []
        if p in nondeg:
            lean.append('`IsMSS.ratio_ne_of_coverDescent`')
        if p in cc:
            nm = f'no_mss_{m}_{n}'
            if not has_theorem(root, cc_rel, nm):
                die(f'{cc_rel}: no theorem {nm}')
            lean.append(f'`CensusClosureMSS.{nm}`')
        if p in rows:
            b, rel = rows[p]
            nm = f'no_mss_{m}_{n}'
            if not has_theorem(root, rel, nm):
                die(f'{rel}: no theorem {nm}')
            lean.append(f'`{b}.{nm}` (`no_mss_rows_census`)')
        if p in qrows:
            b, rel = qrows[p]
            nm = f'no_mss_{m}_{n}'
            if not has_theorem(root, rel, nm):
                die(f'{rel}: no theorem {nm}')
            lean.append(f'`QF78.{b}.{nm}` (`no_mss_qf78_census`)')
        if p in NINE:
            mod, names, rel = NINE[p]
            lean.append(', '.join(f'`{mod}.{x}`' for x in names) + f' ([packet](reading/ratio_{m}_{n}.md))')
        tier = 'Lean' if lean else 'computation only'
        # the method, its files, the programs
        if k == 'rank0':
            if p in lval:
                meth = f'rank 0 by `L(E,1) ≠ 0` (curve `{lval[p]}`)'
                files = '`census_lvalue_identify.txt`, `census_lvalue_exact.txt`'
                ln = lex.get(p)
                if ln is None:
                    die(f'{lvalue_rel}: no line for {p}')
                iso = re.search(r'a chain of 2 rational 2-isogenies \(Velu, exact\) from the curve of \((\d+),(\d+)\) certified above', ln)
                if iso:
                    second = (f'exact script without PARI: `L(E,1)` of the curve of ({iso.group(1)},{iso.group(2)}) and an '
                              'exact chain of two 2-isogenies (`census_lvalue_exact.py`; modularity, Kolyvagin)')
                elif 'certified positive' in ln:
                    second = 'exact script without PARI: `L(E,1) > 0` by the series (`census_lvalue_exact.py`; modularity, Kolyvagin)'
                else:
                    die(f'{lvalue_rel}: the line for {p} certifies nothing')
                if p == (700, 529):
                    second += '; one run outside CI (`census_lvalue_big.py`)'
                prog = 'PARI `lfun` (identification)'
            else:
                meth = 'rank 0 (an elliptic quotient)'
                files = '`global.py` (not in `open_pairs_1000.txt`)'
                prog = 'PARI `ellrank`'
                second = 'none recorded'
                if p in sec:
                    if sec[p][0] != 'rank 0 (ellrank)':
                        die(f'second_program.tsv: {p} is not a rank-0 closure by ellrank')
                    second = sec[p][1]
            if p in cc or p in rows or p in qrows:
                second += '; rank 0 also in Lean'
        elif k == 'dm_three_curves':
            e = ev[p]
            curve, run = e['curve'], e['run']
            script = {'E04': 'dm.py', 'D1': 'dm2.py', 'E0L': 'dm3.py'}[curve]
            meth = f'Demjanenko–Manin, `{curve}` of ({pq(run)})'
            files = f'`{script}`; `dm_evidence.txt`'
            prog = 'Sage, PARI, eclib'
            h18 = sec.get(p, ('', ''))[1]
            mg = ('verbatim in `magma_raw.txt`' if verbatim.get((curve,) + run)
                  else 'verbatim in `magma_h18_raw.txt`' if h18.startswith('Magma (h18, verbatim): rank ≤ 1')
                  else 'parsed answer only, `magma_check.txt`')
            parts = []
            if e['upper_magma']:
                prog = 'Sage, PARI (rank bounds [1, 3]), eclib'
                parts.append(f'rank ≤ 1 from Magma ({mg}; PARI [1, 3])')
                th = th4.get((run, curve), [])
                if th:
                    parts.append('Fisher `Θ₄` gives rank ≤ 1 too (tier C, ' + ', '.join(f'`{x}`' for x in th) + ')')
                else:
                    parts.append('no second program for the rank bound')
            else:
                parts.append(f'Magma rank ≤ 1 ({mg})')
            if curve == 'E04':
                parts.append('eclib: no bound' if p in eclib_none else 'eclib rank ≤ 1')
            if p in dm4x:
                parts.append('closed again by four points (`dm4_cross.jsonl`)')
            if h18.startswith('Magma (h18, verbatim): rank ≤ 1, '):
                parts.append('Magma (run 18): ' + h18[len('Magma (h18, verbatim): rank ≤ 1, '):])
            second = '; '.join(parts)
        elif k == 'sigma18':
            run = p if p in sigp else partner(*p)
            if run not in sigp:
                die(f'{p}: no curve of F0*F8*GL for the pair or its partner')
            meth = f'Demjanenko–Manin, curves of `F0·F8·GL` of ({pq(run)})'
            files = '`dm_sigma.py`; `sigma_exact.py` (`sigma_exact.txt`)'
            prog = 'PARI, Sage; exact re-check'
            parts = []
            for curve, how in sigp[run]:
                th = th4.get((run, curve), [])
                parts.append(f'{curve}: {how}' + ('; Fisher `Θ₄` gives rank ≤ 1 too (tier C, ' + ', '.join(f'`{x}`' for x in th) + ')'
                                                  if th else ''))
            second = '; '.join(parts)
        elif k == 'four_point':
            run, curve, rk = fp_line[p]
            if p not in dm4:
                die(f'{p}: a four-point closure without a record in dm4_log.jsonl')
            meth = f'four points on `E0L` of rank {rk}'
            files = '`dm4.py`; `dm4_log.jsonl`; `docs/FOUR_POINTS.md`'
            prog = 'PARI, Sage'
            second = sec[p][1] if p in sec and sec[p][1].startswith('Magma (h18') else 'none recorded'
        elif k == 'two_cover':
            meth = 'two-cover descent, genus 2'
            files = '`scripts/census/gauss_descent/magma_twocover_raw.txt`'
            prog = 'Magma (transcript)'
            second = 'none (`twocover_check.py` checks the transcript)'
        elif k == 'lean9':
            dec = 'run 16' if p in nine16 else ('run 17, second decision' if p in nine17 else 'run 17, third decision')
            meth = f'second-descent chain, in Lean (counted by the owner\'s decision, {dec})'
            files = '`docs/SECOND_DESCENT_CHAIN.md`'
            prog = 'Lean kernel'
            others = [NINE_OTHER.get(p, 'second descent (tier D, `docs/SECOND_DESCENT.md`)')]
            if p in EA_DM:
                others.append('Demjanenko–Manin on `E_a` (tier D, `experiments/census/ea_dm/`)')
            second = 'not counted: ' + '; '.join(others)
        else:
            die(f'{p}: open')
        tally[(k, tier)] = tally.get((k, tier), 0) + 1
        # closing_curves_192.tsv lists the 192 closures that were on computations only in release 0.9.0: since 0.9.1 the
        # computation-only ones and the 60 of the QF78 batches
        if (tier == 'computation only' or p in qrows) != (p in ccrows):
            die(f'{p}: closing_curves_192.tsv does not list exactly the computation-only pairs of 0.9.0')
        ccol = rows_text(ccrows[p]) if p in ccrows else '—'
        # 0.9.1 (POL, DR26 §9): the weakest tier-B rows, where PARI's upper rank bound is 3 and the bound 1 that the
        # closure needs comes only from Magma's closed-source descent or from Fisher's Theta_4 (tier C)
        shown = tier
        if tier == 'computation only' and 'Fisher `Θ₄` gives rank ≤ 1 too' in second:
            shown = 'computation only (weakest: the rank bound 1 rests on Magma or Fisher\'s `Θ₄` alone; note ¹)'
            weakest.append(p)
        out_rows.append(f'| {idx} | {m} | {n} | {typ} | {meth} | {files} | {ccol} | {"; ".join(lean) if lean else "—"} | {shown} '
                        f'| {prog} | {second} |')
    return D, census, tally, out_rows


def check_totals(root, D, census, tally):
    tot = lambda k: sum(v for (kk, t), v in tally.items() if kk == k)
    lean = sum(v for (k, t), v in tally.items() if t == 'Lean')
    comp = sum(v for (k, t), v in tally.items() if t == 'computation only')
    tb = D['tier_b_rows']
    B = D['breakdown']
    want = [(tot('rank0'), tb['rank0']), (tot('dm_three_curves'), tb['dm_three_curves']), (tot('sigma18'), tb['sigma18']),
            (tot('four_point'), tb['four_point']), (tot('two_cover'), tb['two_cover']), (tot('lean9'), 9),
            (lean, B['lean']), (comp, B['computation_only']), (len(census), D['census']['listed'])]
    for k, n in B['computation_only_by_method'].items():
        want.append((tally.get((k, 'computation only'), 0), n))
    if any(a != b for a, b in want):
        die(f'the totals differ from scripts/checks/check_counts_data.json: {want}')
    # 0.9.1 (POL): the README's census section moved to the census topic README
    flat = re.sub(r'\s+', ' ', read(root, CENSUS_PAGE).replace('**', ''))
    for s in [f"{D['census']['listed']} listed, {D['census']['closed']} closed, {D['census']['open']} open",
              f"{tot('rank0')} by an elliptic curve of rank 0", f"{tot('dm_three_curves')} + {tot('sigma18')} by Demjanenko–Manin",
              f"{tot('four_point')} by four points", f"{tot('two_cover')} by Magma's two-cover descent",
              f"{tot('lean9')} in Lean, end to end", f"{lean} of the {len(census)} have a Lean proof",
              f"{comp} rest on PARI, Sage and Magma"]:
        if s not in flat:
            die(f'{CENSUS_PAGE} does not say "{s}"')
    return tot, lean, comp


def render(root):
    D, census, tally, rows = build(root)
    tot, lean, comp = check_totals(root, D, census, tally)
    c = D['census']
    kinds = {}
    for p in census:
        kinds[kind(p)] = kinds.get(kind(p), 0) + 1
    names = [('rank0', 'An elliptic curve of rank 0'), ('dm_three_curves', 'Demjanenko–Manin on three curves of rank 1'),
             ('sigma18', 'Demjanenko–Manin on the curves of `F0·F8·GL`'), ('four_point', 'Four points on `E0L` (rank 2 or 3)'),
             ('two_cover', 'Magma\'s two-cover descent (genus 2)'), ('lean9', 'In Lean end to end (owner\'s decisions, runs 16, 17; tier A, not B)')]
    L = []
    L.append('Written with Claude (an AI model) for this project. **Generated** by `scripts/tools/census_table.py` from the')
    L.append('repository\'s own files; do not edit by hand. CI (job `quick`) regenerates it and compares it byte for byte.')
    L.append('')
    L.append('# The census of edge ratios `m ≤ 1000`, one row per pair')
    L.append('')
    L.append(f'**{c["listed"]} listed, {c["closed"]} closed, {c["open"]} open.** {lean} closures have a Lean proof, '
             f'{comp} rest on computations only (PARI, Sage with eclib, Magma, and derivations not yet peer-reviewed). By the type of '
             f'`m² + n²`: {kinds.get("no square", 0)} no square, {kinds.get("square", 0)} a square, '
             f'{kinds.get("twice a square", 0)} twice a square. The script stops if any of these numbers differs from '
             '`scripts/checks/check_counts_data.json` or from the census paragraph of `experiments/census/README.md` (the README\'s '
             'census section until release 0.9.1).')
    L.append('')
    L.append('| Method (tier B; the last row: tier A) | Pairs | With a Lean proof | Computation only |')
    L.append('|---|---|---|---|')
    for k, name in names:
        L.append(f'| {name} | {tot(k)} | {tally.get((k, "Lean"), 0)} | {tally.get((k, "computation only"), 0)} |')
    L.append(f'| **All** | **{len(census)}** | **{lean}** | **{comp}** |')
    L.append('')
    L.append('## How to read a row')
    L.append('')
    L.append('- **m, n**: the pair, coprime, `1 ≤ n < m ≤ 1000`, from `exceptions1000` of `MagicSquareOfSquares/G1Census1000.lean`; '
             'the census\'s ratio is `|b + d| : |h + f|` of the edge roots (`README.md`).')
    L.append('- **type**: whether `m² + n²` is a square, twice a square, or neither ("no square"; then the pair has no '
             'degenerate solution).')
    L.append('- **method**: how the census closes the pair (tier B, `LEDGER.md`; the nine pairs counted by the owner\'s decisions: tier A, Lean end to end), with the run pair (the pair or its partner '
             '`(m + n) : (m − n)`, halved when both are even) where the curve was computed. The 268 of rank 0 are the pairs '
             'that `scripts/census/g1_full/open_pairs_1000.txt` does not list; the curve that closes each is reproduced by '
             '`global.py` (by `census_lvalue_identify.py` for the 19 closed by `L(E,1) ≠ 0`).')
    L.append('- **files**: the program and its committed output (paths under `scripts/census/g1_full/` unless given in full).')
    L.append('- **closing curve** (the rows that were computation-only in release 0.9.0: today\'s computation-only rows and the 60 of '
             'the 4-descent batches): the rows of `scripts/census/g1_full/closing_curves_192.tsv` (run 18) '
             'that give the curve or curves on which the tier-B step was computed: Weierstrass coefficients, the run pair, the '
             'map from the census pair, the method; written by `closing_curves_192.py --write` and checked by it without '
             'arguments (pure Python: every model rebuilt from `(m, n)`).')
    L.append('- **Lean**: the kernel-checked theorems that exclude the ratio for a magic square of squares. '
             '`IsMSS.ratio_ne_of_coverDescent` (main library, `MagicSquareOfSquares/CoverDescentTable.lean`) assumes '
             '`b ≠ d`, `h + f ≠ 0` and states `(b + d)·n ≠ (h + f)·m`; `CensusClosureMSS.no_mss_*` and the batch theorems '
             '`CensusRowsB*.no_mss_*` and, since 0.9.1, `QF78.Rows*.no_mss_*` (`lean_rank/`; rank 0 by 4-descents, LR78) assume '
             'nine distinct squares and state the signed ratio, `QF78.Census.no_mss_qf78_census` the census\'s form of the '
             'latter, '
             '`CensusRowsCensus.no_mss_rows_census` the census\'s `|b + d| : |h + f|` in both orders; the nine of the last '
             'row are stated for `|b + d| : |h + f|`, both orders, nine distinct squares, and each has a one-page packet.')
    L.append(f'- **tier**: "Lean" if one of those theorems covers the pair ({lean}), else "computation only" ({comp}); this is the '
             'split of `LEDGER.md` ("What the 425 closures rest on").')
    # 0.9.1 (POL, DR26 §9): the weakest tier-B rows, marked in the column "tier"
    L.append(f'- ¹ **weakest** ({len(WEAKEST)} of the {comp} computation-only closures: '
             + ', '.join(f'({m},{n})' for m, n in sorted(WEAKEST)) + '): PARI\'s upper rank bound is 3, and the bound 1 that the '
             'closure needs comes from either of two independent inputs and from no other source: Magma\'s '
             '`TwoPowerIsogenyDescentRankBound` (closed source; run on the public calculator) or Fisher\'s `Θ₄` argument '
             '(tier C). These are the weakest rows of tier B (DR26, marked since 0.9.1); `experiments/census/README.md`, '
             '"Not proved here".')
    L.append('- **computed by**, **second program**: the software of the tier-B step and what else computed the same bound '
             '(the rank bound or the `L`-value): Magma\'s `TwoPowerIsogenyDescentRankBound` through the public calculator '
             '(answers in `magma_check.txt`; kept verbatim in `magma_raw.txt` for 42 of the 88 curves and, since run 18, in '
             '`experiments/census/second_programs/magma_h18_raw.txt` for others), eclib for the `E04` '
             'lines (`eclib_check.txt`), the exact scripts `rank_indep.py`, `census_lvalue_exact.py`, Fisher\'s `Θ₄` '
             '(`rank_fisher_theta4*.py`, tier C); since run 18 (`experiments/census/second_programs/`, its README): for the '
             'rank-0 closures by `ellrank`, Magma\'s rank 0 by a descent (verbatim), the torsion step and `L(E,1) > 0` '
             'without PARI (given modularity and Kolyvagin), and an own exact 2-descent finding `dim Sel² ≥ 4` on every curve '
             'with full rational 2-torsion of the class; '
             'for the curves of Demjanenko–Manin, Magma\'s saturation of the census generator at the primes ≤ 50 and its '
             '`MordellWeilGroup` where it finished; for four points, Magma\'s rank bound, height pairing matrix and '
             'saturation. "none recorded" means that no second program\'s output is committed for '
             'that step. For the nine, the routes the census does not count.')
    L.append('')
    L.append('| # | m | n | type | method | files | closing curve | Lean | tier | computed by | second program |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|')
    L += rows
    L.append('')
    return '\n'.join(L)


def main(argv):
    root = os.path.dirname(os.path.dirname(HERE))
    if argv[:1] == ['--root']:
        root = argv[1]
    sys.stdout.write(render(root))


if __name__ == '__main__':
    main(sys.argv[1:])
