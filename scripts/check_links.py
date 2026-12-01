#!/usr/bin/env python3
"""Written by an AI model (i17c, run 17; the table check (3) by i18, run 18), not read by a person.

The links check: (1) every relative Markdown link `[text](target)` in a Markdown file of the tree resolves to a file
or folder of the tree (links to web pages and to anchors in the same file are not checked; text in fenced code is
skipped; `reviews/` is skipped: the reports are records and quote old text); (2) `MAP.md` names every Lean file of
`MagicSquareOfSquares/` and `lean_rank/LeanRank/` (as `` `Name` ``), every file of `docs/` (by its path), and every
folder of `experiments/` and of `experiments/research-pairing/` (as `` `name/` ``); (3) (run 18, after review REF18:
three new table rows had `|` inside code spans, so GitHub's table parser split their cells and dropped the excess) in
every Markdown table (a header row followed by a delimiter row) every row has as many cells as the header, counting
cells by the unescaped `|` as GitHub does (a `|` inside a code span must be written `\\|`). Records kept as their
authors delivered them are not edited and not failed: `experiments/research-pairing/` (the research sessions'
deliveries) and `experiments/referee_*/` (the reviewers' folders, like `reviews/`); their malformed rows are counted
and reported.

Exit 0 and last line 'check_links: OK (...)' if both hold; exit 1 otherwise. Each run also runs its negative tests (a
planted broken link, a planted unnamed Lean file and folder), which must be refused.
Usage (from the repository root, or with --root): python3 -I -B scripts/check_links.py [--root DIR]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {'.git', '.lake', '__pycache__', 'reviews'}
LINK = re.compile(r'\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)')


def md_files(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS and not d.startswith('.'))
        for f in sorted(fn):
            if f.endswith('.md'):
                yield os.path.relpath(os.path.join(dp, f), root)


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
                out.append(f'{rel}:{n}: {t}')
    return out


DELIM = re.compile(r'^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$')
RECORDS = ('experiments/research-pairing/', 'experiments/referee_')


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
    for base in ['experiments', os.path.join('experiments', 'research-pairing')]:
        for d in sorted(os.listdir(os.path.join(root, base))):
            if os.path.isdir(os.path.join(root, base, d)) and not re.search(
                    r'(?<![A-Za-z0-9_-])' + re.escape(d) + r'/`', map_text):
                miss.append(os.path.join(base, d) + '/')
    return miss


def read_map(root):
    try:
        with open(os.path.join(root, 'MAP.md'), encoding='utf-8') as f:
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
        fails.append('MAP.md missing')
    else:
        fails += ['not in MAP.md: ' + m for m in map_missing(root, map_text)]
    return fails, n


def main(argv):
    root = os.path.dirname(HERE)
    if argv[:1] == ['--root']:
        root = argv[1]
    records = []
    fails, n = run(root, records=records)
    for f in fails:
        print('FAIL', f)
    print(f'tables: {len(records)} malformed rows in records kept as delivered (experiments/research-pairing/, '
          f'experiments/referee_*/), reported, not edited')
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
    print(f'check_links: OK ({n} Markdown files outside reviews/, every relative link resolves; MAP.md names every '
          f'Lean file, docs file and experiments folder; every table row outside the records has its header\'s cells)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
