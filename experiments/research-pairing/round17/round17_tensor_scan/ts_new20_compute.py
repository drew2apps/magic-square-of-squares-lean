"""Written by an AI model, not read by a person.

Degree 20, trivial character, Klein eigenspace (+,+): computes modulo the prime given on the command line the
space of tensors regular on V~ and saves its reduced echelon basis (in the coordinates of the unknowns of
ts_core.Setup(20), i.e. the coefficients of the Q_k) as new20_p<prime>.npy (shape: dimension x 16881).
Usage (repository root):  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new20_compute.py PRIME [M [S N]]
(M = 20 by default; other degrees are written to new<M>_p<prime>.npy; S, N = +-1 choose another Klein eigenspace,
written to new<M>_s<S><N>_p<prime>.npy).  Every run appends its dimensions to results_eigen.jsonl.  Needs numpy, python-flint, gcc.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402


def rref_small(V, p):
    """reduced echelon form of a small integer matrix (rows) modulo p, pure Python on the pivots."""
    V = [[int(x) % p for x in row] for row in V]
    V = np.array(V, dtype=object)
    r = 0
    for c in range(V.shape[1]):
        piv = next((i for i in range(r, V.shape[0]) if V[i, c] % p), None)
        if piv is None:
            continue
        V[[r, piv]] = V[[piv, r]]
        V[r] = V[r] * pow(int(V[r, c]), p - 2, p) % p
        for i in range(V.shape[0]):
            if i != r and V[i, c] % p:
                V[i] = (V[i] - V[i, c] * V[r]) % p
        r += 1
        if r == V.shape[0]:
            break
    return np.array(V[:r], dtype=np.int64)


if __name__ == '__main__':
    p = int(sys.argv[1])
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    sig, nu = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 1)
    res, st, K, Nreg = ts.analyse(m, (), p, ('klein', sig, nu))
    print({k: res[k] for k in ('m', 'p', 'sym', 'unknowns', 'dimH', 'node_conds', 'rank', 'dreg', 'sec')}, flush=True)
    import json
    log = HERE / 'results_eigen.jsonl'            # one line per (m, eigenspace, prime): a checkpoint and a record
    if not log.exists():
        log.write_text('Written by an AI model, not read by a person.\n')
    with open(log, 'a') as fh:
        fh.write(json.dumps({k: res[k] for k in ('m', 'p', 'sym', 'unknowns', 'rows_H', 'dimH', 'node_conds', 'rank',
                                                 'dreg', 'sec')}) + '\n')
    if res['dreg']:
        R = ts.matmul_mod(K, Nreg, p).T                 # dreg x ncols_full
        R = rref_small(R, p)
        tag = '' if (sig, nu) == (1, 1) else '_s%d%d' % (sig, nu)
        np.save(HERE / ('new%d%s_p%d.npy' % (m, tag, p)), R)
        print('saved', R.shape, flush=True)
