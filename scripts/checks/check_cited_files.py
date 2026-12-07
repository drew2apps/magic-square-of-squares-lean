#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (INT33, release 0.9.1, 7 December 2026).

The paper pins check: the three papers of papers/ cite this repository at release v0.9.0, commit 5322aec, and their
supplements print the SHA-256 of many cited files. papers/CITED_FILES.tsv lists every repository file the papers cite
(their supplement READMEs and reproducibility sections), with its SHA-256 at 5322aec and the hash printed in the paper
or supplement ("-" where none is printed). This script checks, for every row:
  * the file exists at the same path;
  * its SHA-256 now equals its SHA-256 at 5322aec (so a reader who follows a citation from the current tree finds the
    cited bytes);
  * the printed hash (a 12-hex prefix or a full hash) is a prefix of the SHA-256 at 5322aec.
A file the papers cite may not be changed or moved (the owner's decision of 7 December 2026); a change makes this fail.

Usage (from the repository root, or with --root):
    python3 -I -B scripts/checks/check_cited_files.py              exit 0 and 'check_cited_files: OK (...)'
    python3 -I -B scripts/checks/check_cited_files.py --selftest   planted faults (a changed byte, a moved file, a wrong
                                                                   printed hash) must be refused
Plain Python 3, no packages, no git needed.
"""
import hashlib, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TSV = os.path.join('papers', 'CITED_FILES.tsv')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def rows(text):
    out = []
    for i, line in enumerate(text.split('\n'), 1):
        if not line or line.startswith('#') or line.startswith('path\t'):
            continue
        c = line.split('\t')
        if len(c) != 4 or len(c[1]) != 64:
            out.append((i, None, None, None))
        else:
            out.append((i, c[0], c[1], c[2]))
    return out


def check(root, text, digest=None):
    """Return (n, errors); digest(path) -> SHA-256 of the file (for the selftest), None if it is missing."""
    if digest is None:
        def digest(rel):
            p = os.path.join(root, rel)
            return sha(p) if os.path.isfile(p) else None
    errors, n = [], 0
    for i, rel, h, printed in rows(text):
        if rel is None:
            errors.append(f'{TSV}:{i}: not "path<TAB>sha256<TAB>printed<TAB>cited_by"')
            continue
        n += 1
        if printed != '-' and not h.startswith(printed):
            errors.append(f'{rel}: the printed hash {printed} is not a prefix of its SHA-256 at 5322aec')
        now = digest(rel)
        if now is None:
            errors.append(f'{rel}: missing (moved or deleted)')
        elif now != h:
            errors.append(f'{rel}: changed since 5322aec (SHA-256 {now[:12]}…, at 5322aec {h[:12]}…)')
    if n == 0:
        errors.append(f'{TSV}: no rows')
    return n, errors


def selftest(root, text):
    rs = [r for r in rows(text) if r[1]]
    real = {r[1]: r[2] for r in rs}
    first, second = rs[0][1], rs[1][1]
    printed_row = next(r for r in rs if r[3] != '-')
    cases = [
        ('a changed byte', lambda rel: ('0' * 64) if rel == first else real[rel], text),
        ('a moved file', lambda rel: None if rel == second else real[rel], text),
        ('a wrong printed hash', lambda rel: real[rel],
         text.replace('\t' + printed_row[3] + '\t', '\t' + ('f' if printed_row[3][0] != 'f' else 'e') + printed_row[3][1:] + '\t', 1)),
    ]
    ok = True
    _, e0 = check(root, text, lambda rel: real[rel])
    if e0:
        print('selftest: the list fails against its own hashes; the controls mean nothing'); return False
    for name, dig, t in cases:
        _, e = check(root, t, dig)
        print(f'selftest {name}: ' + ('refused' if e else 'ACCEPTED'))
        ok &= bool(e)
    print('selftest: OK' if ok else 'selftest: FAIL')
    return ok


def main(argv):
    root = ROOT
    if '--root' in argv:
        root = argv[argv.index('--root') + 1]
    try:
        text = open(os.path.join(root, TSV), encoding='utf-8').read()
    except OSError:
        print(f'check_cited_files: FAILED ({TSV} missing)'); return 1
    if '--selftest' in argv:
        return 0 if selftest(root, text) else 1
    n, errors = check(root, text)
    for e in errors[:40]:
        print(e)
    if errors:
        print(f'check_cited_files: FAILED ({len(errors)} problems in {n} cited files)'); return 1
    printed = sum(1 for r in rows(text) if r[1] and r[3] != '-')
    print(f'check_cited_files: OK ({n} files the papers cite, each at its path with its SHA-256 of 5322aec; '
          f'{printed} printed hashes agree)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
