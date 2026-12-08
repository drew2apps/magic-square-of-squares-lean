# Written with Claude (an AI model), R092: rebase the relative Markdown links of the files moved by restructure.py.
# Release 0.9.2 (R092): kept as run, except that the machine paths are now arguments (sys.argv); a record, see README.md.
import os, re, sys
ROOT = sys.argv[1]   # the repository
tab = {}
for line in open(os.path.join(ROOT, 'history/MOVED_IN_0.9.2.tsv'), encoding='utf-8'):
    if line.startswith('#') or line.startswith('old_path'): continue
    o, n, w = line.rstrip('\n').split('\t'); tab[o] = n
rev = {n: o for o, n in tab.items() if True}
LINK = re.compile(r'(\]\()([^)\s]+)(\))')
changed = 0; unresolved = []
for new, old in sorted(rev.items()):
    if not new.endswith('.md'): continue
    p = os.path.join(ROOT, new); t = open(p, encoding='utf-8').read()
    def fix(m):
        global changed
        tgt = m.group(2)
        if re.match(r'^[a-z][a-z0-9+.-]*:', tgt) or tgt.startswith('#'): return m.group(0)
        path, _, frag = tgt.partition('#')
        if not path: return m.group(0)
        oldt = os.path.normpath(os.path.join(os.path.dirname(old), path)).replace(os.sep, '/')
        cand = None
        if oldt in tab: cand = tab[oldt]
        elif os.path.exists(os.path.join(ROOT, oldt)) and not oldt.startswith('experiments/exceptional_locus/surface_w'): cand = oldt
        else:
            pre = [(o, n) for o, n in tab.items() if o.startswith(oldt.rstrip('/') + '/')]
            if pre:  # a folder: where most of its files went
                o, n = pre[0]; cand = n[:len(n) - (len(o) - len(oldt.rstrip('/')))]
        if cand is None or not os.path.exists(os.path.join(ROOT, cand)):
            unresolved.append(f'{new}: {tgt}'); return m.group(0)
        r = os.path.relpath(os.path.join(ROOT, cand), os.path.dirname(p)).replace(os.sep, '/')
        if path.endswith('/') and not r.endswith('/'): r += '/'
        out = r + ('#' + frag if frag else '')
        if out != tgt: changed += 1
        return m.group(1) + out + m.group(3)
    t2 = LINK.sub(fix, t)
    if t2 != t: open(p, 'w', encoding='utf-8').write(t2)
print('links rebased:', changed); print('unresolved:', len(unresolved)); print('\n'.join(unresolved[:30]))
