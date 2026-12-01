"""Written by an AI model, not read by a person.

Further residues for the lift of the regular tensors of degree 24 (trivial character), computed faster: the
unknowns are restricted to the coordinates on which the regular space modulo 67108763 (full computation,
new24<tag>_p67108763.npy) is not identically zero.  The result modulo the new prime is the space of regular
tensors supported on those coordinates; it is saved (reduced echelon basis) as new24r<tag>_p<prime>.npy only if
its dimension equals the dimension of the full computation.  These files serve the lift (ts_new24_lift.py) only:
they give no upper bound for a dimension, and the lifted tensors are verified exactly by ts_new24_exact.py.
Usage (repository root):  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new24_support.py PRIME S N
(S, N = +-1: the Klein eigenspace).  Appends a line to results_support.jsonl.  Needs numpy, python-flint, gcc.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402
from ts_new20_compute import rref_small                            # noqa: E402

if __name__ == '__main__':
    p, sig, nu = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    m = 24
    tag = '' if (sig, nu) == (1, 1) else '_s%d%d' % (sig, nu)
    R0 = np.load(HERE / ('new%d%s_p67108763.npy' % (m, tag)))
    keep = np.any(R0 != 0, axis=0)
    res, st, K, Nreg = ts.analyse(m, (), p, ('klein', sig, nu), keep=keep)
    rec = {k: res[k] for k in ('m', 'p', 'sym', 'unknowns', 'dimH', 'node_conds', 'rank', 'dreg', 'sec')}
    rec['expected'] = int(R0.shape[0])
    print(rec, flush=True)
    log = HERE / 'results_support.jsonl'
    if not log.exists():
        log.write_text('Written by an AI model, not read by a person.\n')
    with open(log, 'a') as fh:
        fh.write(json.dumps(rec) + '\n')
    if res['dreg'] == R0.shape[0]:
        R = rref_small(ts.matmul_mod(K, Nreg, p).T, p)
        np.save(HERE / ('new%dr%s_p%d.npy' % (m, tag, p)), R)
        print('saved', R.shape, flush=True)
