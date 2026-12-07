#!/usr/bin/env python3
"""Written with Claude (an AI model), POL, 7 December 2026 (UTC). C9 of POLISH_PLAN (§9.1): in live, unpinned,
uncited Markdown files outside reviews/ (and outside history/, CHANGES.md and papers/, which are records), the
header line "Written by an AI model (X), not read by a person." becomes "Written with Claude (an AI model) for this
project (agent X)." Only a line that starts with that sentence is changed (after Markdown emphasis); status sentences
inside the text ("a proof by hand, not read by a person", tier statements) say what was checked and stay. Programs,
Lean, outputs, records, pinned and cited files keep theirs. Writes an edit log (file, line, old, new).
Usage: python3 -I -B c9_authorship.py REPO LOG.tsv [--apply]"""
import os, re, subprocess, sys
R, LOG = sys.argv[1], sys.argv[2]
APPLY = '--apply' in sys.argv
def git(*a): return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True, check=True).stdout
files = [f for f in git('ls-files').split('\n') if f]
cited = set(l.split('\t')[0] for l in open(os.path.join(R, 'papers/CITED_FILES.tsv'), encoding='utf-8')
            if l.strip() and not l.startswith('#')) | {'docs/COMPLETE.md', 'MagicSquareOfSquares/CoverDescentTable.lean'}
LINE = re.compile(r'^([0-9a-f]{64}) [ *]?(.+)$')
pinned = set()
for l in files:
    b = os.path.basename(l)
    if l != 'MANIFEST.sha256' and (b == 'SHA256SUMS' or b.startswith('SHA256SUMS.') or b.endswith('.sha256') or b == 'MANIFEST.txt'):
        for line in open(os.path.join(R, l), errors='replace'):
            m = LINE.match(line.strip())
            if m:
                pinned.add(os.path.normpath(os.path.join(os.path.dirname(l), m.group(2).strip())).replace(os.sep, '/'))
# files whose SHA-256 is quoted in another file
import hashlib
sha = {f: hashlib.sha256(open(os.path.join(R, f), 'rb').read()).hexdigest() for f in files if f.endswith('.md')}
quoted = set()
H = re.compile(r'[0-9a-f]{64}')
allhex = set()
for f in files:
    if f == 'MANIFEST.sha256' or f.endswith(('.npy', '.gz', '.xz', '.pkl', '.pdf', '.zip', '.olean')):
        continue
    try:
        allhex |= set(H.findall(open(os.path.join(R, f), encoding='utf-8').read()))
    except Exception:
        pass
for f, h in sha.items():
    if h in allhex:
        quoted.add(f)
PAT = re.compile(r'^([*_> ]{0,3})Written by an AI model \((.+?)\), not read by a person\.')


def who(x):
    x = re.sub(r'^Claude, ', '', x)
    return x if re.match(r'(build agent|the |agents? |Claude)', x) else 'agent ' + x
edits, skipped = [], {'record': 0, 'pinned': 0, 'quoted': 0, 'cited': 0}
for f in files:
    if not f.endswith('.md'):
        continue
    t = open(os.path.join(R, f), encoding='utf-8').read()
    if 'Written by an AI model (' not in t:
        continue
    if f.startswith(('reviews/', 'history/', 'papers/')) or f == 'CHANGES.md':
        skipped['record'] += 1; continue
    if f in cited:
        skipped['cited'] += 1; continue
    if f in pinned:
        skipped['pinned'] += 1; continue
    if f in quoted:
        skipped['quoted'] += 1; continue
    lines = t.split('\n'); ch = False; fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith('```'):
            fence = not fence
        if fence:
            continue
        m = PAT.match(line)
        if m and m.group(2).count('(') == m.group(2).count(')'):
            new = PAT.sub(lambda mm: f'{mm.group(1)}Written with Claude (an AI model) for this project ({who(mm.group(2))}).', line, count=1)
            edits.append((f, i + 1, line, new)); lines[i] = new; ch = True
    if ch and APPLY:
        open(os.path.join(R, f), 'w', encoding='utf-8').write('\n'.join(lines))
with open(LOG, 'w', encoding='utf-8') as fh:
    fh.write('# Written with Claude (an AI model), POL, release 0.9.1: the edit log of the authorship lines (C9).\nfile\tline\told\tnew\n')
    for e in edits:
        fh.write('\t'.join(map(str, e)) + '\n')
print('edited lines:', len(edits), 'in files:', len({e[0] for e in edits}), 'skipped files with the phrase:', skipped)
