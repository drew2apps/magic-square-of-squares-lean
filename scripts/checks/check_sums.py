#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (hygiene review of the 0.9.0 candidate).

The folder checksum lists: every `SHA256SUMS`, `SHA256SUMS.*`, `*.sha256` and `MANIFEST.txt` inside the tree (not the
root `MANIFEST.sha256`, which `verify_manifest.py` checks) is read, and every line `<sha256>  <path>` is checked:

  1. A path that exists, relative to the list's folder (or to the folder named in BASE below), has that SHA-256.
  2. A path that does not exist is accepted only in the lists of EXTERNAL, each with the reason it names files that
     are not in the tree (regenerated inputs, or the contents of an archive that another check reads).
  3. The two special lines of the G1E `MANIFEST.txt` are checked too: the tensor file, named by the path of the
     machine G1E ran on, against the repository's copy, and the concatenation of `gen_spec/*.json` (544 files, sorted
     by name).

Rule 6 of CONTRIBUTING.md (pinned files are never edited) is only as good as this check: before 0.9.0 three
`SHA256SUMS` of `selmer_e08/` had gone stale without anyone noticing.

Plain Python 3, no packages.  Usage (from the repository root):
    python3 -I -B scripts/checks/check_sums.py              exit 0 and 'check_sums: OK (...)' if all hold
    python3 -I -B scripts/checks/check_sums.py --selftest   a flipped hash and an unknown missing file must be refused
"""
import glob, hashlib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LINE = re.compile(r'^([0-9a-f]{64}) [ *]?(.+)$')
G1E = 'experiments/curves_on_the_surface/genus1_classification'

# Lists whose paths are relative to another folder than their own.
BASE = {
    'reviews/checks/z16/data/SHA256SUMS.sess': 'experiments/local_laws_and_pairings/explore5',   # the session's ghost/ files
}
# Lists that name files which are not in the tree, with the reason.
EXTERNAL = {
    'experiments/curves_on_the_surface/genus1_bound/ref20a_singular/sing_inputs.sha256':
        'regenerated Singular inputs (b_myenc.py, b_singular48.py; the folder README)',
    G1E + '/run_1977/l1/certs_1977.sha256':
        'the contents of certs_1977.tar.xz, checked by run_1977/check_certs_1977.py',
}
# Special lines of the G1E MANIFEST.txt.
TENSOR_SUFFIX = '/round17/round17_tensor_scan/new24_exact.json'
TENSOR_REPO = 'experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json'
GEN_SPEC = 'gen_spec/*.json (concatenated in ls order, 544 files)'


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def lists():
    try:
        out = subprocess.run(['git', '-C', ROOT, 'ls-files'], capture_output=True, text=True, check=True).stdout.split('\n')
    except Exception:
        out = [os.path.relpath(p, ROOT).replace(os.sep, '/') for p in glob.glob(os.path.join(ROOT, '**', '*'), recursive=True)]
    names = []
    for rel in out:
        b = os.path.basename(rel)
        if rel and rel != 'MANIFEST.sha256' and (b == 'SHA256SUMS' or b.startswith('SHA256SUMS.') or b.endswith('.sha256')
                                                  or b == 'MANIFEST.txt'):
            names.append(rel)
    return sorted(names)


def check_list(rel, text, errors):
    """Return (checked, external) counts; append problems to errors."""
    base = os.path.join(ROOT, BASE.get(rel, os.path.dirname(rel)))
    checked = external = 0
    for i, line in enumerate(text.split('\n'), 1):
        m = LINE.match(line.rstrip('\r'))
        if not m:
            continue
        want, path = m.group(1), m.group(2).strip()
        if rel == G1E + '/MANIFEST.txt' and path.endswith(TENSOR_SUFFIX):
            target = os.path.join(ROOT, TENSOR_REPO)
        elif rel == G1E + '/MANIFEST.txt' and path == GEN_SPEC:
            fs = sorted(glob.glob(os.path.join(base, 'gen_spec', '*.json')))
            h = hashlib.sha256()
            for f in fs:
                with open(f, 'rb') as fh:
                    h.update(fh.read())
            if len(fs) != 544 or h.hexdigest() != want:
                errors.append('%s:%d: gen_spec concatenation (%d files) differs' % (rel, i, len(fs)))
            checked += 1
            continue
        else:
            target = os.path.join(base, path)
        if os.path.isfile(target):
            if sha_file(target) != want:
                errors.append('%s:%d: %s: hash differs' % (rel, i, path))
            checked += 1
        elif rel in EXTERNAL:
            external += 1
        else:
            errors.append('%s:%d: %s: listed but not in the tree' % (rel, i, path))
    return checked, external


def run(read=None):
    errors, nl, nc, ne = [], 0, 0, 0
    for rel in lists():
        text = read(rel) if read else open(os.path.join(ROOT, rel), encoding='utf-8').read()
        c, e = check_list(rel, text, errors)
        nl += 1; nc += c; ne += e
    return errors, nl, nc, ne


def selftest():
    target = 'experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/SHA256SUMS'
    real = open(os.path.join(ROOT, target), encoding='utf-8').read()
    first = next(l for l in real.split('\n') if LINE.match(l))
    flipped = ('0' if first[0] != '0' else '1') + first[1:]
    cases = [('a flipped hash', real.replace(first, flipped, 1)),
             ('an unknown missing file', real + '\n' + '0' * 64 + '  no_such_file.txt\n')]
    bad = 0
    for name, text in cases:
        errs, _, _, _ = run(lambda rel: text if rel == target else open(os.path.join(ROOT, rel), encoding='utf-8').read())
        if not errs:
            print('selftest: %s was NOT refused' % name); bad += 1
    if bad:
        sys.exit(1)
    print('selftest: OK (%d planted faults refused)' % len(cases))


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        selftest(); sys.exit(0)
    errors, nl, nc, ne = run()
    for e in errors:
        print('FAIL', e)
    if errors:
        print('check_sums: FAILED (%d problems in %d lists)' % (len(errors), nl)); sys.exit(1)
    print('check_sums: OK (%d lists, %d files checked, %d entries outside the tree by design)' % (nl, nc, ne))
