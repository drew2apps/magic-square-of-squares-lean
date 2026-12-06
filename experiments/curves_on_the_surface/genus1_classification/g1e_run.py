"""Written by an AI model (I25, the integrator of release 0.8.5), not read by a person.

g1e_run.py -- run one of G1E's scripts from this repository, unchanged.

G1E's scripts read the tensor file from the absolute path of the machine they were written on
(OLD below).  They are kept byte for byte (the 1977 certificates of run_1977/ and the ten of certs_pencil_test/ record
the sha256 of line_cert.py and g1e_lib.py, and collect_pencil.py --expect-sha compares them with the files on disk), so
this wrapper does not edit them: it loads each of G1E's modules from this folder with the string OLD replaced by the
path of the same file in this repository (NEW), in memory only, and runs the named script as __main__.  It first
checks that NEW has the sha256 that G1E.md, MANIFEST.txt and every certificate state.

    PY=/path/to/python3-with-python-flint-and-numpy
    $PY g1e_run.py line_cert.py 7 3                     # one rational line: VERDICT: CERTIFIED (about 30 s)
    $PY g1e_run.py generic_cert.py check 600 gen_spec   # the 544 stored specialisations: sum 27184 (5 s)
    $PY g1e_run.py generic_cert.py modp -2 OUTDIR       # the upper bound at c* = -2: D_p = 27184 (25 s)
    $PY g1e_run.py collect_pencil.py 10 certs_pencil_test --expect-sha
    python3 -I g1e_run.py special_lines.py               # P5 (no flint needed)
    python3 -I g1e_run.py --check                        # only the tensor file's sha256

Nothing is written into the tree unless the script is given an output folder in it.
"""
import hashlib, importlib.abc, importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
def _old_path():
    """OLD: the tensor file's path as G1E's pinned g1e_lib.py writes it (the machine G1E ran on).  Since release 0.9.0
    it is read from g1e_lib.py instead of being repeated here (no machine path in the repository outside pinned
    files); it must occur there exactly once."""
    import re
    with open(os.path.join(HERE, 'g1e_lib.py'), encoding='utf-8') as fh:
        found = re.findall(r"""['"]([^'"]*/round17_tensor_scan/new24_exact[.]json)['"]""", fh.read())
    if len(found) != 1:
        raise SystemExit('g1e_lib.py names the tensor path %d times, expected 1' % len(found))
    return found[0]


OLD = _old_path()
NEW = os.path.join(ROOT, 'experiments', 'curves_on_the_surface', 'round17', 'round17_tensor_scan', 'new24_exact.json')
SHA = '5f7b4a7c29d571491b01251af45932cadddef6e846efffbf7fbd4de9ff0639f5'
MODULES = {'g1e_lib', 'line_cert', 'generic_cert', 'run_pencil', 'collect_pencil', 'controls_planted',
           'special_lines', 'symbolic_check', 'p6_sage'}
REWRITTEN = {'g1e_lib', 'p6_sage'}    # the modules that contain OLD (each exactly once); the others must not contain it


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def patched_code(path):
    with open(path, encoding='utf-8') as fh:
        src = fh.read()
    want = 1 if os.path.splitext(os.path.basename(path))[0] in REWRITTEN else 0
    n = src.count(OLD)
    if n != want:                         # checked before rewriting (not an assert: python -O would drop it)
        raise SystemExit('%s contains the old tensor path %d times, expected %d' % (path, n, want))
    return compile(src.replace(OLD, NEW), path, 'exec')   # the file name stays the real one (tracebacks, __file__)


class Loader(importlib.abc.Loader):
    def __init__(self, path):
        self.path = path

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        module.__file__ = self.path
        exec(patched_code(self.path), module.__dict__)


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name in MODULES:
            p = os.path.join(HERE, name + '.py')
            if os.path.exists(p):
                return importlib.util.spec_from_loader(name, Loader(p), origin=p)
        return None


def main():
    if not os.path.exists(NEW):
        raise SystemExit('tensor file not found: %s' % NEW)
    got = sha256(NEW)
    if got != SHA:
        raise SystemExit('tensor file %s has sha256 %s, expected %s' % (NEW, got, SHA))
    if len(sys.argv) < 2 or sys.argv[1] == '--check':
        print('tensor file OK: %s (sha256 %s...%s)' % (os.path.relpath(NEW, ROOT), SHA[:8], SHA[-8:]))
        return
    script = os.path.join(HERE, os.path.basename(sys.argv[1]))
    if os.path.splitext(os.path.basename(script))[0] not in MODULES:
        raise SystemExit('not one of G1E\'s scripts: %s' % sys.argv[1])
    sys.meta_path.insert(0, Finder())
    sys.path.insert(0, HERE)
    sys.argv = [script] + sys.argv[2:]
    g = {'__name__': '__main__', '__file__': script, '__builtins__': __builtins__}
    exec(patched_code(script), g)


if __name__ == '__main__':
    main()
