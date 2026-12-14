#!/usr/bin/env python3
"""Written with Claude (an AI model), R092, release 0.9.2 (8 December 2026, UTC).

The record of every line R092 edited when it split the surface W of the candidate first called 0.10.0 (never released)
into experiments/exceptional_locus/surface_w/ and history/surface_w_2026-12-08/ (REF092 SHOULD 6, after the precedent
of history/restructure_0_9_1/edits_0_9_1.tsv). For every row of history/MOVED_IN_0.9.2.tsv whose old and new files are
both text, the lines that differ are written as rows "file, line, old, new" (file and line of release 0.9.2; a deleted
line has line "-" and the candidate's line number in brackets in the old cell). Files of the candidate are byte for
byte where no row names them. The candidate's tree is not in this repository: give its surface_w/ folder (from the
bundle r010.bundle of 8 December 2026, commit 16efad8) to regenerate the table and compare.

usage: python3 -I -B history/restructure_0_9_2/edits_0_9_2.py --candidate <its surface_w/> --repo <repo> [--out <tsv>]
       (--check: exit 1 if the table differs from history/restructure_0_9_2/edits_0_9_2.tsv)
Plain Python 3."""
import argparse, difflib, os, sys

OLD = 'experiments/exceptional_locus/surface_w/'


def text(p):
    try:
        b = open(p, 'rb').read()
        return None if b'\x00' in b[:4096] else b.decode('utf-8').split('\n')
    except (OSError, UnicodeDecodeError):
        return None


def cell(s):
    return s.replace('\\', '\\\\').replace('\t', '\\t')


def rows(cand, repo):
    out = []
    for line in open(os.path.join(repo, 'history/MOVED_IN_0.9.2.tsv'), encoding='utf-8'):
        if line.startswith(('#', 'old_path\t')) or not line.strip():
            continue
        old, new, what = line.rstrip('\n').split('\t')
        if what.startswith('replaced'):
            out.append((new, '-', f'[the candidate\'s {old}]', '[replaced by a new file]'))
            continue
        a = text(os.path.join(cand, old[len(OLD):]))
        b = text(os.path.join(repo, new))
        if a is None or b is None or a == b:
            continue
        if what == 'merged':  # its lines are part of the merged program's rows
            continue
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                continue
            n = max(i2 - i1, j2 - j1)
            for k in range(n):
                o = a[i1 + k] if i1 + k < i2 else ''
                if j1 + k < j2:
                    out.append((new, str(j1 + k + 1), cell(o), cell(b[j1 + k])))
                else:
                    out.append((new, '-', f'[{i1 + k + 1}] ' + cell(o), ''))
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--candidate', required=True); ap.add_argument('--repo', required=True)
    ap.add_argument('--out'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args(argv)
    body = 'file\tline\told\tnew\n' + ''.join('\t'.join(r) + '\n' for r in rows(a.candidate, a.repo))
    ref = os.path.join(a.repo, 'history/restructure_0_9_2/edits_0_9_2.tsv')
    if a.check:
        ok = open(ref, encoding='utf-8').read() == body
        print('edits_0_9_2: ' + ('OK (the table is what the candidate and this tree give)' if ok else 'DIFFERS'))
        return 0 if ok else 1
    open(a.out or ref, 'w', encoding='utf-8').write(body)
    print(f'edits_0_9_2: {body.count(chr(10)) - 1} rows written')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
