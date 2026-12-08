# Written with Claude (an AI model). Tier D. Build rank2_table.md from the certified batch outputs.
# Release 0.9.2 (R092): builds rank2_table.md from the certified batch outputs. Supports the LEDGER row "Searches and
# censuses of W" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run
# from this folder.
import json, math, sys
rows = []
for fn, X in [('batch_L333_r22_cert.jsonl', '2^334'), ('batch_L100_r22rest_cert.jsonl', '2^101'), ('batch_L100_r22rest2_cert.jsonl', '2^101'), ('batch_L100_r23_40_cert.jsonl', '2^101'), ('batch_L64_r23_40_cert.jsonl', '2^65'), ('batch_L40_r23_40_cert.jsonl', '2^41')]:
    try:
        for l in open('./' + fn):
            d = json.loads(l); d['X'] = X; rows.append(d)
    except FileNotFoundError:
        pass
ranks = {tuple(json.loads(l)['tau']): json.loads(l) for l in open('ranks_r40.jsonl') if l.startswith('{')}
out = ['# rank2_table.md: degenerate class e0 on rank-2 fibres (Written with Claude (an AI model). Tier D.)', '',
       'Columns: tau | rank | det M (PARI normalisation over Q) | lambda+ = (-m12 + i sqrt det)/m11 | K = 4C0*/sqrt(det M) |',
       'C0*/h(G) (estimate C0(1) = h(G)/2 (+sign term), C0(i) = (1/2)log(s1+s2)) | [Lambda : Z[i]^2] | X (bound on |gamma_2|) |',
       '#gamma in Z[i]^2 with |B| <= 4C0* | #in the coset of real-point candidates | #(candidate, T) tests | real (all = the 8',
       'degenerate points) | certified excluded | undecided | min ||x_D| - 1|  | k_max (index bound from BST, saturation to 100 suffices if < 101)', '',
       '| tau | rk | det M | lambda+ | K | C0*/hG | idx | X | #sol | #sol/pred | #coset | #tests | real | cert. excl. | undec. | min margin | k_max |',
       '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
tot = dict(f=0, tests=0, cert=0, und=0, nondeg_real=0); errs = []; ratios = []; kmaxs = []; margins = []
done_t = set(tuple(d['tau']) for d in rows if 'error' not in d and 'skipped' not in d)
for d in rows:
    if 'error' in d or 'skipped' in d:
        if tuple(d['tau']) not in done_t and d['tau'] not in errs: errs.append(d['tau'])
        continue
    r, s = d['tau']; cn = ranks[(r, s)]['core_n']
    mu = 0.25*math.log(cn) - 0.5*math.log(2)
    kmax = math.sqrt(d['detM']/(0.75*mu*mu)) if mu > 0 else float('inf')
    idx = 2**len(d['sat'])
    und = d['cert_undecided']
    tot['f'] += 1; tot['tests'] += d['n_tests']; tot['cert'] += d['cert_excluded']; tot['und'] += und
    tot['nondeg_real'] += (d['n_real'] - 8)
    kmaxs.append(kmax); margins.append(d['cert_min_margin'] or 1)
    pred = math.pi**2*d['K']**2*math.log(2)*(d['LOG2B'] + 1)
    ratios.append(d['n_sol']/pred)
    out.append('| %d+%di | 2 | %.3f | %s | %.3f | %.3f | %d | %s | %d | %.3f | %d | %d | %d | %d | %d | %.2e | %.1f |' % (
        r, s, d['detM'], d['lam_plus'].replace('*I', 'i').replace(' ', ''), d['K'], d['C0star_over_hG'], idx, d['X'], d['n_sol'], d['n_sol']/pred,
        d['n_coset'], d['n_tests'], d['n_real'], d['cert_excluded'], und, d['cert_min_margin'] or 0, kmax))
out += ['', 'Totals: %d fibres, %d (candidate, T) tests, %d certified excluded, %d undecided, %d real points beyond the 8 degenerate ones per fibre.' % (
    tot['f'], tot['tests'], tot['cert'], tot['und'], tot['nondeg_real']), 'Errors / skipped (basis not found in time): %s' % errs,
    'count ratio #sol / (pi^2 K^2 ln2 (LOG2B+1)): min %.3f max %.3f; k_max max %.2f; min certified margin %.2e' % (min(ratios), max(ratios), max(kmaxs), min(margins))]
# survivor classes
crow = []
try:
    for l in open('batch_class_L60.jsonl'):
        crow.append(json.loads(l))
except FileNotFoundError:
    pass
out += ['', '## Rank-2 classes among push3_cong survivors (run_class.py, directly on E_N, N = d m; bound |delta^T M_d delta| <= 2 C0*,',
        'C0* = the DEGENERATE-class estimate, valid for class d only IF prompt_1 (H-a) holds; X = 2^61 on |(1+i) delta_2|)', '',
        '| tau | d | core(dm) | det M_d | K | #sol | #coset | #tests | certified excluded | undecided (real?) | min rel. margin |',
        '|---|---|---|---|---|---|---|---|---|---|---|']
ce = dict(n=0, tests=0, ex=0, und=0); cerr = []; cund = []
for d in crow:
    if 'error' in d or 'skipped' in d: cerr.append(d.get('class') or (d.get('tau'), d.get('d'), d.get('skipped') or d.get('error'))); continue
    ce['n'] += 1; ce['tests'] += d['n_tests']; ce['ex'] += d['excluded']; ce['und'] += d['undecided']
    rr_, ss_ = d['tau']; s1_, s2_ = rr_*rr_ - ss_*ss_, 2*rr_*ss_; ab_ = s1_*s1_ - s2_*s2_
    import cypari2 as _cp
    e0_ = int(_cp.Pari().core(abs(ab_)))
    degen_ = (abs(d['d']) == e0_ and d['undecided'] == 4 and all(abs(abs(float(u['X'].strip('[').split()[0])) - e0_*s1_*s1_) < 1e-6*e0_*s1_*s1_ for u in d['undecided_list'] if 'X' in u))
    ce.setdefault('degen', 0); ce.setdefault('nondeg_und', 0)
    if degen_: ce['degen'] += 1
    elif d['undecided']: ce['nondeg_und'] += d['undecided']; cund.append((d['tau'], d['d'], d['undecided'], [u.get('X', u.get('err')) for u in d['undecided_list'][:4]]))
    out.append('| %d+%di | %d | %d | %.3f | %.3f | %d | %d | %d | %d | %d | %s |' % (d['tau'][0], d['tau'][1], d['d'], d['core'], d['detM'],
               d['K'], d['n_sol'], d['n_coset'], d['n_tests'], d['excluded'], d['undecided'],
               '%.2e' % d['min_rel_margin'] if d['min_rel_margin'] is not None else '-'))
out += ['', 'Class totals: %d classes, %d tests, %d certified excluded, %d undecided; %d classes are the degenerate class e0 of their tau, where the 4 undecided are exactly X = +-e0 s1^2 (the images of the 8 degenerate points); undecided outside those: %d.' % (ce['n'], ce['tests'], ce['ex'], ce['und'], ce.get('degen', 0), ce.get('nondeg_und', 0)),
        'Undecided detail: %s' % cund, 'Errors/skipped: %s' % cerr]
open('rank2_table.md', 'w').write('\n'.join(out) + '\n')
print('\n'.join(o for o in out if o.startswith(('Totals', 'Errors', 'count ratio', 'Class totals', 'Undecided'))))
