# Written with Claude (an AI model), R092: the 0.9.2 block of docs/OUTPUTS.md (full sha256, the command per file).
# Release 0.9.2 (R092): kept as run, except that the machine paths are now arguments (sys.argv); a record, see README.md.
import json
import sys
NC = json.load(open(sys.argv[2]))   # INT010's list of outputs not committed (not in the repository)
EX = [l.split() for l in open(sys.argv[3])]   # INT010's list of outputs dropped later (not in the repository)
items = [(x[0], x[1], x[2]) for x in NC] + [(e[2].replace('experiments/exceptional_locus/surface_w/', ''), int(e[1]), e[0]) for e in EX]
E = 'experiments/exceptional_locus/surface_w/'; H = 'history/surface_w_2026-12-08/'
NR = ' (an argument not recorded by the research)'
C = {  # old rel -> (new folder path, command from that folder, time)
 'corner_law/corner/sel_check_5233_100000.txt': (H + 'corner_law/corner/', '`python3 -I -B sel_check.py 5233 100000 N > sel_check_5233_100000.txt`, `N` the point-search bound' + NR, 'hours'),
 'corner_law/corner/sel_check7_5233_400000.txt': (H + 'corner_law/corner/', '`python3 -I -B sel_check7.py 5233 400000 N 100000 > sel_check7_5233_400000.txt`, `N` as above' + NR, 'hours'),
 'corner_law/corner/sel_check7_5233_1000000.txt': (H + 'corner_law/corner/', '`python3 -I -B sel_check7.py 5233 1000000 N 400000 > sel_check7_5233_1000000.txt`, `N` and the lower bound as recorded in `REPORT.md`' + NR, 'hours'),
 'corner_law/twist/census_k1513_r60.jsonl': (E + 'corner_law/', '`python3 -I -B twist_sel.py 1513 1 60 200 census_k1513_r60.jsonl`', 'about an hour'),
 'corner_law/twist/census_k2753_r101_200.jsonl': (E + 'corner_law/', '`python3 -I -B twist_sel.py 2753 101 200 200 census_k2753_r101_200.jsonl` (`run_census.sh`)', 'hours'),
 'corner_law/twist/census_k5233_r101_300.jsonl': (E + 'corner_law/', '`python3 -I -B twist_sel.py 5233 101 300 200 census_k5233_r101_300.jsonl` (`run_census.sh`)', 'hours'),
 'corner_law/vt2/check_u_5233_355478689_1_16481_16481_10000.json': (H + 'corner_law/vt2/', '`python3 -I -B check_u.py 5233 355478689,1,16481,16481 10000`', 'minutes'),
 'corner_law/vt2/img_p_73.json': (H + 'corner_law/vt2/', '`python3 -I -B img_p.py 73 N`' + NR, 'minutes'),
 'congruent/aprime/step3_search_all_r40.jsonl': (H + 'congruent/aprime/', '`python3 -I -B step3_search.py H HT r,s … > step3_search_all_r40.jsonl` over the fibres `r ≤ 40`; `H`, `HT`' + NR, 'hours'),
 'congruent/aprime/step5_certs_300.json': (H + 'congruent/aprime/', '`python3 -I -B step5_certs.py 300 step5_certs_300.json`', 'minutes'),
 'congruent/cong/rows_key2n.pkl': (H + 'congruent/cong/', '`python3 -I -B count_n.py` (reads `' + H + 'search/joint/enum_1000.json` through its relative path)', 'minutes'),
 'congruent/cong/rank_cache.jsonl': (H + 'congruent/cong/', '`python3 -I -B rank_all.py` (after `count_n.py`)', 'hours (PARI)'),
 'congruent/cong/surv_enum1000.json': (H + 'congruent/cong/', '`python3 -I -B filter_tables.py`', 'minutes'),
 'congruent/cong/surv_enum1000_final.json': (H + 'congruent/cong/', '`python3 -I -B final_filter.py` (after `filter_tables.py`, `transposed_keys.py`)', 'minutes'),
 'congruent/cong/transposed_cache.jsonl': (H + 'congruent/cong/', '`python3 -I -B transposed_keys.py surv_enum1000.json`', 'hours (PARI)'),
 'congruent/cong/transposed_keys_dead.json': (H + 'congruent/cong/', '`python3 -I -B transposed_keys.py surv_enum1000.json`', 'hours (PARI)'),
 'congruent/qiq/rootno_remaining.json': (H + 'congruent/qiq/', 'its writer is not in the repository; `step8_sel2.py` reads it (`REPORT.md`, step 7)', '—'),
 'degenerate_dm/cm1/step3_symbolic_K8.json': (H + 'degenerate_dm/cm1/', '`python3 -I -B step3_symbolic.py 8`', 'minutes'),
 'degenerate_dm/certify/batch_results_v1.jsonl': (H + 'degenerate_dm/certify/', 'the first version of `batch.py` (superseded by the committed `' + E + 'degenerate_dm/certify/batch_results.jsonl.xz`; `REPORT.md`)', '—'),
 'degenerate_dm/heights/survivors_after_cong.txt': (H + 'congruent/cong/', '`python3 -I -B write_shared.py` (writes `../../degenerate_dm/heights/survivors_after_cong.txt`)', 'minutes'),
 'negative/ctp/cls2e4_2_70.json': (H + 'negative/ctp/', '`python3 -I -B pass2.py CLS.json cls2e4_2_70.json 4`, `CLS.json` from `classify.py` on `r ≤ 70`' + NR, 'hours'),
 'negative/ctp/cls3_2_150.json': (H + 'negative/ctp/', '`python3 -I -B pass3.py CLS2.json cls3_2_150.json`, `CLS2.json` the output of `pass2.py` on `r ≤ 150`' + NR, 'hours'),
 'negative/ctp/cls_merged_2_150.json': (H + 'negative/ctp/', 'a merge of the `pass2.py` / `pass3.py` outputs (`REPORT.md`, 03:29 and after); the merging step is not in the repository', '—'),
 'negative/ctp/table_2_150.txt': (H + 'negative/ctp/', '`python3 -I -B tally.py cls_merged_2_150.json table_2_150.txt`', 'seconds'),
 'search/joint/enum_1000.json': (E + 'search/joint/', '`python3 -I -B jenum.py 1000 enum_1000.json` (reads the six `crit_*_nolaw5.json` of `fibre_laws/` below)', 'hours'),
 'search/joint/fib_1001_1500_0.json': (H + 'search/joint/', '`python3 -I -B mkfib.py 1001 1500 0 2 fib_1001_1500_0.json`', 'hours'),
 'search/joint/fib_1001_1500_1.json': (H + 'search/joint/', '`python3 -I -B mkfib.py 1001 1500 1 2 fib_1001_1500_1.json`', 'hours'),
 'search/census/fib_1501_1600.json': (H + 'search/census/', '`python3 -I -B mkfib_copy.py 1501 1600 0 1 fib_1501_1600.json`', 'hours'),
 'search/census/surv_1500.npy': (H + 'search/census/', '`python3 -I -B jenum_x.py`', 'hours'),
 'search/census/surv_1500_classes.json': (H + 'search/census/', '`python3 -I -B jenum_x.py`', 'hours'),
 'search/census/surv_1600.npy': (E + 'search/census/', '`python3 -I -B jenum_x2.py` (needs `../joint/fib_1001_1500_{0,1}.json`, `fib_1501_1600.json` and the `crit_*_nolaw5.json` files: copy them next to it)', 'hours'),
 'search/census/surv_1600_classes.json': (E + 'search/census/', '`python3 -I -B jenum_x2.py` (as above)', 'hours'),
 'search/census/jobs_bulk.json': (H + 'search/census/', 'its writer is not in the repository (`REPORT.md`: all 9,935 fibre classes in a survivor with `r, p ≤ 1500`); `mwdrive.py` reads it', '—'),
 'search/census/jobs_cong.json': (H + 'search/census/', 'its writer is not in the repository; `mwdrive.py` reads it', '—'),
 'search/census/jobs_deep.json': (H + 'search/census/', '`python3 -I -B mk_deep.py` (reads `mw_results.jsonl`)', 'seconds'),
 'search/census/mw_results.jsonl': (E + 'search/census/', '`python3 -I -B mwdrive.py jobs_bulk.json`, then `jobs_cong.json`, `jobs_deep.json` (appends one line per run)', 'hours'),
 'search/census/dangerous.json': (H + 'search/census/', '`python3 -I -B dangerous.py` (reads `mw_results.jsonl`)', 'minutes'),
 'search/census/dangerous_cong.json': (H + 'search/census/', '`python3 -I -B dangerous2.py`', 'minutes'),
 'reviews/checks/r3c/boxK8.log': ('reviews/checks/r3c/', '`python3 -I -B r_boxK.py 8` (the reviewer\'s program)', 'hours'),
}
for r0, r1 in [(2, 30), (2, 150)]:
    C[f'fibre_laws/crit_{r0}_{r1}.json'] = (H + 'fibre_laws/', f'`python3 -I -B lawcrit.py {r0} {r1} crit_{r0}_{r1}.json prove`', 'minutes')
C['fibre_laws/crit_2_150.txt'] = (H + 'fibre_laws/', '`python3 -I -B lawcrit.py 2 150 crit_2_150.json prove > crit_2_150.txt`', 'minutes')
for r0, r1 in [(2, 150), (151, 300), (301, 500), (501, 700), (701, 850), (851, 1000)]:
    C[f'fibre_laws/crit_{r0}_{r1}_nolaw5.json'] = (H + 'fibre_laws/', f'`python3 -I -B lawcrit.py {r0} {r1} crit_{r0}_{r1}_nolaw5.json nolaw5 prove`', 'hours' if r1 > 300 else 'minutes')
    C[f'fibre_laws/crit_{r0}_{r1}_nolaw5.txt'] = (H + 'fibre_laws/', f'`python3 -I -B lawcrit.py {r0} {r1} crit_{r0}_{r1}_nolaw5.json nolaw5 prove > crit_{r0}_{r1}_nolaw5.txt`', 'hours' if r1 > 300 else 'minutes')
def size(n):
    return f'{n/1e6:.1f} MB' if n >= 1e6 else f'{round(n/1e3)} KB'
rows = []; seen = set(); miss = []
for rel, n, h in items:
    key = rel if rel.startswith('reviews/') else rel
    if key in seen: continue
    seen.add(key)
    if key not in C: miss.append(key); continue
    folder, cmd, t = C[key]
    rows.append(f'| `{folder}{key.split("/")[-1]}` | {size(n)} | `{h}` | from `{folder}`: {cmd} | {t} |')
assert not miss, miss
head = ('**Added on 8 December 2026 (UTC), release 0.9.2** (written with Claude (an AI model), the integrator INT010 for the candidate first '
 'called 0.10.0, rewritten by R092; not read by a person). The surface W (tier D): programs in `experiments/exceptional_locus/surface_w/`, '
 'the research record in `history/surface_w_2026-12-08/`. CI reruns the checks of `check_surface_w.py` (C1, C2 in `quick`; C3, C4 in '
 '`research.yml`\'s job `surface-w`) and `check_review_texts_applied.py`; what else to rerun for each row, with its time, is the table '
 '"How to rerun" of `experiments/exceptional_locus/surface_w/README.md`. Every other committed output of those folders and of '
 '`reviews/checks/closure/`, `r3c/`, `rev010a/`, `rev010b/` is class B and is not rerun by any job. Committed compressed (`xz -9`; `xz -dk` '
 'restores them byte for byte): `' + E + 'degenerate_dm/certify/batch_results.jsonl.xz`, `' + E + 'degenerate_dm/allclass/box_known.jsonl.xz`, '
 '`' + H + 'degenerate_dm/cm1/step1_r40.json.xz`, `' + H + 'congruent/cong/fibre_close_0.jsonl.xz`, `fibre_close_1.jsonl.xz`. '
 'The outputs below are named by the reports but not committed (too large, or not needed to rerun a released row); each with its full '
 'sha256 as the research wrote it and the command that writes it, run from the folder named (where the research did not record an '
 'argument, the row says so). Paths are those of 0.9.2; the candidate\'s paths are in `history/MOVED_IN_0.9.2.tsv`.')
out = head + '\n\n| File | Size | sha256 | Command | Time |\n|---|---|---|---|---|\n' + '\n'.join(rows) + '\n'
p = sys.argv[1].rstrip('/') + '/docs/OUTPUTS.md'   # the repository
t = open(p, encoding='utf-8').read()
a = t.index('**Added on 8 December 2026 (UTC), release 0.10.0**')
t = t[:a] + out
t = t.replace('`scan-15000` and (0.10.0) `surface-w`', '`scan-15000` and (0.9.2) `surface-w`')
open(p, 'w', encoding='utf-8').write(t)
print(len(rows), 'rows')
