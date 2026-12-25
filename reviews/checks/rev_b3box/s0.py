# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import json, collections
fs = ['box_r40','box_41_60','box_k1','box_rand']
tot = collections.Counter(); idxv = collections.Counter(); torsv = collections.Counter(); defect = collections.Counter()
both = 0; nf=0; hmin=9; hmax=0
for f in fs:
    for l in open('../../../experiments/exceptional_locus/surface_w/m4a_box%s.jsonl'%f):
        d = json.loads(l)
        if 'err' in d: tot['err']+=1; continue
        nf += 1
        rp, rm = d.get('rank+'), d.get('rank-')
        tot[(tuple(rp) if rp else None, tuple(rm) if rm else None)] += 1
        for t in '+-':
            v = d.get('idx'+t)
            if v is not None: idxv[v]+=1
            if d.get('hG'+t): x = d['hG'+t]/d['logN']; hmin=min(hmin,x); hmax=max(hmax,x)
        torsv[str(d.get('torsK'))]+=1
        defect[str(d.get('Ksat_defect'))]+=1
        if rp and rm and tuple(rp)==(1,1) and tuple(rm)==(1,1): both += 1
        if d.get('nondeg'): tot['NONDEG']+=1
        if not d.get('P_half_in_K'): tot['noH']+=1
print('fibres', nf, 'both rank (1,1):', both)
for k,v in sorted(tot.items(), key=lambda x:-x[1])[:15]: print(k, v)
print('idx', idxv); print('tors', torsv); print('defect', defect); print('hG/logN', hmin, hmax)
