# Written with Claude (an AI model). push4_allclass: allclass_table.md from box_known.jsonl (+ gen_hunt_box.jsonl,
# gen_hunt_viol.jsonl, viol30.json). Tier D.
import json, math
D = './'
rows = [json.loads(l) for l in open(D + 'box_known.jsonl')][1:]
try: rows += [r for r in (json.loads(l) for l in open(D + 'gen_hunt_box.jsonl')) if 'tau' in r]
except FileNotFoundError: pass
try: rows += [dict(r, source='push3_search gen (non-both-odd class)') for r in (json.loads(l) for l in open(D + 'box_other.jsonl')) if 'tau' in r]
except FileNotFoundError: pass
hunt = []
for fn in ['gen_hunt_viol.jsonl', 'gen_hunt_sample.jsonl']:
    try: hunt += [dict(r, src=fn) for r in (json.loads(l) for l in open(D + fn)) if 'tau' in r]
    except FileNotFoundError: pass
viol = json.load(open(D + 'viol30.json')); viol = viol['data'] if isinstance(viol, dict) else viol
vkeys = set()
for v in viol:
    vkeys.add((tuple(v['tau']), v['g'])); vkeys.add((tuple(v['sigma']), v['g2']))
L = ['# allclass_table.md: the all-class DM box on rank-one classes (push4_allclass)', '',
     'Written with Claude (an AI model). Tier D: computed with PARI 2.17.4; nothing here has been read by a person.',
     'All closures are MODULO C0*(tau): an upper bound for C0* is an ESTIMATE (heights.md, review_r3c), certified only',
     'in its archimedean part and only on the 108 rank-1 fibres r <= 40 (push3_certify).', '',
     'Columns: tau; d = class; n0 = core(d s1 s2); rank = ellrank bounds (all [1,1] here); hhat(B) = smallest canonical',
     'height of a non-torsion point of E_{n0}(Q(i)) (B = generator P0, or the (1+i)-half of P0 when idx = 2);',
     'h(G) = hhat(G_e0(tau)) = hhat(P_tri)/4; 4C0*(brief) = 3.72 h(G) (the brief\'s estimate, LARGER than needed);',
     '2C0*(est) = the sharp bound of Lemma C with the per-fibre estimate C0(1) = h(G)/2 (+ sign term), C0(i) =',
     '(1/2) log(s1+s2); #cand = number of points gamma B + T (gamma in Z[i] \\ 0, T in E[2]) tested exactly against',
     '|X0| = n0 s1/s2 (brief bound / sharp bound); circle = circle points found (deg = degenerate sigma);',
     'status: "closed mod C0*" = no non-degenerate real point of class d on F_tau if C0* is as estimated;',
     'certificate: generator source (push3_search ellrank + ellsaturation 200, BST index bound k <= kmax) + exact box.',
     'viol = the class occurs in one of the 30 both-odd violation survivors (push3_cong).', '',
     '| tau | d | n0 | rank | idx | hhat(B) | h(G) | 4C0*(brief) | 2C0*(est) | #cand brief/sharp | circle | status | certificate | viol |',
     '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for r in sorted(rows, key=lambda r: (r['tau'], r['d'])):
    if 'circle_hits' not in r:
        L.append(f"| {r['tau'][0]}+{r['tau'][1]}i | {r['d']} | {r.get('n0')} | [1,1] | | | | | | | | error | {r.get('error','')[:40]} | |"); continue
    nd = [h for h in r['circle_hits'] if not h['degenerate']]
    circ = f"{len(r['circle_hits'])} (deg {len(r['circle_hits'])-len(nd)})" if r['circle_hits'] else '0'
    st = 'closed mod C0*' if not nd else 'NON-DEGENERATE POINT'
    src = r.get('source', 'push3_search gen')
    cert = f"{src}; kmax {r['kmax_index_bound']}; exact box"
    if 'sharp_cert' in r['bounds']: cert += '; arch C0 certified'
    nc = r['n_candidates']
    L.append(f"| {r['tau'][0]}+{r['tau'][1]}i | {r['d']} | {r['n0']} | [1,1] | {r['index_QI']} | {r['hhat_min']:.3f} | "
             f"{r['hG']:.3f} | {r['bounds']['brief_est']:.2f} | {r['bounds']['sharp_est']:.2f} | {nc['brief_est']}/{nc['sharp_est']} | "
             f"{circ} | {st} | {cert} | {'viol' if (tuple(r['tau']), r['d']) in vkeys else ''} |")
L += ['', '## Generator hunt: rank-one both-odd classes WITHOUT a generator in push3_search (gen_hunt.py)', '',
      'viol = the 16 such classes of the 30 violation survivors; sample = random sample (seed 20261208) of the 1,099.', '',
      '| tau | d | n0 | set | ellrank effort (alarm) | result |', '|---|---|---|---|---|---|']
for h in hunt:
    res = h.get('status') or (f"rank {h.get('rank')}, points {h.get('npoints')}" + (f", hhat {h['hhat']:.2f}" if 'hhat' in h else ''))
    if 'box' in h: res += ', box ' + ('EMPTY' if not h['box']['n_candidates'].get('brief_est') else f"{h['box']['n_candidates']} candidates, circle hits {len(h['box']['hits'])}")
    L.append(f"| {h['tau'][0]}+{h['tau'][1]}i | {h['g']} | {h['n0']} | {'viol' if 'viol' in h['src'] else 'sample'} | {h['effort']} ({h['alarm']} s) | {res} |")
ch = []
for fn in ['cover_hunt_viol.jsonl', 'cover_hunt_sample.jsonl']:
    try: ch += [r for r in (json.loads(l) for l in open(D + fn)) if 'tau' in r]
    except FileNotFoundError: pass
L += ['', f'2-cover search (cover_hunt.py: ell2cover + hyperellratpoints to naive height 1e5): {len(ch)} generator-less classes '
      f'(15 violation classes + 150 random), non-torsion points found on {sum(1 for r in ch if "gen" in r)}. Calibration in cover_calib.py '
      '(finds 10 of 12 known generators with hhat <= 55; misses one of hhat 18.2): evidence, not a certificate.']
open(D + 'allclass_table.md', 'w').write('\n'.join(L) + '\n')
print('rows', len(rows), 'hunt', len(hunt))
