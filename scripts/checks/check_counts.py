#!/usr/bin/env python3
"""Written by an AI model (i17a, run 17; the second decision of run 17 by i17f, the third by i17i; rule C7 edited by z52, rule C9 added by i17h, run 17; the check of the capstone's list added by k11, run 18; LR78's 60 rows and the recursive scan of lean_rank/LeanRank by INT33, release 0.9.1), not read by a person.

The counts check: the moving numbers of the repository (scripts/checks/check_counts_data.json) against

  A. the sources they come from: the 425 pairs of G1Census1000.lean, the 119 of CoverDescentTable.lean, the six of
     CensusClosureMSS.lean, the 144 ratios of the batches of CensusRows.lean (K7, run 17), scripts/census/g1_full/
     open_pairs_1000.txt and dm_closures.txt (the tier-B methods), the seven-square residual file; and what the 425
     closures rest on (since 0.9.1: 293 with a Lean proof, 132 on computations only; 233 / 192 until 0.9.0), and (k11,
     run 18) the list `computationOnly192` of lean_rank/LeanRank/HeadlineCensus.lean, on which the capstone
     `LeanRank.Headline.census_capstone` rests: it must be exactly the 192 closures that were on computations only in
     release 0.9.0, and its `nineRatios` the nine closures counted on Lean; since 0.9.1 (LR78, INT33) also the 72 ratios
     of the 4-descent batches LeanRank.QF78.Rows1-Rows11 (the `import` lines of lean_rank/LeanRank/QF78/Census.lean):
     72 distinct, 12 with m > 1000, the other 60 census pairs closed by rank 0, among the 192, disjoint from every other
     Lean list, and exactly the 60 rows of scripts/census/g1_full/closing_curves_192.tsv whose method is "rank 0
     (ellrank)"; then `computationOnly132` of QF78/Census.lean (the 192 without them, `census_capstone_qf78`) must be
     defined as that filter and stated with length 132; the counts of release 0.7.0 (416 / 9), of
     run 16 (418 / 7) and of run 17 before its last decision (422 / 3) follow from them by leaving out the closures
     counted by the owner's decisions of run 16 (2) and of run 17 (4, then 3);
  B. the sentences of the current-state files that state them (LEDGER's header and census rows, the census line of
     the one-page README with its link to docs/DECISIONS.md, the census paragraph of history/docs/OVERVIEW.md (the README
     until run 17), docs/DECISIONS.md, the status line of history/docs/PAPER.md); the paths are in the data file, "files";
  C. phrases that contradict them, in the current-state files: README.md, docs/MAP.md, history/docs/OVERVIEW.md, history/docs/PAPER.md,
     docs/DECISIONS.md, the reader packets docs/reading/*.md, LEDGER.md
     (header, tiers table, census section, and the table rows that mention run 16 or 17), docs/NOVELTY.md (the headings of
     section 2 and the rows of sections 2.1 and 2.9), CHANGES.md (the lead line and the entries of runs 16 and later:
     the entries of earlier runs were true when written and are excluded by that rule), every README.md outside
     history/ (docs/archive/ until 0.9.1) and reviews/ (but inside reviews/checks/, the reviewers' folders that were experiments/referee_*/
     until release 0.9.0), and the comments of every Lean file of MagicSquareOfSquares/ and lean_rank/LeanRank/ (since
     0.9.1 with its subfolders: LeanRank/QF78/; REV-LR78, S1).

Rules for C. Text is cut into units (a table row, or a paragraph of prose or of a Lean comment) and units into
sentences (at '. ' and at table cell borders); quoted text ("...") is ignored; a sentence that reports what a text said
('said', 'could be read') is skipped; a sentence that is dated (it names release 0.7.0 or 0.6.0, 'until run 16',
'before run 16', 'until run 17', 'before run 17', 'without this decision', 'at publication', 'at the time', 'were
then', ...) may give the old counts. Undated, these fail:
  C1  a sentence naming (195,28), (223,167), 195:28, 223:167, no_mss_195_28 or NoMSS195, or (since run 17) one of
      the seven ratios counted by the decisions of run 17 ((991,263), (627,364), (719,161), (440,279), (861,620),
      (609,200), (809,409), in the same forms, NoMSS991, NoMSS719, NoMSS861, NoMSS809), that says 'not counted',
      'census is unchanged', 'stay(s) open', 'is open in the census' or 'counts unchanged', unless it also says that
      they are 'counted (as) closed' (as for an experiment that is itself not counted); a sentence dated 'until run
      17', 'before run 17' or 'before (without) the third decision' passes;
  C2  'nine open' or '9 open' (the nine ratios of 0.7.0 are 'the nine ratios open in 0.7.0' now); since run 17 also
      'seven open', '7 open', 'three open' or '3 open', undated;
  C3  '416 closed', '416 and 9', '416 / 9', '425 / 416', since run 17 also '418 closed', '418 / 7', '418 and 7',
      '425 / 418', '422 closed', '422 / 3', '422 and 3', '425 / 422', and 'N listed, M closed, K open' with other
      numbers than the data's;
  C4  'the nine ... stay open', 'nine ratios stay';
  C5  in a Lean comment: '(3,2)' or '(3, 2)' with 'not formalised'; 'separate steps (not in Lean)';
  C6  in LEDGER.md and docs/DECISIONS.md: the partly failed CI run 46311585473 cited as the green run;
  C7  '(HC1)' with '10⁸' and a phrase that says the sweep to 10⁸ is unfinished ('running', not 'long-running';
      'not finished'; 'nothing beyond 10⁷ is claimed'; '5.3·10⁷'), unless the sentence is dated, names run 16 or
      round 18 or 19, or says 'at the end of the run' (z52, run 17: the sweep is finished, L8 round 20; until then the
      rule was the opposite: '(HC1)' with '10⁸' needed one of 'running', 'not finished', 'recount', 'not claimed',
      'began');
  C8  in the comments of a Lean module that the counted closures import (the import closure of the modules named in
      counted_lean_roots): 'not counted' or 'census is unchanged'.
  C9  (i17h, run 17) a sentence naming Theorem M3-12 of research round 16 (tier C since run 17: a written proof
      checked by two AI agents, not in Lean, not counted) that calls it 'tier D' or 'unreviewed' (stale since run 17),
      or 'tier A', 'tier B', 'kernel-checked' or 'in Lean' (not 'not in Lean') in the 80 characters after 'M3-12' (cut at
      the next name of another result, so that 'M3-12 (tier C) and M2-U (tier D)' passes), unless dated; in a table
      row whose first cell is the id M3-12, anywhere in the row.

Exit 0 and last line 'check_counts: OK (...)' if every check passes; exit 1 otherwise. Each run also runs its negative
tests (mutated data and planted sentences, all of which must be refused) and fails if one is accepted.
Usage (from the repository root, or with --root): python3 -I scripts/checks/check_counts.py [--root DIR] [--data FILE]
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------------------------------------- reading
def read(root, rel):
    with open(os.path.join(root, rel), encoding='utf-8') as f:
        return f.read()


def read_or_fail(root, rel, fail, kind):
    try:
        return read(root, rel)
    except OSError:
        fail(kind, rel, 'missing')
        return ''


def pairs_in(text):
    return [tuple(map(int, p)) for p in re.findall(r'\((\d+),\s*(\d+)\)', text)]


def lean_list(text, name):
    m = re.search(r'def ' + re.escape(name) + r'\s*:\s*List \([^)]*\)\s*:=\s*\[(.*?)\]', text, re.S)
    if not m:
        return None
    return pairs_in(m.group(1))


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


def is_sq(x):
    return x >= 0 and math.isqrt(x) ** 2 == x


def degenerate(p):
    s = p[0] ** 2 + p[1] ** 2
    return is_sq(s) or (s % 2 == 0 and is_sq(s // 2))


# ---------------------------------------------------------------------------------------------------- A: sources
def check_sources(root, D, fail):
    src = D['sources']
    c = D['census']
    census = lean_list(read(root, src['census_list']), 'exceptions1000')
    if census is None:
        fail('A', src['census_list'], 'no exceptions1000 list')
        return
    S = set(census)
    if len(census) != c['listed'] or len(S) != len(census):
        fail('A', src['census_list'], f"{len(census)} pairs ({len(S)} distinct), data says {c['listed']}")
    for (m, n) in census:
        if not (1 <= n < m <= 1000 and math.gcd(m, n) == 1):
            fail('A', src['census_list'], f'pair {(m, n)} is not coprime with 1 <= n < m <= 1000')
    deg = {p for p in S if degenerate(p)}
    nondeg = S - deg
    if len(deg) != c['degenerate'] or len(nondeg) != c['non_degenerate']:
        fail('A', 'census', f'{len(deg)} degenerate / {len(nondeg)} not, data {c["degenerate"]} / {c["non_degenerate"]}')
    cdt = lean_list(read(root, src['cover_descent_table']), 'ratios')
    if cdt is None or set(cdt) != nondeg or len(cdt) != len(nondeg):
        fail('A', src['cover_descent_table'], 'the ratios of CoverDescent are not the non-degenerate pairs of the census')
    cc = lean_list(read(root, src['census_closure']), 'censusClosureRatios')
    if cc is None or sorted(cc) != sorted(map(tuple, D['census_closure_lean'])):
        fail('A', src['census_closure'], f'censusClosureRatios {cc} differ from the data')
    opn = [tuple(p) for p in D['open_ratios']]
    two16 = [tuple(p) for p in D['closed_by_lean_run16']]
    two17 = [tuple(p) for p in D['closed_by_lean_run17']]
    three17 = [tuple(p) for p in D['closed_by_lean_run17_three']]
    two = two16 + two17 + three17   # every closure counted on a Lean proof by a decision of the owner (runs 16, 17)
    if len(set(two)) != len(two):
        fail('A', 'data', 'a ratio counted by both decisions')
    if len(opn) != c['open'] or len(set(opn)) != len(opn):
        fail('A', 'data', f'{len(opn)} open ratios listed, open = {c["open"]}')
    if c['listed'] != c['closed'] + c['open']:
        fail('A', 'data', 'listed != closed + open')
    r07 = c['release_0_7_0']
    if r07['closed'] + r07['open'] != c['listed'] or r07['open'] != c['open'] + len(two):
        fail('A', 'data', 'release 0.7.0 counts do not fit (the two of run 16 and the 4 + 3 of run 17 are the only changes)')
    r16 = c['run_16']
    if r16['closed'] + r16['open'] != c['listed'] or r16['open'] != c['open'] + len(two17) + len(three17) or \
            r16['closed'] != r07['closed'] + len(two16):
        fail('A', 'data', 'the counts of run 16 do not fit (the 4 + 3 of run 17 are the only changes since)')
    r17 = c['run_17_four']
    if r17['closed'] + r17['open'] != c['listed'] or r17['open'] != c['open'] + len(three17) or \
            r17['closed'] != r16['closed'] + len(two17):
        fail('A', 'data', 'the counts of run 17 before its third decision do not fit (the three are the only change since)')
    for p in opn + two:
        if p not in S or p not in deg:
            fail('A', 'data', f'{p} is not a degenerate pair of the census')
    if set(opn) & set(two):
        fail('A', 'data', 'a ratio both open and closed')
    # the tier-B methods, from the scans
    op = read(root, src['open_pairs']).split('\n')
    left = set()
    for line in op:
        if line and not line.startswith('#'):
            left |= {tuple(map(int, x.split(','))) for x in line.split()}
    rank0 = S - left
    dm, fp = set(), set()
    for line in read(root, src['dm_closures']).split('\n'):
        f = line.split()
        if line.startswith('#') or len(f) != 4:
            continue
        p = tuple(map(int, f[0].split(',')))
        (fp if f[2] == 'E0L4' else dm).add(p)
    sig = {tuple(p) for p in D['sigma18']}
    tc = {tuple(p) for p in D['two_cover']}
    fp6 = fp - sig
    groups = {'rank0': rank0, 'dm_three_curves': dm, 'sigma18': sig, 'four_point': fp6, 'two_cover': tc}
    allg = set().union(*groups.values(), set(opn), set(two))
    total = sum(len(g) for g in groups.values()) + len(opn) + len(two)
    if allg != S or total != len(S):
        fail('A', 'tier B', 'the methods, the nine counted on Lean (runs 16, 17) and the open ratios do not partition the 425')
    for k, g in groups.items():
        if len(g) != D['tier_b_rows'][k]:
            fail('A', 'tier B', f'{k}: {len(g)} ratios, data says {D["tier_b_rows"][k]}')
    if sum(D['tier_b_rows'].values()) + len(two) != c['closed']:
        fail('A', 'data', 'the tier-B rows and the nine of runs 16 and 17 do not add up to closed')
    if sum(D['tier_b_rows'].values()) != r07['closed']:
        fail('A', 'data', 'the tier-B rows do not add up to the closed of 0.7.0')
    # what the closures rest on
    B = D['breakdown']
    ccs = set(cc or [])
    # K7's batches (run 17): the ratios of the modules CensusRows.lean imports; their census pairs have a Lean proof
    crt = read(root, src['census_rows'])
    rows_all = []
    for mod in re.findall(r'^import (LeanRank\.CensusRowsB\d+)$', crt, re.M):
        lst = lean_list(read(root, os.path.join('lean_rank', *mod.split('.')) + '.lean'), 'ratios')
        if lst is None:
            fail('A', mod, 'no ratios list')
            lst = []
        rows_all += lst
    rows = set(rows_all) & S
    if len(rows_all) != 144 or len(set(rows_all)) != 144 or not rows <= rank0 or rows & (set(opn) | set(two) | ccs):
        fail('A', src['census_rows'], f'{len(rows_all)} ratios ({len(rows)} census pairs); not 144, or a census pair '
             'not among the rank-0 closures, or among the open, the counted-on-Lean or the six of CensusClosure')
    rows_new = rows - nondeg
    if len(rows_new) != B['lean_census_rows'] or len(rows & nondeg) != B['census_rows_also_cover_descent']:
        fail('A', 'breakdown', f'CensusRows: {len(rows_new)} new with Lean, {len(rows & nondeg)} also by cover descent, '
             f'data {B["lean_census_rows"]}, {B["census_rows_also_cover_descent"]}')
    # LR78's 4-descent batches (release 0.9.1): the ratios of the modules LeanRank.QF78.Census imports (Rows1-Rows11);
    # their census pairs have a Lean proof (counted since 0.9.1, once the workflow qf78 is green on the release commit)
    qt = read_or_fail(root, src['qf78_census'], fail, 'A')
    q_all = []
    qmods = re.findall(r'^import (LeanRank\.QF78\.Rows\d+)$', qt, re.M)
    for mod in qmods:
        lst = lean_list(strip_comments(read(root, os.path.join('lean_rank', *mod.split('.')) + '.lean')), 'ratios')
        if lst is None:
            fail('A', mod, 'no ratios list')
            lst = []
        q_all += lst
    qset = set(q_all)
    qcen = qset & S
    out = {p for p in qset if p[0] > 1000}
    if (len(qmods) != 11 or len(q_all) != B['qf78_ratios'] or len(qset) != len(q_all) or len(qcen) != B['lean_qf78']
            or qset != qcen | out or not qcen <= rank0 or qcen & (set(opn) | set(two) | ccs | nondeg | rows)):
        fail('A', src['qf78_census'], f'QF78: {len(qmods)} batches, {len(q_all)} ratios ({len(qset)} distinct), {len(qcen)} '
             f'census pairs, {len(out)} with m > 1000; data {B["qf78_ratios"]}, {B["lean_qf78"]}; or a census pair not among '
             'the rank-0 closures, or already in another Lean list, or a ratio with m <= 1000 outside the census')
    ell = set()
    for line in read_or_fail(root, src['closing_curves'], fail, 'A').split('\n'):
        f = line.split('\t')
        if len(f) > 3 and not line.startswith('#') and f[3] == 'rank 0 (ellrank)':
            ell.add((int(f[1]), int(f[2])))
    if qcen != ell:
        fail('A', src['closing_curves'], f'the QF78 census pairs are not the {len(ell)} rows closed by "rank 0 (ellrank)": '
             f'{len(qcen - ell)} not there, {len(ell - qcen)} not in QF78')
    lean = nondeg | ccs | set(two) | rows | qcen
    if (len(nondeg) != B['lean_cover_descent'] or len(ccs) != B['lean_census_closure'] or len(two16) != B['lean_run16']
            or len(two17) + len(three17) != B['lean_run17']
            or len(lean) != B['lean'] or len(nondeg) + len(ccs) + len(two) + len(rows_new) + len(qcen) != B['lean']):
        fail('A', 'breakdown', f'Lean: {len(nondeg)} + {len(ccs)} + {len(two16)} + {len(two17) + len(three17)} + '
             f'{len(rows_new)} + {len(qcen)} = {len(lean)}, data {B}')
    closed = S - set(opn)
    comp = closed - lean
    if len(comp) != B['computation_only'] or B['lean'] + B['computation_only'] != c['closed']:
        fail('A', 'breakdown', f'{len(comp)} closures without a Lean proof, data {B["computation_only"]}')
    for k, n in B['computation_only_by_method'].items():
        if len(groups[k] & comp) != n:
            fail('A', 'breakdown', f'{k}: {len(groups[k] & comp)} without Lean, data {n}')
    if not all(p in deg for p in comp):
        fail('A', 'breakdown', 'a closure without a Lean proof is not of a degenerate type')
    # the seven-square residual
    R = D['seven_squares_residual']
    rows = [l for l in read(root, R['file']).split('\n') if re.match(r'^\d+ \d+ \|', l)]
    if len(rows) != R['supports'] or sum(l.count('OPEN') for l in rows) != R['sign_patterns']:
        fail('A', R['file'], f'{len(rows)} supports, {sum(l.count("OPEN") for l in rows)} patterns; data '
             f'{R["supports"]}, {R["sign_patterns"]}')
    return comp, set(two), qcen


# ------------------------------------------------------------------------- A2: the list of the capstone (k11, run 18)
def in_def(text, key, old, new):
    """Replace the first `old` after the first `key` (for the mutated copies of the negative tests)."""
    i = text.find(key)
    if i < 0:
        return text
    return text[:i] + text[i:].replace(old, new, 1)


def check_headline(root, D, fail, res, text=None):
    """The list `computationOnly192` of lean_rank/LeanRank/HeadlineCensus.lean, on which the capstone
    `LeanRank.Headline.census_capstone` rests, is exactly the set of closures that rest on computations only (`comp` of
    check_sources), with the count of its `computationOnly192_length`; its `nineRatios` are the nine closures counted
    on a Lean proof by the decisions of runs 16 and 17."""
    rel = D['sources']['headline_census']
    if text is None:
        text = read_or_fail(root, rel, fail, 'A')
    if res is None:
        fail('A', rel, 'the census sources were not read, so the list was not compared')
        return
    comp, nine, qcen = res
    text = strip_comments(text)
    lst = lean_list(text, 'computationOnly192')
    if lst is None:
        fail('A', rel, 'no computationOnly192 list')
        return
    S = set(lst)
    # since 0.9.1 the pinned list of 0.9.0 is the computation-only closures together with the 60 of QF78
    if len(lst) != len(S) or S != comp | qcen or comp & qcen or len(lst) != D['breakdown']['computation_only_0_9_0']:
        fail('A', rel, f'computationOnly192: {len(lst)} pairs ({len(S)} distinct), {len(S - comp - qcen)} neither on '
             f'computations only nor in QF78, {len(comp - S)} on computations only missing, {len(qcen - S)} of QF78 '
             f'missing; data {D["breakdown"]["computation_only_0_9_0"]}')
    # computationOnly132 of QF78/Census.lean: the filter of computationOnly192 by the batches' ratios, of the right length
    qrel = D['sources']['qf78_census']
    qt = strip_comments(read_or_fail(root, qrel, fail, 'A'))
    n = D['breakdown']['computation_only']
    if not re.search(r'def computationOnly132 : List \(ℕ × ℕ\) :=\s*HeadlineCensus\.computationOnly192\.filter '
                     r'\(fun q => decide \(\(\(q\.1 : ℤ\), \(q\.2 : ℤ\)\) ∉ ratiosQF78\)\)', qt) or \
            not re.search(r'theorem computationOnly132_length : computationOnly132\.length = ' + str(n) + r' :=', qt) or \
            len(S - qcen) != n:
        fail('A', qrel, f'computationOnly132 is not computationOnly192 without the ratios of the batches, or its length is '
             f'not stated as {n}')
    m = re.search(r'theorem computationOnly192_length : computationOnly192\.length = (\d+) :=', text)
    if not m or int(m.group(1)) != len(lst):
        fail('A', rel, 'computationOnly192_length does not state the length of the list')
    nl = lean_list(text, 'nineRatios')
    if nl is None or len(nl) != len(nine) or set(nl) != nine:
        fail('A', rel, 'nineRatios is not the set of the nine closures counted on a Lean proof (runs 16 and 17)')


# -------------------------------------------------------------------------------------- B: sentences with numbers
def fmt_pairs(ps):
    return ', '.join(f'({m},{n})' for m, n in ps)


def check_statements(root, D, fail):
    c = D['census']
    triple = f"{c['listed']} listed, {c['closed']} closed, {c['open']} open"
    opn = [tuple(p) for p in D['open_ratios']]
    led = read(root, 'LEDGER.md')
    header = led.split('## Tiers')[0]
    if triple not in header:
        fail('B', 'LEDGER.md', f'the header does not say "{triple}"')
    tb = D['tier_b_rows']
    for start, n in [('| {} | An elliptic curve of rank 0', tb['rank0']), ('| {} | Demjanenko–Manin on three curves', tb['dm_three_curves']),
                     ('| {}, since 25 November 2026', tb['sigma18']), ('| {}, counted apart (9 before', tb['four_point']),
                     ('| {}, counted apart: (820,799)', tb['two_cover'])]:
        if not re.search('^' + re.escape(start.format(n)), led, re.M):
            fail('B', 'LEDGER.md', f'no tier-B row beginning "{start.format(n)}"')
    m = re.search(r'^\| \*\*(\d+) open\*\* [^|]*?: ((?:\(\d+,\d+\)(?:, )?)+);', led, re.M)
    if c['open'] == 0:
        if re.search(r'^\| \*\*(\d+) open\*\*', led, re.M):
            fail('B', 'LEDGER.md', 'a tier-B row of open ratios, but the data has none open')
    elif not m or int(m.group(1)) != c['open'] or sorted(pairs_in(m.group(2))) != sorted(opn):
        fail('B', 'LEDGER.md', 'the tier-B row of the open ratios does not list the data\'s open ratios')
    if not re.search(r'^\| \*\*{} closed in tier A since run 16'.format(len(D['closed_by_lean_run16'])), led, re.M):
        fail('B', 'LEDGER.md', 'no tier-B row of the two closed in tier A since run 16')
    rows17 = [(int(m.group(1)), sorted(pairs_in(m.group(2)))) for m in
              re.finditer(r'^\| \*\*(\d+) closed in tier A since run 17[^|]*?: ((?:\(\d+,\d+\)(?:, )?)+)', led, re.M)]
    for key in ('closed_by_lean_run17', 'closed_by_lean_run17_three'):
        want = (len(D[key]), sorted(map(tuple, D[key])))
        if want not in rows17:
            fail('B', 'LEDGER.md', f'no tier-B row of the {want[0]} closures counted in tier A since run 17 ({key}), '
                 'with the data\'s ratios')
    F = D['files']
    rd = read_or_fail(root, F['readme'], fail, 'B')
    flat = re.sub(r'\s+', ' ', rd.replace('**', ''))
    if rd and (triple not in flat or fmt_pairs(opn) not in flat or '](' + F['decisions'] + ')' not in rd):
        fail('B', F['readme'], f'the census line does not state "{triple}" with the open ratios and a link to '
             f'{F["decisions"]}')
    ov = read_or_fail(root, F['overview'], fail, 'B')
    m = re.search(r'\*\*So (\d+) are open\*\*: ((?:\(\d+,\d+\)(?:, )?)+)', ov)
    if c['open'] == 0:
        if m or '**So none are open**' not in ov:
            fail('B', F['overview'], 'the census paragraph does not say "**So none are open**"')
    elif not m or int(m.group(1)) != c['open'] or sorted(pairs_in(m.group(2))) != sorted(opn):
        fail('B', F['overview'], 'the census paragraph does not list the data\'s open ratios')
    R = D['seven_squares_residual']
    if f"the current list of open supports is **{R['supports']}** ({R['sign_patterns']} sign patterns" not in ov:
        fail('B', F['overview'], 'the seven-square residual count differs from the data')
    dec = read_or_fail(root, F['decisions'], fail, 'B')
    flat = re.sub(r'\s+', ' ', dec.replace('**', ''))
    if dec and (triple not in flat or fmt_pairs(opn) not in flat):
        fail('B', F['decisions'], f'does not state "{triple}" with the open ratios')
    r16, r07, r17 = c['run_16'], c['release_0_7_0'], c['run_17_four']
    for k in (r17, r16, r07):
        if dec and f"{k['closed']} closed and {k['open']} open" not in flat:
            fail('B', F['decisions'], f"does not give the count without the decisions, {k['closed']} closed and {k['open']} open")
    pap = read_or_fail(root, F['paper'], fail, 'B')
    m = re.search(r'(\d+) theorems declared in the main library', pap)
    decl = read(root, D['sources']['declared_theorems']).strip()
    if m and m.group(1) != decl:
        fail('B', F['paper'], f'{m.group(1)} declared theorems, scripts/checks/declared_theorems.txt says {decl}')


# ------------------------------------------------------------------------------------------- C: contradicting text
DATED = re.compile(r'0\.7\.0|0\.6\.0|until run 16|before run 16|before the decision|at publication|at the time'
                   r'|describes the census before|were then|was then|\bleft (?:9|nine)\b|9 until run 16'
                   r'|[Uu]ntil run 17|[Bb]efore run 17|before the decisions? of run 17'
                   r'|(?:[Bb]efore|[Uu]ntil|[Ww]ithout) the (?:third|last) decision'
                   r'|[Ww]ithout (?:this|that|the|the second|the third|either|both|any of the|the three) decisions?\b')
REPORTED = re.compile(r'\bsaid\b|could be read')
RATIO = re.compile(r'\(195,\s?28\)|\(223,\s?167\)|195\s?:\s?28|223\s?:\s?167|no_mss_195_28|no_mss_223_167|NoMSS195'
                   r'|\(991,\s?263\)|\(627,\s?364\)|\(719,\s?161\)|\(440,\s?279\)|991\s?:\s?263|627\s?:\s?364'
                   r'|719\s?:\s?161|440\s?:\s?279|no_mss_991_263|no_mss_627_364|no_mss_719_161|no_mss_440_279'
                   r'|NoMSS991|NoMSS719'
                   r'|\(861,\s?620\)|\(609,\s?200\)|\(809,\s?409\)|861\s?:\s?620|609\s?:\s?200|809\s?:\s?409'
                   r'|no_mss_861_620|no_mss_609_200|no_mss_809_409|NoMSS861|NoMSS809')
COUNTED = re.compile(r'counted (?:as )?closed')  # the sentence itself gives the current status
STALE1 = re.compile(r'not counted|census is unchanged|\bstays? open\b|is open in the census|counts unchanged')
C2 = re.compile(r'\bnine open\b|\b9 open\b|\bseven open\b|\b7 open\b|\bthree open\b|\b3 open\b')
C3 = re.compile(r'\b416 closed|\b416 and 9\b|\b416 / 9\b|\b425 / 416\b|\b418 closed|\b418 and 7\b|\b418 / 7\b'
                r'|\b425 / 418\b|\b422 closed|\b422 and 3\b|\b422 / 3\b|\b425 / 422\b')
TRIPLE = re.compile(r'\b(\d{3}) listed, (\d{3}) closed, (\d+) open')
C4 = re.compile(r'\bthe nine\b[^.]{0,40}\bstay(?:s)? (?:counted as )?open|\bnine ratios stay\b')
C5a = re.compile(r'\(3,\s?2\)[^.]*not formali[sz]ed|not formali[sz]ed[^.]*\(3,\s?2\)')
C5b = re.compile(r'separate steps \(not in Lean\)')
C6 = re.compile(r'46311585473')
C7 = re.compile(r'\(HC1\)[^.]*10⁸|10⁸[^.]*\(HC1\)')
C7stale = re.compile(r'(?<!long-)\brunning\b|not finished|nothing beyond `?10⁷`? is claimed|5\.3·10⁷')
C7hist = re.compile(r'\brun 16\b|\bround 1[89]\b|at the end of the run')
C8 = re.compile(r'not counted|census is unchanged')
C9 = re.compile(r'\bM3-12\b')
C9bad = re.compile(r'\btier D\b|\bunreviewed\b|\btier [AB]\b|kernel-checked|(?<!not )\bin Lean\b')
C9other = re.compile(r'\b(?:M\d-[0-9A-Z]+|[A-Z]{2,}-\d+[a-z]?|Theorem [A-Z0-9])')


def c9_near(s):
    """C9: the words of C9bad in the 80 characters after 'M3-12', cut at the next name of another result."""
    for m in C9.finditer(s):
        w = s[m.end():m.end() + 80]
        o = C9other.search(w)
        if o:
            w = w[:o.start()]
        if C9bad.search(w):
            return True
    return False


def sentences(unit):
    unit = re.sub(r'"[^"\n]*"|“[^”\n]*”', ' ', unit)
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z*`(\[])|\s\|\s', unit) if s.strip()]


def md_units(text, first_line=1):
    """Table rows one by one, other text by paragraph or list item; yields (line number, text)."""
    lines = text.split('\n')
    buf, start = [], None
    for i, l in enumerate(lines):
        n = first_line + i
        if l.startswith('|'):
            if buf:
                yield start, ' '.join(buf)
                buf = []
            yield n, l
        elif not l.strip() or l.startswith('#'):
            if buf:
                yield start, ' '.join(buf)
                buf = []
            if l.startswith('#'):
                yield n, l
        else:
            if buf and re.match(r'\s*(?:[-*>]|\d+\.)\s', l):   # a list item or a quote starts a new unit
                yield start, ' '.join(buf)
                buf = []
            if not buf:
                start = n
            buf.append(l.strip())
    if buf:
        yield start, ' '.join(buf)


def lean_comment_units(text):
    """The comments of a Lean file, by paragraph: /-! -/, /-- -/, /- -/ blocks and -- lines."""
    out = []
    for m in re.finditer(r'/-[-!]?(.*?)-/', text, re.S):
        line = text.count('\n', 0, m.start()) + 1
        out.extend(md_units(m.group(1), line))
    for m in re.finditer(r'^[ \t]*--(.*)$', text, re.M):
        out.append((text.count('\n', 0, m.start()) + 1, m.group(1)))
    return out


def scan_unit(path, n, unit, D, fail, lean=False, closure=False, ledger_like=False):
    c = D['census']
    cells = unit.split('|') if unit.lstrip().startswith('|') else []
    if len(cells) > 2 and cells[1].strip() == 'M3-12' and C9bad.search(unit) and not DATED.search(unit):
        fail('C9', f'{path}:{n}', unit.strip()[:160])   # a register row whose id is M3-12: its tier cell
    for s in sentences(unit):
        if REPORTED.search(s):
            continue
        dated = bool(DATED.search(s))
        where = f'{path}:{n}'
        short = s.strip()[:160]
        if not dated:
            if RATIO.search(s) and STALE1.search(s) and not COUNTED.search(s):
                fail('C1', where, short)
            if C2.search(s):
                fail('C2', where, short)
            if C3.search(s):
                fail('C3', where, short)
            for t in TRIPLE.finditer(s):
                if (int(t.group(1)), int(t.group(2)), int(t.group(3))) != (c['listed'], c['closed'], c['open']):
                    fail('C3', where, short)
            if C4.search(s):
                fail('C4', where, short)
        if lean and (C5a.search(s) or C5b.search(s)):
            fail('C5', where, short)
        if ledger_like and C6.search(s):
            fail('C6', where, short)
        if C7.search(s) and C7stale.search(s) and not dated and not C7hist.search(s):
            fail('C7', where, short)
        if closure and C8.search(s) and not dated:
            fail('C8', where, short)
        if not dated and c9_near(s):
            fail('C9', where, short)


def lean_closure(root, roots):
    seen, todo = set(), list(roots)
    while todo:
        m = todo.pop()
        if m in seen:
            continue
        seen.add(m)
        if m.startswith('LeanRank.'):
            p = os.path.join(root, 'lean_rank', *m.split('.')) + '.lean'
        elif m.startswith('MagicSquareOfSquares.'):
            p = os.path.join(root, *m.split('.')) + '.lean'
        else:
            continue
        if os.path.exists(p):
            for l in open(p, encoding='utf-8'):
                if l.startswith('import '):
                    todo.append(l.split()[1])
    return seen


def ledger_units(text):
    """Header (before the tiers), the tiers table, the census section, and table rows that mention run 16 or 17."""
    lines = text.split('\n')
    keep = []
    sec = 'header'
    for i, l in enumerate(lines):
        if l.startswith('## '):
            sec = l
        take = (sec in ('header', '## Tiers') or sec.startswith('## Tier B')
                or (l.startswith('|') and re.search(r'run 1[67]\b', l)))
        keep.append(l if take else '')
    return md_units('\n'.join(keep))


def novelty_units(text):
    lines = text.split('\n')
    keep, sec = [], ''
    for l in lines:
        if l.startswith('### ') or l.startswith('## '):
            sec = l
        take = (l.startswith('### 2.') or (l.startswith('|') and (sec.startswith('### 2.1') or sec.startswith('### 2.9'))))
        keep.append(l if take else '')
    return md_units('\n'.join(keep))


def changes_units(text):
    """The lead line(s) and the entries of runs 16 and later; an entry of an earlier run ends the scan."""
    lines = text.split('\n')
    keep = []
    for l in lines:
        if l.startswith('  - **') and not re.match(r'  - \*\*(Seventeenth|Sixteenth|Eighteenth|Nineteenth|Twentieth) run\*\*', l):
            break
        keep.append(l)
    return md_units('\n'.join(keep))


def check_text(root, D, fail):
    scan = []
    F = D['files']
    rels = [F['readme'], F['map'], F['overview'], F['paper'], F['decisions']]
    rd = os.path.join(root, F['reading'])
    if os.path.isdir(rd):
        rels += [os.path.join(F['reading'], f) for f in sorted(os.listdir(rd)) if f.endswith('.md')]
    for rel in rels:
        if os.path.exists(os.path.join(root, rel)):
            scan.append((rel, md_units(read(root, rel)), {'ledger_like': rel == F['decisions']}))
    scan.append(('LEDGER.md', ledger_units(read(root, 'LEDGER.md')), {'ledger_like': True}))
    scan.append(('docs/NOVELTY.md', novelty_units(read(root, 'docs/NOVELTY.md')), {}))
    scan.append(('CHANGES.md', changes_units(read(root, 'CHANGES.md')), {}))
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root)
        top = rel.split(os.sep)[0]
        # 0.9.0: reviews/ is skipped except reviews/checks/ (the reviewers' folders, experiments/referee_*/ until 0.9.0)
        # 0.9.1 (POL): history/ (records of earlier states, docs/archive/ and experiments/archive/ until 0.9.1) is skipped
        dn[:] = sorted(d for d in dn if not d.startswith('.') and not (rel == '.' and d in ('archive', 'history'))
                       and not (rel == 'reviews' and d != 'checks')
                       and not (rel == 'docs' and d == 'archive'))
        if rel != '.' and 'README.md' in fn and top != 'archive' and rel != 'reviews' and os.path.join(rel, 'README.md') not in rels:
            r = os.path.join(rel, 'README.md')
            scan.append((r, md_units(read(root, r)), {}))
    closure = lean_closure(root, D['counted_lean_roots'])
    for base, prefix in [('MagicSquareOfSquares', 'MagicSquareOfSquares.'), (os.path.join('lean_rank', 'LeanRank'), 'LeanRank.')]:
        d = os.path.join(root, base)
        # 0.9.1 (REV-LR78, S1): lean_rank/LeanRank with its subfolders (LeanRank/QF78/); MagicSquareOfSquares/ has none
        for dp, dn, fn in sorted(os.walk(d)):
            dn.sort()
            for f in sorted(fn):
                if f.endswith('.lean'):
                    r = os.path.relpath(os.path.join(dp, f), root)
                    mod = prefix + os.path.relpath(os.path.join(dp, f), d)[:-5].replace(os.sep, '.')
                    scan.append((r, lean_comment_units(read(root, r)), {'lean': True, 'closure': mod in closure}))
    nfiles = 0
    for path, units, kw in scan:
        nfiles += 1
        for n, u in units:
            scan_unit(path, n, u, D, fail, **kw)
    return nfiles


# ------------------------------------------------------------------------------------------------------ the runs
def run(root, D):
    fails = []

    def fail(kind, where, what):
        fails.append(f'FAIL {kind}: {where}: {what}')
    res = check_sources(root, D, fail)
    check_headline(root, D, fail, res)
    check_statements(root, D, fail)
    nfiles = check_text(root, D, fail)
    return fails, nfiles


def negative(root, D):
    """Mutated data and planted sentences that must be refused."""
    tests = []

    def mut(f):
        E = json.loads(json.dumps(D))
        f(E)
        return E
    tests.append(('closed 417', mut(lambda E: E['census'].update(closed=417, open=8))))
    tests.append(('a closure of the third decision dropped', mut(lambda E: E['closed_by_lean_run17_three'].pop())))
    tests.append(('an open ratio added', mut(lambda E: E['open_ratios'].append([609, 200]))))
    tests.append(('rank-0 row 267', mut(lambda E: E['tier_b_rows'].update(rank0=267))))
    tests.append(('breakdown 128 / 290', mut(lambda E: E['breakdown'].update(lean=128, computation_only=290))))
    tests.append(('residual 29 supports', mut(lambda E: E['seven_squares_residual'].update(supports=29))))
    tests.append(('a closure of run 17 dropped', mut(lambda E: E['closed_by_lean_run17'].pop())))
    tests.append(('(861,620) open again', mut(lambda E: (E['open_ratios'].append([861, 620]),
                                                          E['closed_by_lean_run17_three'].remove([861, 620]),
                                                          E['census'].update(closed=424, open=1),
                                                          E['breakdown'].update(lean=232, lean_run17=6)))))
    tests.append(('run 17 count 421 / 4', mut(lambda E: E['census']['run_17_four'].update(closed=421, open=4))))
    tests.append(('breakdown without CensusRows 134 / 291', mut(lambda E: E['breakdown'].update(
        lean=134, lean_census_rows=0, computation_only=291,
        computation_only_by_method={"rank0": 177, "dm_three_curves": 94, "sigma18": 18, "four_point": 2}))))
    tests.append(('run 16 count 417 / 8', mut(lambda E: E['census']['run_16'].update(closed=417, open=8))))
    # (INT33, 0.9.1) the counts of 0.9.0, without LR78's 60 rows, and the 60 counted twice
    tests.append(('0.9.0 counts 233 / 192', mut(lambda E: E['breakdown'].update(
        lean=233, lean_qf78=0, computation_only=192,
        computation_only_by_method={"rank0": 78, "dm_three_curves": 94, "sigma18": 18, "four_point": 2}))))
    tests.append(('QF78 ratios 71', mut(lambda E: E['breakdown'].update(qf78_ratios=71))))
    refused = 0
    for name, E in tests:
        f, _ = run(root, E)
        refused += bool(f)
    planted = [
        ('C1', 'README.md', 'No square has ratio 195:28 (`no_mss_195_28`); not counted: the census is unchanged.', {}),
        ('C2', 'LEDGER.md', 'At the nine open ratios exactly two tuples remain.', {}),
        ('C3', 'docs/NOVELTY.md', 'The census is 425 listed, 416 closed, 9 open.', {}),
        ('C4', 'CHANGES.md', 'Not done: the nine open ratios stay open in the census.', {}),
        ('C5', 'X.lean', '`(3,2)`, `(2,3)` (finite checks in the written proof) are not formalised.', {'lean': True}),
        ('C6', 'LEDGER.md', 'Both green on GitHub, run 46311585473 of the test branch.', {'ledger_like': True}),
        ('C7', 'README.md', 'The (HC1) sweep to 10⁸ is still running.', {}),
        ('C8', 'Y.lean', 'Written by an AI model. Experiment, not counted.', {'lean': True, 'closure': True}),
        ('C9', 'docs/NOVELTY.md', '| M3-12 | the curves of genus 0 | D (exact sympy/PARI computations; unreviewed) |', {}),
        ('C9', 'README.md', 'Theorem M3-12 is proved in Lean.', {}),
        ('C1', 'LEDGER.md', 'The routes of 719:161 and 991:263 need the five-class step, so these ratios stay open.', {}),
        ('C2', 'docs/MAP.md', 'The seven open ratios and the second descent.', {}),
        ('C3', 'README.md', 'The census: 425 listed, 418 closed, 7 open.', {}),
        ('C3', 'X/README.md', 'Nothing here changes the census (418 closed, 7 open since run 16).', {}),
        ('C1', 'docs/MAP.md', 'K10 at 861:620 (`NoMSS861Final`): not counted in the census.', {}),
        ('C2', 'README.md', 'The three open ratios, (609,200), (809,409), (861,620).', {}),
        ('C3', 'LEDGER.md', 'The census: 425 listed, 422 closed, 3 open.', {}),
        ('C8', 'Z.lean', 'Written by an AI model (k8). Experiment, not counted.', {'lean': True, 'closure': True}),
    ]
    # (k11, run 18) mutated copies of HeadlineCensus.lean: the capstone's list must match the data exactly
    res = check_sources(root, D, lambda *a: None)
    try:
        htext = read(root, D['sources']['headline_census'])
    except OSError:
        htext = ''
    hl = lean_list(htext, 'computationOnly192') or [(0, 0)]
    first, last = '({}, {})'.format(*hl[0]), '({}, {})'.format(*hl[-1])
    k = 'def computationOnly192 '
    hmut = [in_def(htext, k, first + ', ', ''),                                          # a pair removed
            in_def(htext, k, last + ']', ']'),                                           # the last pair removed
            in_def(htext, k, first, first + ', (195, 28)'),                              # a pair closed in Lean added
            in_def(htext, k, first, '(45, 28)'),                                         # replaced by one closed in Lean
            in_def(htext, 'theorem computationOnly192_length', '= 192', '= 191'),        # a wrong count
            in_def(htext, 'def nineRatios', ', (809, 409)', '')]                         # one of the nine dropped
    # (i18, run 18; review r18h, G5) a decoy: the right list inside a comment, a list without its first pair in the code
    if k in htext:
        dk = htext.replace(k, '/- ' + k, 1)
        i0 = dk.index('/- ' + k)
        i1 = dk.index(']', i0)
        hmut.append(dk[:i1 + 1] + ' -/\n' + dk[i0 + 3:i1 + 1].replace(first + ', ', '', 1) + dk[i1 + 1:])
        # (i18, run 18; review REF18, F6) the same inside a nested block comment: /- /- -/ right list -/ wrong list
        hmut.append(dk[:i0] + '/- /- -/ ' + dk[i0 + 3:i1 + 1] + ' -/\n' + dk[i0 + 3:i1 + 1].replace(first + ', ', '', 1)
                    + dk[i1 + 1:])
    for t in hmut:
        f = []
        check_headline(root, D, lambda *a: f.append(a), res, text=t)
        refused += bool(f)
    for kind, path, text, kw in planted:
        f = []
        scan_unit(path, 1, text, D, lambda k, w, s: f.append(k), **kw)
        refused += kind in f
    # and a dated or reported sentence must pass
    ok = []
    for text in ['Release 0.7.0 had 425 listed, 416 closed, 9 open.',
                 'The text said that the census is unchanged at (195,28).',
                 'From run 16 until run 17 the census was 425 listed, 418 closed, 7 open.',
                 'Until run 17, (991,263) and (627,364) were not counted.',
                 'No configuration has centre root M·q^l with M ≤ 10⁸ ((HC1); computed, exact; review z52).',
                 'At the end of run 16 the (HC1) sweep to 10⁸ was running.',
                 'The long-running session extended (HC1) to 10⁸.',
                 'Theorem M3-12 is tier C, a written proof, not in Lean.',
                 'M3-12 (tier C) and Theorem M2-U (tier D) were integrated in run 17.',
                 'Until run 17, M3-12 was unreviewed (tier D).',
                 'Before the third decision the census was 425 listed, 422 closed, 3 open; (861,620) was not counted.',
                 'Without the third decision: 422 closed and 3 open.']:
        scan_unit('Z.md', 1, text, D, lambda k, w, s: ok.append(k))
    return refused, len(tests) + len(planted) + len(hmut), not ok


def main(argv):
    root = os.path.dirname(os.path.dirname(HERE))
    data = os.path.join(HERE, 'check_counts_data.json')
    i = 0
    while i < len(argv):
        if argv[i] == '--root':
            root = argv[i + 1]
            i += 2
        elif argv[i] == '--data':
            data = argv[i + 1]
            i += 2
        else:
            sys.exit(f'unknown argument {argv[i]}')
    with open(data, encoding='utf-8') as f:
        D = json.load(f)
    fails, nfiles = run(root, D)
    for f in fails:
        print(f)
    refused, ntests, passes = negative(root, D)
    print(f'negative tests: {refused} of {ntests} refused; dated and reported sentences accepted: {passes}')
    if fails or refused != ntests or not passes:
        print(f'check_counts: FAILED ({len(fails)} failures in {nfiles} files)')
        return 1
    c = D['census']
    print(f"check_counts: OK ({c['listed']} listed, {c['closed']} closed, {c['open']} open; "
          f"{D['breakdown']['lean']} with Lean, {D['breakdown']['computation_only']} on computations only; "
          f"{nfiles} files scanned)")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
