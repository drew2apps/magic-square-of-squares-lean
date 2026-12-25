# Written with Claude (an AI model), agent C4K. Class 1 of W_k on fibres r <= 40 (662 per k): f-side closure by Theorem
# 108-f^k (H'_k holds), e-side closure by rank E_core(s1 s2 k) = 0 (PARI ellrank upper bound 0; "C4" = proved uniformly by
# Corollary C4', dim Sel^2 = 4 and prod (2/p)_4 = -1), and the union.
import json, sys
for k in [977, 2753, 1513, 5233, 617, 67609]:
    try:
        f = {tuple(json.loads(l)['tau']): json.loads(l) for l in open(f'fibres_fk_k{k}_r2-40.jsonl')}
        e = {tuple(json.loads(l)['tau']): json.loads(l) for l in open(f'eside_k{k}_r2-40.jsonl')}
    except FileNotFoundError: continue
    taus = [t for t in f if t in e]
    F = {t for t in taus if f[t].get('H')}
    E0 = {t for t in taus if e[t]['rank'][1] == 0}
    C4 = {t for t in taus if e[t]['C4']}
    assert C4 <= E0, 'C4 fibre without PARI rank 0'
    U = F | E0
    print(f'k={k}: fibres {len(taus)}; f-side (H\'_k) {len(F)}; e-side rank 0 {len(E0)} (of which C4-uniform {len(C4)}); '
          f'both {len(F & E0)}; class 1 closed {len(U)} ({100*len(U)/len(taus):.1f}%); open {len(taus) - len(U)}')
