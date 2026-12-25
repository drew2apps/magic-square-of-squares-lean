# Written with Claude (an AI model), 24 December 2026 (UTC), by the integrator of INT095 (release 0.9.3). Not read by a person.
"""Compare a regenerated log with its committed version when the log prints floating-point quantities whose last
digits depend on the platform (the PARI build, the C library).

The working file PATH is compared with `git show HEAD:PATH`. Outside numbers written in scientific notation
(1.2e-15, 7.8e-04) the two texts must be identical. Each number in scientific notation must be the same string as
the committed one, or both must be below 1e-12 in absolute value (rounding noise of a difference of two evaluations),
or the two must differ by at most 2 per cent (a two-digit rounding). Anything else is refused.

First use: `experiments/exceptional_locus/surface_w/degenerate_sym/logs/check_sr.log`, whose line (a) is the largest
difference between a theta formula and PARI's value: 2.44e-15 on the machine that wrote the log, 2.66e-15 on
GitHub's runner (run 51677208204, 24 December 2026).

usage (from the repository root): python3 -I -B scripts/checks/compare_float_log.py PATH [PATH ...]
                                  python3 -I -B scripts/checks/compare_float_log.py --selftest
Exit 0 and a last line `compare_float_log: OK (...)`; exit 1 and `compare_float_log: REFUSED ...` otherwise.
"""
import re
import subprocess
import sys

SCI = re.compile(r'[0-9]+(?:\.[0-9]+)?[eE][-+][0-9]+')
NOISE = 1e-12
REL = 0.02


def compare(new, old):
    """Return a list of complaints (empty when `new` is `old` up to the allowed differences)."""
    out = []
    ln, lo = new.split('\n'), old.split('\n')
    if len(ln) != len(lo):
        return ['%d lines against %d' % (len(ln), len(lo))]
    noisy = 0
    for k, (a, b) in enumerate(zip(ln, lo), 1):
        if SCI.sub('#', a) != SCI.sub('#', b):
            out.append('line %d: the text differs outside numbers in scientific notation' % k)
            continue
        for x, y in zip(SCI.findall(a), SCI.findall(b)):
            if x == y:
                continue
            fx, fy = float(x), float(y)
            if max(abs(fx), abs(fy)) < NOISE:
                noisy += 1
            elif abs(fx - fy) <= REL * abs(fy):
                noisy += 1
            else:
                out.append('line %d: %s against the committed %s' % (k, x, y))
    return out, noisy


def selftest():
    old = '(a) max diff: 2.4424906541753444e-15\n(c) max f=2.0831 <= 2.1203 ; err <= 8.9e-16 ; rel err 7.8e-04\n'
    cases = [
        (old, True),
        (old.replace('2.4424906541753444e-15', '2.6645352591003757e-15'), True),    # rounding noise
        (old.replace('7.8e-04', '7.9e-04'), True),                                   # a two-digit rounding
        (old.replace('7.8e-04', '9.8e-04'), False),                                  # a real change
        (old.replace('2.4424906541753444e-15', '2.4e-11'), False),                   # no longer noise
        (old.replace('2.0831', '2.0832'), False),                                    # a decimal number changed
        (old.replace('max f', 'min f'), False),                                      # the text changed
        (old + 'one more line\n', False),
    ]
    for k, (new, want) in enumerate(cases, 1):
        r = compare(new, old)
        ok = isinstance(r, tuple) and not r[0]
        if ok != want:
            print('compare_float_log: selftest case %d FAILED' % k)
            return 1
    print('compare_float_log: selftest OK (%d cases: 3 accepted, 5 refused)' % len(cases))
    return 0


def main(argv):
    if argv == ['--selftest']:
        return selftest()
    if not argv or any(a.startswith('-') for a in argv):
        print(__doc__)
        return 1
    total = 0
    for path in argv:
        new = open(path, encoding='utf-8').read()
        p = subprocess.run(['git', 'show', 'HEAD:' + path], capture_output=True)
        if p.returncode != 0:
            print('compare_float_log: REFUSED %s: not in HEAD' % path)
            return 1
        r = compare(new, p.stdout.decode('utf-8'))
        bad = r if isinstance(r, list) else r[0]
        if bad:
            print('compare_float_log: REFUSED %s: %s' % (path, '; '.join(bad[:5])))
            return 1
        total += r[1]
    print('compare_float_log: OK (%d file(s); %d number(s) differ within the allowed noise)' % (len(argv), total))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
