"""Written with Claude (an AI model) for this project (RS, the executor of release 0.9.0's restructure).

parity_barrier_run.py -- run one of the three pinned parity-barrier checks of parity_barrier/ from this repository,
unchanged.

The checks parity_barrier/parity_barrier_check_{E08_ELU,Ep_Epp,oddpart}.py are listed by parity_barrier/SHA256SUMS,
so their bytes do not change.  Each puts <four folders up>/scripts/second_descent on sys.path to import
lball_exact.py: that was the repository's root until release 0.8.5; since 0.9.0 the checks are one folder deeper
(experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/) and lball_exact.py is in
scripts/census/second_descent/.  This runner puts that folder on sys.path first (in memory only; no file is written)
together with the checks' own folder (two of them import the first), and runs the named check as __main__, as
g1e_run.py does for G1E.  The checks need no PARI.

    python3 -I -B parity_barrier_run.py E08_ELU      # Result 1 for w(E08), w(ELU)            (about 17 s)
    python3 -I -B parity_barrier_run.py Ep_Epp       #                                          (about 7 s)
    python3 -I -B parity_barrier_run.py oddpart      #                                          (about 7 s)
    python3 -I -B parity_barrier_run.py --check      # only: the three files have the sha256 that SHA256SUMS lists

Their outputs of 4 December 2026 are in parity_barrier/parity_barrier_check_results.txt (I25).
"""
import hashlib
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PB = os.path.join(HERE, 'parity_barrier')
SD = os.path.join(ROOT, 'scripts', 'census', 'second_descent')
NAMES = ('E08_ELU', 'Ep_Epp', 'oddpart')


def listed():
    out = {}
    for line in open(os.path.join(PB, 'SHA256SUMS'), encoding='utf-8'):
        parts = line.split()
        if len(parts) == 2:
            out[parts[1].lstrip('*')] = parts[0]
    return out


def check():
    want = listed()
    for n in NAMES:
        f = 'parity_barrier_check_%s.py' % n
        got = hashlib.sha256(open(os.path.join(PB, f), 'rb').read()).hexdigest()
        if want.get(f) != got:
            raise SystemExit('%s: sha256 %s, SHA256SUMS lists %s' % (f, got, want.get(f)))
    if not os.path.exists(os.path.join(SD, 'lball_exact.py')):
        raise SystemExit('lball_exact.py not found in ' + SD)
    print('parity_barrier_run: the three checks have the sha256 listed by parity_barrier/SHA256SUMS; lball_exact.py found')


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in NAMES + ('--check',):
        raise SystemExit('usage: parity_barrier_run.py E08_ELU | Ep_Epp | oddpart | --check')
    check() if sys.argv[1] == '--check' else None
    if sys.argv[1] == '--check':
        return
    sys.path.insert(0, SD)
    sys.path.insert(0, PB)        # Ep_Epp and oddpart import parity_barrier_check_E08_ELU from their folder
    script = os.path.join(PB, 'parity_barrier_check_%s.py' % sys.argv[1])
    sys.argv = [script]
    runpy.run_path(script, run_name='__main__')


if __name__ == '__main__':
    main()
