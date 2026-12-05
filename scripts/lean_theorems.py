#!/usr/bin/env python3
"""Written by an AI model (INDEX, run 25), not read by a person.

List every theorem and lemma declared in the Lean sources, with file:line and the
first line of its docstring, as a Markdown table (generated; do not edit the output by hand).

Usage (from the repository root):
    python3 scripts/lean_theorems.py                       # writes docs/LEAN_THEOREMS.md
    python3 scripts/lean_theorems.py --root lean_rank/LeanRank     # writes docs/LEAN_THEOREMS_RANK.md
    python3 scripts/lean_theorems.py --check               # exit 1 if docs/LEAN_THEOREMS.md is stale
    python3 scripts/lean_theorems.py --selftest            # controls of the parser

Plain Python 3, no dependencies. The parser is textual: it tracks `namespace`/`section`/`end`,
skips comments, and qualifies each name by the open namespaces (a leading `_root_.` is dropped;
`private` declarations are listed with the flag `private`). Declarations produced by macros or
by `theorem` inside a `where` block of another declaration are not listed; `scripts/audit_output.txt`
(the axiom audit) is the kernel's list of the main library's public theorems, and `--audit`
compares the two.
"""
import argparse
import os
import re
import sys

DECL_RE = re.compile(
    r'^(?P<indent>\s*)(?P<attrs>(?:@\[[^\]]*\]\s*)*)'
    r'(?P<mods>(?:(?:private|protected|noncomputable|nonrec|unsafe|partial)\s+)*)'
    r'(?P<kw>theorem|lemma)\s+(?P<name>[^\s:({\[⦃]+)')
NS_RE = re.compile(r'^\s*namespace\s+(\S+)')
SEC_RE = re.compile(r'^\s*(?:noncomputable\s+)?section(?:\s+(\S+))?\s*$')
END_RE = re.compile(r'^\s*end(?:\s+(\S+))?\s*$')


def strip_line_comment(s):
    # remove a `--` comment that is not inside a string literal (good enough for declarations)
    i = s.find('--')
    return s if i < 0 else s[:i]


def parse_file(path, relpath):
    """Return a list of dicts: name, kind, line, doc, private."""
    out = []
    try:
        lines = open(path, encoding='utf-8').read().split('\n')
    except UnicodeDecodeError:
        lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
    scopes = []            # stack of ('ns', [parts]) or ('sec', name)
    pending_doc = None     # docstring text waiting for its declaration
    in_block = 0           # depth of /- ... -/ comment (non-doc)
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        # ---- block comments and docstrings ----
        if in_block:
            in_block += line.count('/-') - line.count('-/')
            if in_block < 0:
                in_block = 0
            i += 1
            continue
        if stripped.startswith('/--') or stripped.startswith('/-!'):
            is_doc = stripped.startswith('/--')
            buf = [stripped[3:]]
            j = i
            depth = stripped.count('/-') - stripped.count('-/')
            while depth > 0 and j + 1 < n:
                j += 1
                buf.append(lines[j])
                depth += lines[j].count('/-') - lines[j].count('-/')
            text = '\n'.join(buf)
            k = text.rfind('-/')
            if k >= 0:
                text = text[:k]
            rest_after = lines[j][lines[j].rfind('-/') + 2:] if '-/' in lines[j] else ''
            if is_doc:
                pending_doc = text
            else:
                pending_doc = None
            i = j + 1
            # a declaration may follow the docstring on the same line
            if rest_after.strip():
                lines.insert(i, rest_after)
                n += 1
            continue
        if stripped.startswith('/-'):
            depth = stripped.count('/-') - stripped.count('-/')
            if depth > 0:
                in_block = depth
            i += 1
            continue
        code = strip_line_comment(line)
        cs = code.strip()
        if not cs:
            i += 1
            continue
        m = NS_RE.match(code)
        if m:
            scopes.append(('ns', m.group(1).split('.')))
            pending_doc = None
            i += 1
            continue
        m = SEC_RE.match(code)
        if m:
            scopes.append(('sec', m.group(1) or ''))
            pending_doc = None
            i += 1
            continue
        m = END_RE.match(code)
        if m and cs.startswith('end'):
            if scopes:
                scopes.pop()
            pending_doc = None
            i += 1
            continue
        # `open Foo in` on its own line before a declaration: keep the doc
        if re.match(r'^\s*open\s.*\sin\s*$', code) or re.match(r'^\s*@\[[^\]]*\]\s*$', code) \
                or re.match(r'^\s*set_option\s.*\sin\s*$', code):
            i += 1
            continue
        m = DECL_RE.match(code)
        if m and len(m.group('indent')) <= 2:
            name = m.group('name')
            mods = m.group('mods') or ''
            ns = []
            for kind, val in scopes:
                if kind == 'ns':
                    ns.extend(val)
            if name.startswith('_root_.'):
                full = name[len('_root_.'):]
            else:
                full = '.'.join(ns + [name]) if ns else name
            doc = ''
            if pending_doc:
                for dl in pending_doc.split('\n'):
                    if dl.strip():
                        doc = dl.strip()
                        break
            out.append({'name': full, 'kind': m.group('kw'), 'file': relpath, 'line': i + 1,
                        'doc': doc, 'private': 'private' in mods.split()})
            pending_doc = None
            i += 1
            continue
        # any other code line ends the docstring's reach (e.g. a def)
        if not cs.startswith('@['):
            pending_doc = None
        i += 1
    return out


def collect(root, base):
    rows = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for fn in sorted(filenames):
            if fn.endswith('.lean'):
                p = os.path.join(dirpath, fn)
                rows.extend(parse_file(p, os.path.relpath(p, base)))
    return rows


def md_escape(s):
    return s.replace('|', '\\|')


def render(rows, root, extra_files):
    rows = sorted(rows, key=lambda r: (r['name'], r['file'], r['line']))
    files = sorted({r['file'] for r in rows})
    lines = []
    lines.append('Written by an AI model (INDEX), not read by a person. Generated by `scripts/lean_theorems.py`; '
                 'do not edit by hand.')
    lines.append('')
    lines.append(f'# Lean theorems in `{root}/`')
    lines.append('')
    lines.append(f'{len(rows)} declarations (`theorem` or `lemma`) in {len(files)} files'
                 + (f' (plus {extra_files})' if extra_files else '') + ', sorted by name. '
                 'Regenerate with `python3 scripts/lean_theorems.py` (see `--help`). '
                 'Names are qualified by the enclosing namespaces as the parser reads them; '
                 '"private" marks a `private` declaration (its kernel name is mangled). '
                 'Doc: the first line of the `/-- … -/` docstring, if any. '
                 'Search: `python3 scripts/find_result.py "<terms>"`.')
    lines.append('')
    lines.append('| name | kind | where | doc (first line) |')
    lines.append('|---|---|---|---|')
    for r in rows:
        nm = r['name'] + (' (private)' if r['private'] else '')
        lines.append(f"| `{md_escape(nm)}` | {r['kind']} | `{r['file']}:{r['line']}` | {md_escape(r['doc'])} |")
    lines.append('')
    return '\n'.join(lines)


SELFTEST = '''namespace A
/-- First line.
second line -/
theorem foo : True := trivial
namespace B
@[simp] lemma bar : True := trivial
/-- doc of baz -/
@[simp]
private theorem baz : True := trivial
end B
/- a comment with theorem fake : False -/
-- theorem fake2 : False
def notATheorem := 1
theorem _root_.qux : True := trivial
end A
theorem top (h : True) : True := h
/-- d -/ theorem sameLine : True := trivial
'''


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'T.lean')
        open(p, 'w').write(SELFTEST)
        rows = parse_file(p, 'T.lean')
    got = {(r['name'], r['doc'], r['private']) for r in rows}
    want = {('A.foo', 'First line.', False), ('A.B.bar', '', False),
            ('A.B.baz', 'doc of baz', True), ('qux', '', False), ('top', '', False),
            ('sameLine', 'd', False)}
    ok = got == want
    # negative control: the fakes in comments must not appear
    bad = [r for r in rows if 'fake' in r['name']]
    print('selftest positive:', 'OK' if ok else f'FAIL got {sorted(got)}')
    print('selftest negative (names in comments not listed):', 'OK' if not bad else f'FAIL {bad}')
    return ok and not bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default='MagicSquareOfSquares')
    ap.add_argument('--top', default=None, help='an extra top-level file (default: <root>.lean if it exists)')
    ap.add_argument('--out', default=None)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--audit', default=None, help='compare with an audit output (one kernel name per line)')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(0 if selftest() else 1)
    base = os.getcwd()
    rows = collect(a.root, base)
    extra = ''
    top = a.top or (a.root.rstrip('/') + '.lean')
    if os.path.isfile(top):
        rows.extend(parse_file(top, os.path.relpath(top, base)))
        extra = f'`{top}`'
    defaults = {'MagicSquareOfSquares': 'docs/LEAN_THEOREMS.md', 'lean_rank/LeanRank': 'docs/LEAN_THEOREMS_RANK.md'}
    out = a.out or defaults.get(a.root.rstrip('/'),
                                'docs/LEAN_THEOREMS_' + os.path.basename(a.root.rstrip('/')).upper() + '.md')
    text = render(rows, a.root.rstrip('/'), extra)
    if a.audit:
        kernel = set()
        for l in open(a.audit, encoding='utf-8'):
            l = l.strip()
            if l and ' ' not in l and not l.startswith('axioms') and not l.startswith('AUDIT'):
                kernel.add(l)
        mine = {r['name'] for r in rows if not r['private']}
        print(f'parser: {len(mine)} public names; audit: {len(kernel)} names')
        print(f'in audit, not found by the parser: {len(kernel - mine)}')
        for x in sorted(kernel - mine)[:40]:
            print('   ', x)
        print(f'found by the parser, not in audit: {len(mine - kernel)}')
        for x in sorted(mine - kernel)[:40]:
            print('   ', x)
        return
    if a.check:
        cur = open(out, encoding='utf-8').read() if os.path.exists(out) else ''
        if cur != text:
            print(f'{out} is stale: rerun scripts/lean_theorems.py'); sys.exit(1)
        print(f'{out} up to date ({len(rows)} declarations)'); return
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    open(out, 'w', encoding='utf-8').write(text)
    print(f'wrote {out}: {len(rows)} declarations')


if __name__ == '__main__':
    main()
