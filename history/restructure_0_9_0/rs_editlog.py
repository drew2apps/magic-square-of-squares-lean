# Written by an AI model (RS, executor of the 0.9.0 restructure), not read by a person.
"""Derive the edit log of the restructure from the trees themselves: for every file of OLD (8aa1cfa) that is kept,
compare its bytes with the file at its new path in NEW; where they differ, write the substitutions that turn the OLD
text into the NEW text, in the format that check_content_kept.py replays:

  file (NEW path), line (1-based, in the OLD file), col, old_text, new_text, class

col is the 0-based character offset in that line at the moment of the substitution (rows of one line are applied in
order), or 'D' for "delete this whole OLD line" (old_text is the line). old_text and new_text are escaped (backslash,
tab, newline, carriage return as \\\\, \\t, \\n, \\r), so that a row can insert whole lines (new_text that contains \\n).
Lines are aligned with difflib (no junk heuristic); within a line the diff is by tokens (runs of path characters,
runs of spaces, single other characters), so that a moved path is one substitution.
class: the class given by a tool log (--classes FILE: rows file, old_text, new_text, class, escaped as above) when the
same (file, old_text, new_text) is there, else 'hand'.
Each file's rows are replayed and compared with NEW before they are written (the log is exact or the program stops).

Usage: python3 -I rs_editlog.py --old OLD --new NEW --map move_map.tsv --prune prune.tsv [--classes F ...] --out edits.tsv
"""
import argparse
import collections
import difflib
import os
import re
import subprocess
import sys

TOK = re.compile(r'[\w.\-/~$@+=*:%]+|[ \t]+|.', re.S)


def esc(s):
    return s.replace('\\', '\\\\').replace('\t', '\\t').replace('\n', '\\n').replace('\r', '\\r')


def unesc(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s):
            n = s[i + 1]
            out.append({'\\': '\\', 't': '\t', 'n': '\n', 'r': '\r'}.get(n, '\\' + n))
            i += 2
            continue
        out.append(c)
        i += 1
    return ''.join(out)


def ls(root):
    out = subprocess.run(['git', '-C', root, 'ls-files', '-z'], capture_output=True, check=True).stdout
    return [f for f in out.decode('utf-8').split('\0') if f]


def read_tsv(path):
    rows = []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        a = line.split('\t')
        if a[0] in ('old_path', 'path', 'file'):
            continue
        rows.append(a)
    return rows


def newpath_fn(map_rows):
    def f(p):
        for r in map_rows:
            old, new = r[0], r[1]
            if old.endswith('/'):
                if p.startswith(old):
                    return new + p[len(old):]
            elif p == old:
                return new
        return p
    return f


def line_subs(a, b):
    """substitutions (col, old, new) turning line a into line b, cols at the moment of each substitution"""
    ta, tb = TOK.findall(a), TOK.findall(b)
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    subs, pos_a, delta = [], 0, 0
    starts, p = [], 0
    for t in ta:
        starts.append(p)
        p += len(t)
    starts.append(p)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            continue
        o, n = ''.join(ta[i1:i2]), ''.join(tb[j1:j2])
        subs.append((starts[i1] + delta, o, n))
        delta += len(n) - len(o)
    return subs


def apply_rows(text, rows):
    lines = text.split('\n')
    dead = set()
    for ln, col, o, n in rows:
        i = int(ln) - 1
        if i < 0 or i >= len(lines):
            return None
        if col == 'D':
            if lines[i] != o or i in dead:
                return None
            dead.add(i)
            continue
        c = int(col)
        if lines[i][c:c + len(o)] != o:
            return None
        lines[i] = lines[i][:c] + n + lines[i][c + len(o):]
    return '\n'.join(l for k, l in enumerate(lines) if k not in dead)


def file_rows(old, new):
    A, B = old.split('\n'), new.split('\n')
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    rows = collections.defaultdict(list)          # old line index -> [(col, o, n)]
    dead = set()
    appended = collections.defaultdict(list)      # old line index -> lines inserted after it
    prepended = []                                # lines inserted before line 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            continue
        n, m = i2 - i1, j2 - j1
        k = min(n, m)
        for t in range(k):
            for s in line_subs(A[i1 + t], B[j1 + t]):
                rows[i1 + t].append(s)
        if m > k:                                 # extra new lines after old line i1+k-1
            extra = B[j1 + k:j2]
            if i1 + k - 1 >= 0:
                appended[i1 + k - 1].extend(extra)
            else:
                prepended.extend(extra)
        for t in range(k, n):                     # extra old lines deleted
            dead.add(i1 + t)
    out = []
    # an insertion after a deleted line goes after the nearest earlier kept line (or before line 0)
    app2 = collections.defaultdict(list)
    for i in sorted(appended):
        j = i
        while j >= 0 and j in dead:
            j -= 1
        if j < 0:
            prepended.extend(appended[i])
        else:
            app2[j].extend(appended[i])
    for i in range(len(A)):
        if i in dead:
            out.append((i + 1, 'D', A[i], ''))
            continue
        cur = A[i]
        off = 0
        if i == 0 and prepended:
            ins = '\n'.join(prepended) + '\n'
            out.append((1, 0, '', ins))
            cur = ins + cur
            off = len(ins)
        for c, o, n in rows.get(i, []):
            c2 = c + off
            out.append((i + 1, c2, o, n))
            cur = cur[:c2] + n + cur[c2 + len(o):]
        if i in app2:
            ins = '\n' + '\n'.join(app2[i])
            out.append((i + 1, len(cur), '', ins))
            cur = cur + ins
    # line 0 deleted but something prepended: handled since prepended attaches to line 0 only if it is kept
    if prepended and 0 in dead:
        raise ValueError('insertion before a deleted first line')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--old', required=True)
    ap.add_argument('--new', required=True)
    ap.add_argument('--map', required=True)
    ap.add_argument('--prune', required=True)
    ap.add_argument('--classes', nargs='*', default=[])
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    np_ = newpath_fn(read_tsv(a.map))
    pruned = {r[0] for r in read_tsv(a.prune)}
    newset = set(ls(a.new))
    cls = {}
    byfile = collections.defaultdict(list)
    for cf in a.classes:
        for r in read_tsv(cf):
            cls[(r[0], unesc(r[1]), unesc(r[2]))] = r[3]
            byfile[r[0]].append((unesc(r[1]), unesc(r[2]), r[3]))

    def explain(g, a_line, b_line):
        """the classes of the logged substitutions that turn a_line into b_line, or None"""
        subs = [s for s in byfile.get(g, []) if s[0] and s[0] in a_line]
        subs.sort(key=lambda s: -len(s[0]))
        cur, used = a_line, []
        for o, n, c in subs:
            if o in cur and o not in b_line:
                cur = cur.replace(o, n)
                used.append(c)
            if cur == b_line:
                return '+'.join(sorted(set(used)))
        for o, n, c in subs:                       # second try: also substitutions whose old text survives
            if o in cur:
                cur2 = cur.replace(o, n)
                if cur2 == b_line or b_line.startswith(cur2[:0]):
                    cur = cur2
                    used.append(c)
            if cur == b_line:
                return '+'.join(sorted(set(used)))
        return None
    total, files, bad = 0, 0, []
    counts = collections.Counter()
    with open(a.out, 'w', encoding='utf-8') as fh:
        fh.write('# Written by an AI model (RS), not read by a person. Edit log of the 0.9.0 restructure, derived from the '
                 'trees (rs_editlog.py); fields escaped (\\\\ \\t \\n \\r); col D = delete the OLD line.\n')
        fh.write('file\tline\tcol\told_text\tnew_text\tclass\n')
        for f in ls(a.old):
            if f in pruned or f == 'MANIFEST.sha256':
                continue
            g = np_(f)
            if g not in newset:
                continue
            ob = open(os.path.join(a.old, f), 'rb').read()
            nb = open(os.path.join(a.new, g), 'rb').read()
            if ob == nb:
                continue
            try:
                ot, nt = ob.decode('utf-8'), nb.decode('utf-8')
            except UnicodeDecodeError:
                bad.append('binary file changed: ' + g)
                continue
            rows = file_rows(ot, nt)
            if apply_rows(ot, [(r[0], r[1], r[2], r[3]) for r in rows]) != nt:
                bad.append('rows do not replay: ' + g)
                continue
            files += 1
            A, B = ot.split('\n'), None
            byline = collections.defaultdict(list)
            for r in rows:
                byline[r[0]].append(r)
            # the new text of each old line, for the lines changed in place
            line_new = {}
            for ln, rs in byline.items():
                if all(r[1] != 'D' and '\n' not in r[3] and '\n' not in r[2] for r in rs):
                    cur = A[ln - 1]
                    for _, col, o, n in rs:
                        cur = cur[:int(col)] + n + cur[int(col) + len(o):]
                    line_new[ln] = explain(g, A[ln - 1], cur)
            for ln, col, o, n in rows:
                c = cls.get((g, o, n)) or line_new.get(ln) or 'hand'
                counts[c] += 1
                fh.write('\t'.join([g, str(ln), str(col), esc(o), esc(n), c]) + '\n')
                total += 1
    for b in bad:
        print('FAIL', b)
    print('rs_editlog: %d rows in %d files; by class: %s' % (total, files, dict(sorted(counts.items()))))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
