#!/usr/bin/env python3
"""Written by an AI model (INDEX, run 25; four index controls added by PROMO for 0.9.0), not read by a person.

Search the repository's results before re-deriving one (Rule 0).

Usage (from the repository root):
    python3 scripts/tools/find_result.py "5 mod 8"
    python3 scripts/tools/find_result.py partner map
    python3 scripts/tools/find_result.py "E0L" --max 5
    python3 scripts/tools/find_result.py "Theorem D" --files docs/LAST_PAIR.md
    python3 scripts/tools/find_result.py --selftest

Each argument is a phrase; a line matches when it contains every phrase (case ignored, after a
normalisation that drops backticks, asterisks, parentheses and `≡`, so "5 mod 8" finds
"≡ 5 (mod 8)"). If a phrase of several words is found nowhere, its words are matched separately
and the hit is marked "words". Searched, in this order: docs/RESULTS_INDEX.md, docs/LEAN_THEOREMS.md,
docs/LEAN_THEOREMS_RANK.md, docs/NOVELTY.md, LEDGER.md, docs/MAP.md, docs/*.md, docs/**/*.md (with --all also
experiments/**/*.md, reviews/*.md and the other top-level .md files). Output: path:line and the matching row, cut around the match.
Plain Python 3, no dependencies.
"""
import argparse
import glob
import os
import re
import sys
import unicodedata

PRIMARY = ['docs/RESULTS_INDEX.md', 'docs/LEAN_THEOREMS.md', 'docs/LEAN_THEOREMS_RANK.md',
           'docs/NOVELTY.md', 'LEDGER.md', 'docs/MAP.md']


def norm(s):
    s = unicodedata.normalize('NFKC', s)   # ² -> 2, subscripts -> digits
    s = s.lower()
    s = re.sub(r'[`*()≡\\]', ' ', s)
    s = re.sub(r'\s+', ' ', s)
    return s


def sources(root, include_all):
    seen, out = set(), []

    def add(p):
        full = os.path.join(root, p)
        if os.path.isfile(full) and p not in seen:
            seen.add(p)
            out.append(p)
    for p in PRIMARY:
        add(p)
    for p in sorted(glob.glob(os.path.join(root, 'docs', '*.md'))) + \
            sorted(glob.glob(os.path.join(root, 'docs', '**', '*.md'), recursive=True)):
        add(os.path.relpath(p, root))
    if include_all:
        for pat in ('experiments/**/*.md', 'reviews/*.md', '*.md'):
            for p in sorted(glob.glob(os.path.join(root, pat), recursive=True)):
                add(os.path.relpath(p, root))
    return out


def snippet(line, phrases, width):
    line = line.rstrip('\n')
    if len(line) <= width:
        return line
    low = norm(line)
    # find an approximate position of the first phrase in the raw line
    pos = 0
    for ph in phrases:
        k = low.find(ph)
        if k >= 0:
            pos = int(k * len(line) / max(1, len(low)))
            break
    start = max(0, pos - width // 3)
    end = min(len(line), start + width)
    return ('…' if start > 0 else '') + line[start:end] + ('…' if end < len(line) else '')


def search(root, terms, files=None, include_all=False, maxper=8, width=320):
    phrases = [norm(t).strip() for t in terms if norm(t).strip()]
    if not phrases:
        return []
    paths = files or sources(root, include_all)
    texts = {}
    for p in paths:
        try:
            texts[p] = open(os.path.join(root, p), encoding='utf-8').read().split('\n')
        except (OSError, UnicodeDecodeError):
            continue
    # decide, per phrase, whether it occurs as a phrase anywhere
    mode = {}
    for ph in phrases:
        mode[ph] = 'phrase' if any(ph in norm(l) for ls in texts.values() for l in ls) else 'words'
    hits = []
    for p in paths:
        if p not in texts:
            continue
        n = 0
        for i, l in enumerate(texts[p], 1):
            nl = norm(l)
            ok = True
            for ph in phrases:
                if mode[ph] == 'phrase':
                    ok = ph in nl
                else:
                    ok = all(re.search(r'(?<![a-z0-9])' + re.escape(w) + r'(?![a-z0-9])', nl) for w in ph.split())
                if not ok:
                    break
            if ok:
                n += 1
                if n <= maxper:
                    hits.append((p, i, snippet(l, phrases, width),
                                 'words' if any(mode[x] == 'words' for x in phrases) else ''))
        if n > maxper:
            hits.append((p, 0, f'… {n - maxper} more matching lines in {p} (use --max)', ''))
    return hits


def selftest(root):
    """Controls: the three named in the brief (each must hit a table row), index controls, two negative controls."""
    checks = [
        (['5 mod 8'], 'edge_norm'),
        (['partner'], 'CensusPartners'),
        (['E0L'], '| `E0L` | `F0·L`, `F0·U`, `F8·L`, `F8·U` | 4 |'),
    ]
    ok = True
    for terms, want in checks:
        hits = search(root, terms, maxper=10_000, width=10_000)
        found = [h for h in hits if want in h[2] and h[2].lstrip().startswith('|')]  # a table row, not prose
        where = f'{found[0][0]}:{found[0][1]}' if found else '-'
        print(f'positive control {terms!r} -> {want!r}: {"OK" if found else "FAIL"} ({where})')
        ok &= bool(found)
    # controls on the results index itself (skipped when docs/RESULTS_INDEX.md is absent)
    if os.path.isfile(os.path.join(root, 'docs/RESULTS_INDEX.md')):
        idx = ['docs/RESULTS_INDEX.md']
        for terms, want in [(['L5'], 'R-G1-1b-a'), (['Theorem D'], 'R-DES-01'), (['Theorem D'], 'R-G1-DENS'),
                            (['mirror'], 'R-G1-PARTNER'), (['six hard rows'], 'R-CEN-SIX'),
                            (['Lemma F'], 'R-G1-4-MULT'), (['E_mix'], 'R-EMIX'),
                            # 0.9.0 (PROMO): the tier promotions are found under their common names
                            (['Lemma F'], 'R-090-LEMMAF'), (['Theorem 9.6'], 'R-090-THM96'),
                            (['delta half'], 'R-090-DELTA'), (['root number'], 'R-090-ROOTNUM')]:
            hits = search(root, terms, files=idx, maxper=10_000, width=10_000)
            found = [h for h in hits if h[2].startswith('| ' + want + ' |')]
            print(f'index control {terms!r} -> {want}: {"OK" if found else "FAIL"}')
            ok &= bool(found)
    else:
        print('index controls skipped (no docs/RESULTS_INDEX.md)')
    neg = search(root, ['zzqx no such result 9137'])
    print(f'negative control (nonsense phrase): {"OK" if not neg else "FAIL"}')
    ok &= not neg
    neg2 = search(root, ['edge_norm', 'zzqx'])
    print(f'negative control (one phrase absent): {"OK" if not neg2 else "FAIL"}')
    ok &= not neg2
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('terms', nargs='*')
    ap.add_argument('--root', default='.')
    ap.add_argument('--all', action='store_true', help='also experiments/**/*.md, reviews/*.md and the top-level .md files')
    ap.add_argument('--files', nargs='*', help='search only these files (paths from the root)')
    ap.add_argument('--max', type=int, default=8, help='lines shown per file (default 8)')
    ap.add_argument('--width', type=int, default=320)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # paths are from the repository root, wherever it is called from
    if a.selftest:
        sys.exit(0 if selftest(a.root) else 1)
    if not a.terms:
        ap.print_help(); sys.exit(2)
    hits = search(a.root, a.terms, a.files, a.all, a.max, a.width)
    if not hits:
        print('nothing found; searched:', ', '.join(a.files or sources(a.root, a.all)[:8]),
              '…' if not a.files and len(sources(a.root, a.all)) > 8 else '')
        sys.exit(1)
    cur = None
    for p, i, s, m in hits:
        if p != cur:
            print(f'\n== {p}')
            cur = p
        print(f'{p}:{i}:{" [words]" if m else ""} {s}' if i else s)


if __name__ == '__main__':
    main()
