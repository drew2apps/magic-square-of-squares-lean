#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (DOCS, release 0.9.0).

The pins check: every Python package that CI installs has its version in requirements.txt, and nowhere else.

  1. requirements.txt pins each package exactly once (`name==version`).
  2. Every `pip install` line of .github/workflows/*.yml installs with `-c "$GITHUB_WORKSPACE/requirements.txt"` (the
     file as constraints), names no version itself (no `==`), and names only packages that requirements.txt pins
     (or `-r` files whose packages it pins).
  3. scripts/census/g1_full/requirements.txt (the job four-points' list) pins the same versions as requirements.txt.

Plain Python 3, no packages.  Usage (from the repository root):
    python3 -I -B scripts/checks/check_pins.py              exit 0 and 'check_pins: OK (...)' if all hold
    python3 -I -B scripts/checks/check_pins.py --selftest   planted faults, each of which must be refused
"""
import glob, os, re, shlex, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REQ = 'requirements.txt'
SUB = 'scripts/census/g1_full/requirements.txt'
PIN = re.compile(r'^([A-Za-z0-9_.\-]+)==([A-Za-z0-9_.\-]+)$')


def norm(name):
    return re.sub(r'[-_.]+', '-', name).lower()


def read_pins(text, where, errors):
    pins = {}
    for i, line in enumerate(text.split('\n'), 1):
        line = line.split('#', 1)[0].strip()
        if not line:
            continue
        m = PIN.match(line)
        if not m:
            errors.append(f'{where}:{i}: not of the form name==version: {line!r}')
            continue
        k = norm(m.group(1))
        if k in pins:
            errors.append(f'{where}:{i}: {m.group(1)} pinned twice')
        pins[k] = m.group(2)
    return pins


def pip_lines(text):
    """(line number, the pip install command) for each `pip install` in a workflow file (comments dropped; a line
    ending in a backslash is joined with the next, so that no package hides on a continuation line; a `pip install`
    split over the lines of a folded YAML block (`>-`) is not joined: do not write one)."""
    out = []
    lines = text.split('\n')
    for i, line in enumerate(lines, 1):
        code = line.split(' #', 1)[0]
        if code.lstrip().startswith('#'):
            continue
        j = i
        while code.rstrip().endswith('\\') and j < len(lines):
            code = code.rstrip()[:-1] + ' ' + lines[j].split(' #', 1)[0]
            j += 1
        for m in re.finditer(r'pip3? install([^&;|]*)', code):
            out.append((i, m.group(1)))
    return out


def check(req_text, sub_text, workflows):
    errors = []
    pins = read_pins(req_text, REQ, errors)
    sub = read_pins(sub_text, SUB, errors)
    for k, v in sub.items():
        if pins.get(k) != v:
            errors.append(f'{SUB}: {k}=={v} differs from {REQ} ({pins.get(k)})')
    n = 0
    for wf, text in workflows:
        for i, args in pip_lines(text):
            n += 1
            toks = shlex.split(args.replace('"', ''))
            if '-c' not in toks or toks[toks.index('-c') + 1] not in ('$GITHUB_WORKSPACE/' + REQ, REQ):
                errors.append(f'{wf}:{i}: pip install without -c "$GITHUB_WORKSPACE/{REQ}"')
            skip = False
            for t in toks:
                if skip:
                    skip = False
                    continue
                if t == '-r' and toks[toks.index(t) + 1] != SUB:
                    errors.append(f'{wf}:{i}: -r {toks[toks.index(t) + 1]}: only {SUB} is checked against {REQ}')
                if t in ('-c', '-r'):
                    skip = True
                    continue
                if t.startswith('-'):
                    continue
                if '==' in t or '>=' in t or '<' in t:
                    errors.append(f'{wf}:{i}: a version outside {REQ}: {t}')
                elif norm(t) not in pins:
                    errors.append(f'{wf}:{i}: {t} is not pinned in {REQ}')
    return errors, len(pins), n


def selftest(req, sub, workflows):
    good = check(req, sub, workflows)[0]
    if good:
        print('selftest: the repository itself fails, so the controls mean nothing'); return False
    wf0 = [('ci.yml', '      run: pip install -q -c "$GITHUB_WORKSPACE/requirements.txt" sympy\n')]
    planted = [
        ('a version in a workflow', req, sub, [('ci.yml', '      run: pip install -q -c "$GITHUB_WORKSPACE/requirements.txt" sympy==1.13.0\n')]),
        ('no constraints file', req, sub, [('ci.yml', '      run: pip install -q sympy\n')]),
        ('a package not pinned', req, sub, [('ci.yml', '      run: pip install -q -c "$GITHUB_WORKSPACE/requirements.txt" mpmath\n')]),
        ('the sub-list disagrees', req, sub.replace('cypari2==2.2.9', 'cypari2==2.2.8'), wf0),
        ('a pin twice', req + '\nsympy==1.14.0\n', sub, wf0),
        ('a bare name in requirements.txt', req + '\nmpmath\n', sub, wf0),
    ]
    ok = True
    for name, r, s, w in planted:
        refused = bool(check(r, s, w)[0])
        ok &= refused
        print(f'selftest {name}: {"refused" if refused else "ACCEPTED (bad)"}')
    print('selftest:', 'OK' if ok else 'FAIL')
    return ok


def main():
    req = open(os.path.join(ROOT, REQ), encoding='utf-8').read()
    sub = open(os.path.join(ROOT, SUB), encoding='utf-8').read()
    wfs = [(os.path.relpath(p, ROOT), open(p, encoding='utf-8').read())
           for p in sorted(glob.glob(os.path.join(ROOT, '.github', 'workflows', '*.yml')))]
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest(req, sub, wfs) else 1)
    errors, npins, nlines = check(req, sub, wfs)
    for e in errors:
        print('check_pins:', e)
    if errors:
        print(f'check_pins: FAIL ({len(errors)} problems)'); sys.exit(1)
    print(f'check_pins: OK ({npins} packages pinned in {REQ}; {nlines} pip install lines in {len(wfs)} workflows use it)')


if __name__ == '__main__':
    main()
