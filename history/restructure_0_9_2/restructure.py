# Written with Claude (an AI model), R092, 8 December 2026. Splits the 0.10.0 candidate's surface_w/ into the released
# Release 0.9.2 (R092): kept as run, except that the machine paths are now arguments (sys.argv); a record, see README.md.
# programs (experiments/exceptional_locus/surface_w/) and the research record (history/surface_w_2026-12-08/).
import os, shutil, sys, hashlib
SRC = sys.argv[1]   # the candidate's experiments/exceptional_locus/surface_w
DST = sys.argv[2]   # the repository
OLD = 'experiments/exceptional_locus/surface_w/'
NEW = 'experiments/exceptional_locus/surface_w/'
HIST = 'history/surface_w_2026-12-08/'
KEEP = {}  # old rel -> new rel (under surface_w/)
def k(old, new=None): KEEP[old] = new if new is not None else old
for f in ['check_surface_w.py', 'check_review_texts_applied.py']: k(f)
for f in ['check_reduction.py', 'verify.py']: k('reduction/' + f)
for f in ['fibres2.py', 'ranks1.py', 'jinv.py', 'fibres.json']: k('fibres/' + f)
for f in ['thm1d_verify.py', 'thm1d_verify_out.txt']: k('congruent/cong/' + f, 'congruent/' + f)
for f in ['twist_sel.py', 'sel_review.py', 'control_k1.py', 'control_k1_out.txt', 'inadmissible_check.py',
          'inadmissible_check_out.txt', 'plant_twist.py', 'plant_twist_out.txt', 'lemmaP.py', 'run_census.sh',
          'census_k5233_r101_300.log', 'census_k2753_r101_200.log']:
    k('corner_law/twist/' + f, 'corner_law/' + f)
for f in ['cert.py', 'fibre.py', 'driver.py', 'rho.py', 'rho_cert.py', 'rho_fixed.py', 'batch.py', 'combine.py',
          'containment_test.py', 'containment_test.log', 'batch_results.jsonl.xz', 'certified_table_m1.0.md', 'combine_m1.0.log']:
    k('degenerate_dm/certify/' + f)
for f in ['ghat.json', 'taus.txt', 'heights.md', 'ginf.py', 'step1_copy.py']: k('degenerate_dm/heights/' + f)
for f in ['THEOREM_108.md', 'NONARCH_PROOFS.md', 'alg_checks.py', 'alg_checks.log']: k('degenerate_dm/harden/' + f)
for f in sorted(os.listdir(SRC + '/degenerate_dm/harden/rho')): k('degenerate_dm/harden/rho/' + f)
for f in ['box_known.py', 'box_known.jsonl.xz', 'box_other.jsonl', 'allclass_table.md']: k('degenerate_dm/allclass/' + f)
r2 = SRC + '/degenerate_dm/rank2/'
for f in ['run_fibre.py', 'run_class.py', 'r2core.py', 'r2ctx.py', 'cert.py', 'enum2.py', 'step1_struct.py', 'make_table.py',
          'batch.sh', 'batch_class.sh', 'rank2_table.md', 'ranks_r40.jsonl'] + [x for x in os.listdir(r2) if x.startswith('batch_') and x.endswith('.jsonl')]:
    k('degenerate_dm/rank2/' + f)
for f in ['search_W.py', 'search_W2.py', 'search_W3.py', 'search_W3ctl.py', 'run_300.txt', 'found_300_300.json', 'found_40_40.json', 'found_127_127.json']: k('search/' + f)
for f in ['mwdrive.py', 'mwsearch.py', 'exact1.py', 'wp.py', 'summarize.py', 'final_write.py', 'jenum_x2.py',
          'summary_final.txt', 'final_totals.json', 'exact1_out.txt']: k('search/census/' + f)
for f in ['fibdata.py', 'jenum.py', 'jtest.py', 'cex.py']: k('search/joint/' + f)
MERGED = {'reduction/check2.py': 'reduction/check_reduction.py'}  # merged into the kept program
DROP_DUP = {'fibres/tower/fibre_selmer.py': 'fibre_laws/fibre_selmer.py'}  # identical bytes: one copy kept in history
rows = []
allf = []
for dp, dn, fn in os.walk(SRC):
    for f in fn:
        allf.append(os.path.relpath(os.path.join(dp, f), SRC))
missing = [x for x in KEEP if x not in allf]
assert not missing, missing
for rel in sorted(allf):
    if '__pycache__' in rel: continue
    if rel in KEEP:
        dst = NEW + KEEP[rel]
    elif rel in MERGED:
        dst = NEW + MERGED[rel]; rows.append((OLD + rel, dst, 'merged')); continue
    elif rel in DROP_DUP:
        a = open(os.path.join(SRC, rel), 'rb').read(); b = open(os.path.join(SRC, DROP_DUP[rel]), 'rb').read(); assert a == b
        dst = HIST + DROP_DUP[rel]; rows.append((OLD + rel, dst, 'identical copy')); continue
    else:
        dst = HIST + rel
    os.makedirs(os.path.dirname(os.path.join(DST, dst)), exist_ok=True)
    shutil.copyfile(os.path.join(SRC, rel), os.path.join(DST, dst))
    rows.append((OLD + rel, dst, 'released' if rel in KEEP else 'record'))
with open(os.path.join(DST, 'history/MOVED_IN_0.9.2.tsv'), 'w') as f:
    f.write('# Written with Claude (an AI model), R092, release 0.9.2. Every file of the 0.10.0 candidate\'s surface_w/ (never released) and its place in 0.9.2.\n')
    f.write('old_path\tnew_path\twhat\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print(len(rows), 'rows;', sum(r[2] == 'released' for r in rows), 'released;', sum(r[2] == 'record' for r in rows), 'record')
