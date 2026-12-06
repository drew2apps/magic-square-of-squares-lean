"""Written by an AI model, not read by a person.

All 256 characters (even subsets T of the nine cell lines) of the cover V -> P^2: dimension modulo a prime of the
piece H_m^T of the symmetric m-differentials regular on the smooth locus of V, for m = 2, 3, 4.
(Dimension 0 modulo a prime proves dimension 0 over Q; the non-zero pieces of m = 3 and the trivial character of
m = 4 are lifted to Q and verified by sd_exact.py.)
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_chars.py
Needs numpy and gcc.  About one minute.
"""
import itertools
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sd_common as sd                                            # noqa: E402
from sd_nine import LINES, tname                                  # noqa: E402

out = []
tot_expected = {2: 0, 3: 1, 4: 16}
ok = True
for m in (2, 3, 4):
    tot = 0
    res = {}
    for r in range(0, 10, 2):
        for T in itertools.combinations(range(9), r):
            dim, _ = sd.Problem(LINES, m, T=T).solve()
            if dim:
                res[T] = dim
                tot += dim
    out.append('m = %d: sum of the dimensions over the 256 characters: %d; characters with a non-zero piece: %d'
               % (m, tot, len(res)))
    for T, d in sorted(res.items(), key=lambda kv: (len(kv[0]), kv[0])):
        out.append('    T = %s: %d' % (tname(T), d))
    ok &= (tot == tot_expected[m])
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
