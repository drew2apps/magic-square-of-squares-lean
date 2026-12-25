#!/usr/bin/env python3
"""Written by an AI model (i17c, run 17; the table check (3) by i18, run 18), not read by a person.

The links check: (1) every relative Markdown link `[text](target)` in a Markdown file of the tree resolves to a file
or folder of the tree (links to web pages and to anchors in the same file are not checked; text in fenced code is
skipped; `reviews/` is skipped, except `reviews/checks/`, the reviewers' folders (`experiments/referee_*/` until release
0.9.0): the reports are records and quote old text); (2) `docs/MAP.md` names every Lean file of
`MagicSquareOfSquares/` and `lean_rank/LeanRank/` (as `` `Name` ``), every file of `docs/` (by its path), and every
folder of `experiments/` and every folder inside one of them (since release 0.9.0, when `experiments/` became topic
folders; until then: every folder of `experiments/` and of `experiments/research-pairing/`) (as `` `name/` ``); (3) (run 18, after review REF18:
three new table rows had `|` inside code spans, so GitHub's table parser split their cells and dropped the excess) in
every Markdown table (a header row followed by a delimiter row) every row has as many cells as the header, counting
cells by the unescaped `|` as GitHub does (a `|` inside a code span must be written `\\|`). Records kept as their
authors delivered them are not edited and not failed: the research sessions' deliveries (until release 0.9.0
`experiments/research-pairing/`; since then the folders listed in RECORDS, in their topic folders; since 0.9.0 also two
files of the tier promotions, pinned by their folders' SHA256SUMS) and the reviewers'
folders (until 0.9.0 `experiments/referee_*/`, since then `reviews/checks/`, skipped with `reviews/`); their malformed
rows are counted and reported.

Exit 0 and last line 'check_links: OK (...)' if both hold; exit 1 otherwise. Each run also runs its negative tests (a
planted broken link, a planted unnamed Lean file and folder), which must be refused.
Usage (from the repository root, or with --root): python3 -I -B scripts/checks/check_links.py [--root DIR]
Release 0.9.0 (RS): the root is two folders up (scripts/checks/), rule (2) and RECORDS follow the topic layout.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {'.git', '.lake', '__pycache__', 'reviews'}
LINK = re.compile(r'\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)')


def md_files(root):
    rev = os.path.join(root, 'reviews')
    for dp, dn, fn in os.walk(root):
        # 0.9.0: of reviews/ only reviews/checks/ is read (the reviewers' folders, experiments/referee_*/ until 0.9.0)
        dn[:] = sorted(d for d in dn if (d not in SKIP_DIRS or (d == 'reviews' and os.path.samefile(dp, root)))
                       and not d.startswith('.') and not (os.path.samefile(dp, rev) and d != 'checks'))
        if os.path.exists(rev) and os.path.samefile(dp, rev):
            continue
        for f in sorted(fn):
            if f.endswith('.md'):
                yield os.path.relpath(os.path.join(dp, f), root)


# 0.9.1 (POL, after POLINV's draft for 1.0.0): records keep their bytes. A link of a record (history/, reviews/checks/,
# CHANGES.md) that no longer resolves is accepted if it resolves through the redirect table history/MOVED_IN_0.9.1.tsv:
# read from the record's old place (a record that moved), or to a target that moved. Such links are counted and
# reported, not failed.
REDIRECT_TABLE = os.path.join('history', 'MOVED_IN_0.9.1.tsv')
# 0.9.2 (R092): also history/MOVED_IN_0.9.2.tsv, the surface W of the candidate first called 0.10.0 (old -> new; its third
# column says what), for the links of reviews/checks/ (records) to that candidate's paths
REDIRECT_TABLES = (REDIRECT_TABLE, os.path.join('history', 'MOVED_IN_0.9.2.tsv'))
REDIRECTED = []
_TABLES = {}


def _tables(root):
    if root not in _TABLES:
        fwd, rev = {}, {}
        for t in (os.path.join(root, x) for x in REDIRECT_TABLES):
            if not os.path.exists(t):
                continue
            for line in open(t, encoding='utf-8'):
                if line.startswith('#') or line.startswith('old_path\t') or not line.strip():
                    continue
                f = line.rstrip('\n').split('\t')
                if len(f) >= 2:
                    fwd[f[0]] = f[1]
                    rev[f[1]] = f[0]
        _TABLES[root] = (fwd, rev)
    return _TABLES[root]


def redirected(root, rel, path):
    rel = rel.replace(os.sep, '/')
    if not (rel.startswith(('history/', 'reviews/checks/')) or rel == 'CHANGES.md'):
        return False
    fwd, rev = _tables(root)
    for base in (rel, rev.get(rel, rel)):
        tgt = os.path.normpath(os.path.join(os.path.dirname(base), path)).replace(os.sep, '/').rstrip('/')
        if os.path.exists(os.path.join(root, tgt)):
            return True
        if tgt in fwd and os.path.exists(os.path.join(root, fwd[tgt])):
            return True
        pre = [(o, n) for o, n in fwd.items() if o.startswith(tgt + '/')]
        if pre:  # a folder: its files moved under one new folder
            o, n = pre[0]
            if os.path.isdir(os.path.join(root, n[:len(n) - (len(o) - len(tgt))])):
                return True
    return False


def broken_links(root, rel, text):
    out = []
    text = re.sub(r'```.*?```', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)
    for n, line in enumerate(text.split('\n'), 1):
        for m in LINK.finditer(line):
            t = m.group(1)
            if re.match(r'^[a-z][a-z0-9+.-]*:', t) or t.startswith('#'):
                continue
            path = t.split('#')[0]
            if not path or not re.search(r'[A-Za-z0-9_./-]', path) or re.fullmatch(r'[^/.]*[^\x00-\x7f][^/.]*', path):
                continue  # mathematics such as ](ℚ_p) is not a link
            if not os.path.exists(os.path.normpath(os.path.join(root, os.path.dirname(rel), path))):
                if redirected(root, rel, path):
                    REDIRECTED.append(f'{rel}:{n}: {t}')
                    continue
                out.append(f'{rel}:{n}: {t}')
    return out


DELIM = re.compile(r'^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$')
# the research session's deliveries, at their places since release 0.9.0 (history/MOVED_IN_0.9.0.md)
RECORDS = (
    'reviews/checks/',
    'experiments/census/nine_ratios_sheets/',
    'experiments/census/nine_ratios_specs/',
    'experiments/census/nine_ratios_routes/',
    'experiments/census/plain_descent_routes/',
    'experiments/census/last_pair_ranks/',
    'experiments/census/theta4_440_279/',
    'experiments/local_laws_and_pairings/note2/',
    'experiments/local_laws_and_pairings/note4/',
    'experiments/local_laws_and_pairings/explore3/',
    'experiments/local_laws_and_pairings/explore4/',
    'experiments/local_laws_and_pairings/explore5/',
    'experiments/local_laws_and_pairings/explore_rev/',
    'experiments/local_laws_and_pairings/family_theorem/',
    'experiments/local_laws_and_pairings/pairing_conjecture/',
    'experiments/local_laws_and_pairings/five_form_pairing/',
    'experiments/local_laws_and_pairings/fisher2017_check/',
    'experiments/local_laws_and_pairings/good_prime_mechanism/',
    'experiments/local_laws_and_pairings/local_law_2_5/',
    'experiments/local_laws_and_pairings/weak_form_tau/',
    'experiments/exceptional_locus/exceptional_rank/',
    'experiments/exceptional_locus/exceptional_family/',
    'experiments/exceptional_locus/xexc_geometry/',
    'experiments/exceptional_locus/xexc_curves/',
    'experiments/exceptional_locus/xexc_prior_art/',
    # 0.9.2 (INT010 for the candidate first called 0.10.0, R092): the research reports of the surface W, copied as
    # delivered (their tables are not edited), now in the record history/surface_w_2026-12-08/; their links are still
    # checked: RECORDS only turns malformed table rows into a report (REF010 N5)
    'history/surface_w_2026-12-08/congruent/aprime/REPORT.md',
    'history/surface_w_2026-12-08/corner_law/twist/REPORT.md',
    'history/surface_w_2026-12-08/fibre_laws/REPORT.md',
    # 23 December 2026 (INT094, after 0.9.2): the reports of the research of 22-23 December 2026, copied as delivered
    # under an integrator's note (their tables are not edited); their links are still checked
    'history/surface_w_2026-12-23/',
    # 24 December 2026 (INT095, after 0.9.2): the record of the wall rounds, copied as delivered (machine paths written
    # <workspace>/); their tables are not edited; their links are still checked
    'history/wall_2026-12-24/',
    'experiments/curves_on_the_surface/round16_moonshot/',
    'experiments/curves_on_the_surface/round17/',
    'experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/',
    'experiments/centre_primes/sunit_theorem/',
    'experiments/centre_primes/sunit_r1/',
    'experiments/centre_primes/nine_two_primes/',
    'experiments/centre_primes/nine_two_primes_all/',
    'experiments/centre_primes/nine_two_primes_check/',
    'experiments/centre_primes/nine_three_primes/',
    'experiments/seven_squares/sunit_r2/',
    'experiments/seven_squares/seven_two_primes/',
    'experiments/seven_squares/hourglass_long_shots/',
    'experiments/seven_squares/hourglass_fixed_cofactor/',
    'experiments/seven_squares/hourglass_fixed_prime_power/',
    'experiments/seven_squares/hourglass_fixed_cofactor_check/',
    'experiments/seven_squares/hourglass_four_forms/',
    'experiments/seven_squares/seven_cyclotomic/',
    'experiments/seven_squares/seven_goal_eliminations/',
    'experiments/seven_squares/seven_goal_modular/',
    'experiments/seven_squares/seven_goal_cones/',
    'experiments/seven_squares/seven_goal_baker/',
    'experiments/seven_squares/seven_goal_residual/',
    'experiments/seven_squares/seven_cone_diagonal/',
    'experiments/seven_squares/seven_cone_symmetric/',
    'experiments/seven_squares/seven_cone_crosscheck/',
    'experiments/seven_squares/seven_cone_curves/',
    'experiments/seven_squares/seven_cone_residual/',
    'experiments/seven_squares/side_chabauty/',
    'experiments/seven_squares/review_fixes_rounds_12_13/',
    'experiments/local_laws_and_pairings/pairing_formula/',
    'history/sessions/research_session_rounds/',
    # 0.9.0 (PROMO): the tier-promotion writer w2's FIXES.md, copied unedited and pinned by its folder's SHA256SUMS
    # (one table row has `4 | mn` in a code span)
    'experiments/fibre_arithmetic_and_selmer/selmer_e08/e08_selmer/tier_c_w2/FIXES.md',
    'experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/tier_c_w2/FIXES.md',
    # 0.9.1 (INT31): three notes of the forced-class research whose tables have pipes in their formulas (reported, not edited)
    'experiments/fibre_arithmetic_and_selmer/forced_class/limits/R33.md',
    'experiments/fibre_arithmetic_and_selmer/forced_class/limits/STRUCTURE.md',
    'experiments/fibre_arithmetic_and_selmer/forced_class/sign_laws/LAWS.md',
)


def n_cells(line):
    s = line.strip()
    parts = re.split(r'(?<!\\)\|', s)
    if s.startswith('|'):
        parts = parts[1:]
    if s.endswith('|') and not s.endswith('\\|'):
        parts = parts[:-1]
    return len(parts)


def bad_table_rows(rel, text):
    """Rows of Markdown tables whose cell count differs from the header's (fenced code skipped)."""
    out, lines, fence, i = [], text.split('\n'), False, 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith('```'):
            fence = not fence
            i += 1
            continue
        if not fence and '|' in line and i + 1 < len(lines) and '-' in lines[i + 1] and DELIM.match(lines[i + 1]):
            h = n_cells(line)
            j = i + 1
            while j < len(lines) and lines[j].strip() and '|' in lines[j]:
                if n_cells(lines[j]) != h:
                    out.append(f'{rel}:{j + 1}: {n_cells(lines[j])} cells, header {h}')
                j += 1
            i = j
            continue
        i += 1
    return out


def map_missing(root, map_text):
    miss = []
    for base in ['MagicSquareOfSquares', os.path.join('lean_rank', 'LeanRank')]:
        for f in sorted(os.listdir(os.path.join(root, base))):
            if f.endswith('.lean') and not re.search(r'`' + re.escape(f[:-5]) + r'`', map_text):
                miss.append(os.path.join(base, f))
    for dp, dn, fn in os.walk(os.path.join(root, 'docs')):
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), root)
            if rel not in map_text:
                miss.append(rel)
    exp = os.path.join(root, 'experiments')
    bases = ['experiments'] + [os.path.join('experiments', d) for d in sorted(os.listdir(exp))
                               if os.path.isdir(os.path.join(exp, d))]
    for base in bases:
        for d in sorted(os.listdir(os.path.join(root, base))):
            if os.path.isdir(os.path.join(root, base, d)) and not re.search(
                    r'(?<![A-Za-z0-9_-])' + re.escape(d) + r'/`', map_text):
                miss.append(os.path.join(base, d) + '/')
    return miss


def read_map(root):
    try:
        with open(os.path.join(root, 'docs/MAP.md'), encoding='utf-8') as f:
            return f.read()
    except OSError:
        return None


def run(root, extra_md=None, map_text=None, records=None):
    fails, n = [], 0
    for rel in md_files(root):
        n += 1
        with open(os.path.join(root, rel), encoding='utf-8') as f:
            text = f.read()
        fails += ['broken link ' + b for b in broken_links(root, rel, text)]
        bad = bad_table_rows(rel, text)
        if rel.replace(os.sep, '/').startswith(RECORDS):
            if records is not None:
                records += bad
        else:
            fails += ['table row ' + b for b in bad]
    if extra_md:
        fails += ['broken link ' + b for b in broken_links(root, *extra_md)]
        fails += ['table row ' + b for b in bad_table_rows(*extra_md)]
    if map_text is None:
        map_text = read_map(root)
    if map_text is None:
        fails.append('docs/MAP.md missing')
    else:
        fails += ['not in docs/MAP.md: ' + m for m in map_missing(root, map_text)]
    return fails, n


def main(argv):
    root = os.path.dirname(os.path.dirname(HERE))
    if argv[:1] == ['--root']:
        root = argv[1]
    records = []
    fails, n = run(root, records=records)
    for f in fails:
        print('FAIL', f)
    print(f'tables: {len(records)} malformed rows in records kept as delivered (the research session\'s folders, '
          f'reviews/checks/: RECORDS), reported, not edited')
    print(f'redirected: {len(set(REDIRECTED))} links of records (history/, reviews/checks/, CHANGES.md) resolve only through '
          f'{" or ".join(REDIRECT_TABLES)} (moved in 0.9.1, 0.9.2), reported, not edited')
    # negative tests
    mp = read_map(root) or ''
    neg = [run(root, extra_md=('README.md', 'see [x](docs/NO_SUCH_FILE.md)'))[0],
           run(root, map_text=mp.replace('`NoMSS195Final`', '`NoMSS195Fina1`'))[0],
           run(root, map_text=mp.replace('seven_cone_residual/', 'seven_cone_residua1/'))[0],
           run(root, extra_md=('README.md', '| A | B |\n|---|---|\n| `|b + d|` | x |\n'))[0]]
    refused = sum(len(f) > len(fails) for f in neg)
    print(f'negative tests: {refused} of {len(neg)} refused')
    if fails or refused != len(neg):
        print(f'check_links: FAILED ({len(fails)} failures in {n} Markdown files)')
        return 1
    print(f'check_links: OK ({n} Markdown files outside reviews/ or in reviews/checks/, every relative link resolves; docs/MAP.md names every '
          f'Lean file, docs file, experiments folder and folder of a topic folder; every table row outside the records has its header\'s cells)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
