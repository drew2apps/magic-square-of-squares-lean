"""Written by an AI model (LAYOUT, planning agent of release 0.9.0), not read by a person. Extended by RS (the
executor): escaped fields and whole-line deletions in the edit log (see apply_edits), with two more negative controls.

The "nothing was lost" test of the 0.9.0 restructure. It compares two trees, OLD (8aa1cfa) and NEW (a commit of the
restructure), file by file and as content multisets:

  1. every OLD file that move_map.tsv moves is at its new path; every other OLD file that prune.tsv does not delete is
     at its old path;
  2. that file's bytes are identical, or (with --edits) they are the OLD bytes with exactly the substitutions that the
     edit log lists for that file, applied in order; any other change is refused; the files named by --frozen
     (pinned bytes: a SHA256SUMS, a certificate, docs/VERIFIED_BUILD.md, MANIFEST.txt) must be byte-identical;
  3. every pruned file's sha256 is still present in NEW when prune.tsv says it is an exact duplicate (the kept copy);
     the other pruned files are listed with their sha256 (deleted on purpose; history keeps them);
  4. NEW has no file that is neither a moved, kept or edited OLD file nor listed by --added (new files such as
     docs/MOVED_IN_0.9.0.md and new topic READMEs) or MANIFEST.sha256;
  5. the content multiset: multiset(OLD) = multiset(NEW without --added files, edited files replaced by their OLD
     bytes) + multiset(pruned).

Usage (from anywhere):
  python3 -I check_content_kept.py --old OLD_TREE --new NEW_TREE --map move_map.tsv --prune prune.tsv
        [--edits edits.tsv] [--added added.txt] [--frozen frozen.txt] [--prune-conditional]
  python3 -I check_content_kept.py --selftest       # the negative controls: five planted faults, each must be refused

OLD_TREE and NEW_TREE are git work trees (files are taken from `git ls-files`) or plain folders.
move_map.tsv: old_path, new_path, reason (a path ending in / is a folder moved whole). prune.tsv: path, reason, kind,
condition (rows whose condition is not "unconditional" are applied only with --prune-conditional).
edits.tsv: file (NEW path), line (1-based, in the OLD file), col (0-based character offset in that line at the
moment of the substitution; rows of one line are applied in file order), old_text, new_text: one row per substitution.
Exit 0 and last line "check_content_kept: OK (...)" when every check holds; exit 1 with the reasons otherwise.

0.9.0 (DOCS, the copy in scripts/tools/restructure_0_9_0/): a prune.tsv path may be written `sha256:<hex>`, meaning the
one OLD file with those bytes (used for a removed file whose name holds a person's name).
"""
import argparse
import collections
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile


def tree_files(root):
    try:
        out = subprocess.run(['git', '-C', root, 'ls-files', '-z'], capture_output=True, check=True).stdout
        fs = [f for f in out.decode('utf-8').split('\0') if f]
        if fs:
            return fs
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    fs = []
    for d, sub, names in os.walk(root):
        sub[:] = [s for s in sub if s != '.git']
        for n in names:
            fs.append(os.path.relpath(os.path.join(d, n), root).replace(os.sep, '/'))
    return fs


def sha(root, rel):
    with open(os.path.join(root, rel), 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def read_tsv(path, ncol):
    rows = []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        a = line.split('\t')
        if a[0] in ('old_path', 'path', 'file'):
            continue
        rows.append(a + [''] * (ncol - len(a)))
    return rows


def plan(old_files, map_rows, prune_rows, conditional):
    """-> (destination of each kept OLD file, set of pruned OLD files, prune kinds)"""
    pruned, kinds = set(), {}
    for p, reason, kind, cond in (r[:4] for r in prune_rows):
        if cond in ('', 'unconditional') or conditional:
            pruned.add(p)
            kinds[p] = kind
    dest = {}
    for f in old_files:
        if f in pruned:
            continue
        g = f
        for old, new in ((r[0], r[1]) for r in map_rows):
            if old.endswith('/') and f.startswith(old):
                g = new + f[len(old):]
                break
            if f == old:
                g = new
                break
        dest[f] = g
    return dest, pruned, kinds


def unesc(s):
    """RS extension (0.9.0 executor): fields of the edit log may escape backslash, tab, newline and carriage return
    as \\\\, \\t, \\n, \\r, so that a row can insert whole lines (new_text containing a newline)."""
    out, i = [], 0
    while i < len(s):
        if s[i] == '\\' and i + 1 < len(s):
            out.append({'\\': '\\', 't': '\t', 'n': '\n', 'r': '\r'}.get(s[i + 1], s[i:i + 2]))
            i += 2
            continue
        out.append(s[i])
        i += 1
    return ''.join(out)


def apply_edits(data, rows):
    """rows: (line, col, old_text, new_text), escaped. col 'D' (RS extension): delete the whole OLD line, which must
    equal old_text."""
    try:
        lines = data.decode('utf-8').split('\n')
    except UnicodeDecodeError:
        return None
    dead = set()
    for line_no, col, old_t, new_t in rows:
        old_t, new_t = unesc(old_t), unesc(new_t)
        i = int(line_no) - 1
        if i < 0 or i >= len(lines) or i in dead:
            return None
        if col == 'D':
            if lines[i] != old_t or new_t:
                return None
            dead.add(i)
            continue
        c = int(col)
        if lines[i][c:c + len(old_t)] != old_t:
            return None
        lines[i] = lines[i][:c] + new_t + lines[i][c + len(old_t):]
    return '\n'.join(l for k, l in enumerate(lines) if k not in dead).encode('utf-8')


def check(a):
    problems = []
    old_files = [f for f in tree_files(a.old) if f != 'MANIFEST.sha256']
    new_files = set(f for f in tree_files(a.new) if f != 'MANIFEST.sha256')
    old_sha = {f: sha(a.old, f) for f in old_files}
    by_sha = collections.defaultdict(list)
    for f, s in old_sha.items():
        by_sha[s].append(f)
    prune_rows = []
    for r in read_tsv(a.prune, 4):
        if r[0].startswith('sha256:'):          # DOCS, 0.9.0: a pruned file named by its bytes
            hits = by_sha.get(r[0][len('sha256:'):], [])
            if len(hits) != 1:
                problems.append('prune.tsv: %s matches %d OLD files, not 1' % (r[0], len(hits)))
                continue
            r = [hits[0]] + r[1:]
        prune_rows.append(r)
    dest, pruned, kinds = plan(old_files, read_tsv(a.map, 3), prune_rows, a.prune_conditional)
    edits = collections.defaultdict(list)
    if a.edits:
        for f, line_no, col, old_t, new_t in (r[:5] for r in read_tsv(a.edits, 5)):
            edits[f].append((line_no, col, old_t, new_t))
    added = set()
    if a.added:
        added = {l.strip() for l in open(a.added, encoding='utf-8') if l.strip() and not l.startswith('#')}
    frozen = set()
    if a.frozen:
        frozen = {l.strip() for l in open(a.frozen, encoding='utf-8') if l.strip() and not l.startswith('#')}
    seen_new = set()
    n_same = n_edit = 0
    for f, g in sorted(dest.items()):
        if g not in new_files:
            problems.append('missing in NEW: %s (from %s)' % (g, f))
            continue
        seen_new.add(g)
        s_new = sha(a.new, g)
        if s_new == old_sha[f]:
            n_same += 1
            continue
        if f in frozen or g in frozen:
            problems.append('pinned file changed: %s (from %s)' % (g, f))
            continue
        if g not in edits:
            problems.append('changed without an edit-log entry: %s (from %s)' % (g, f))
            continue
        want = apply_edits(open(os.path.join(a.old, f), 'rb').read(), edits[g])
        if want is None or want != open(os.path.join(a.new, g), 'rb').read():
            problems.append('changes beyond the edit log: %s (from %s)' % (g, f))
            continue
        n_edit += 1
    extra = sorted(new_files - seen_new - added)
    for g in extra:
        problems.append('in NEW but neither kept, moved nor listed as added: ' + g)
    for g in sorted(added - new_files):
        problems.append('listed as added but absent: ' + g)
    new_hashes = collections.Counter(sha(a.new, g) for g in new_files)
    deliberate = []
    for p in sorted(pruned):
        if p not in old_sha:
            problems.append('prune.tsv names a file that OLD does not have: ' + p)
            continue
        if kinds[p].startswith('exact duplicate'):
            if new_hashes[old_sha[p]] == 0:
                problems.append('content lost: %s (sha256 %s) has no copy left in NEW' % (p, old_sha[p]))
        else:
            deliberate.append((p, old_sha[p]))
    # the multiset: OLD = NEW(kept, edited files counted by their OLD bytes) + pruned
    m_old = collections.Counter(old_sha.values())
    m_new = collections.Counter(old_sha[f] for f, g in dest.items() if g in seen_new)
    m_pruned = collections.Counter(old_sha[p] for p in pruned if p in old_sha)
    if m_old != m_new + m_pruned:
        diff = (m_old - (m_new + m_pruned)) + ((m_new + m_pruned) - m_old)
        problems.append('content multiset differs (%d hashes): %s' % (sum(diff.values()), ', '.join(list(diff)[:5])))
    if problems:
        for p in problems[:200]:
            print('FAIL', p)
        print('check_content_kept: FAILED (%d problems)' % len(problems))
        return 1
    for p, s in deliberate:
        print('deleted on purpose: %s %s' % (s, p))
    print('check_content_kept: OK (%d OLD files: %d byte-identical at their new or old path, %d edited exactly as logged, '
          '%d pruned (%d deleted on purpose, the rest exact duplicates with a kept copy); %d files added; multiset equal)'
          % (len(old_files), n_same, n_edit, len(pruned), len(deliberate), len(added)))
    return 0


def selftest():
    tmp = tempfile.mkdtemp(prefix='cck_')
    try:
        old, new = os.path.join(tmp, 'old'), os.path.join(tmp, 'new')
        files = {'a/x.txt': 'x\n', 'a/y.py': "P = 'a/x.txt'\n", 'b/z.txt': 'z\n', 'b/dup.txt': 'x\n', 'e.err': '',
                 'b/r.md': 'one\ntwo\nthree\n'}
        for root in (old,):
            for f, t in files.items():
                os.makedirs(os.path.dirname(os.path.join(root, f)) or root, exist_ok=True)
                open(os.path.join(root, f), 'w').write(t)
        mp = os.path.join(tmp, 'map.tsv')
        open(mp, 'w').write('old_path\tnew_path\treason\na/\tt/a2/\ttest\n')
        pr = os.path.join(tmp, 'prune.tsv')
        open(pr, 'w').write('path\treason\tkind\tcondition\nb/dup.txt\tcopy\texact duplicate (kept: a/x.txt)\tunconditional\ne.err\tempty\tempty\tunconditional\n')
        ed = os.path.join(tmp, 'edits.tsv')
        open(ed, 'w').write("file\tline\tcol\told_text\tnew_text\nt/a2/y.py\t1\t5\ta/x.txt\tt/a2/x.txt\n"
                            "b/r.md\t1\t3\t\t\\ninserted\\tline\nb/r.md\t2\tD\ttwo\t\n")

        def build(mut=None):
            if os.path.exists(new):
                shutil.rmtree(new)
            want = {'t/a2/x.txt': 'x\n', 't/a2/y.py': "P = 't/a2/x.txt'\n", 'b/z.txt': 'z\n',
                    'b/r.md': 'one\ninserted\tline\nthree\n'}
            if mut:
                mut(want)
            for f, t in want.items():
                os.makedirs(os.path.dirname(os.path.join(new, f)), exist_ok=True)
                open(os.path.join(new, f), 'w').write(t)

        def run(**kw):
            ns = argparse.Namespace(old=old, new=new, map=mp, prune=pr, edits=ed, added=None, frozen=None,
                                    prune_conditional=False)
            for k, v in kw.items():
                setattr(ns, k, v)
            import io
            import contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = check(ns)
            return rc
        build()
        ok = run() == 0
        cases = [
            ('a moved file is missing', lambda w: w.pop('t/a2/x.txt')),
            ('a byte changed in a moved file', lambda w: w.__setitem__('b/z.txt', 'Z\n')),
            ('an edit beyond the log', lambda w: w.__setitem__('t/a2/y.py', "P = 't/a2/x.txt'  # extra\n")),
            ('an unlisted new file', lambda w: w.__setitem__('t/new.txt', 'n\n')),
            ('the kept copy of a pruned duplicate is gone (content lost)', lambda w: (w.pop('t/a2/x.txt'), w.__setitem__('t/a2/x2.txt', 'y\n'))),
            ('a logged deletion that did not happen (RS extension)', lambda w: w.__setitem__('b/r.md', 'one\ninserted\tline\ntwo\nthree\n')),
            ('an inserted line beyond the log (RS extension)', lambda w: w.__setitem__('b/r.md', 'one\ninserted\tline\nthree\nfour\n')),
        ]
        refused = 0
        for name, mut in cases:
            build(mut)
            r = run()
            print('negative control (%s): %s' % (name, 'refused' if r == 1 else 'NOT REFUSED'))
            refused += (r == 1)
        build()
        print('positive control: %s' % ('accepted' if ok else 'NOT ACCEPTED'))
        good = ok and refused == len(cases)
        print('check_content_kept --selftest: %s (%d of %d negative controls refused)' % ('OK' if good else 'FAILED', refused, len(cases)))
        return 0 if good else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--old')
    p.add_argument('--new')
    p.add_argument('--map')
    p.add_argument('--prune')
    p.add_argument('--edits')
    p.add_argument('--added')
    p.add_argument('--frozen')
    p.add_argument('--prune-conditional', action='store_true')
    p.add_argument('--selftest', action='store_true')
    a = p.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if not (a.old and a.new and a.map and a.prune):
        p.error('--old, --new, --map and --prune are required')
    sys.exit(check(a))
