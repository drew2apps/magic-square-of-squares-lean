#!/usr/bin/env bash
# Written with Claude (an AI model) for this project (DOCS, release 0.9.0).
#
# The quick check of a copy: plain Python 3, no packages, no network, under a minute.
#   bash scripts/checks/quick.sh            (from anywhere; it runs from the repository root)
# Each line below is also a step of CI's job `quick` (.github/workflows/ci.yml) (cited_files and topic_tables since 0.9.1's
# polish). What they check:
#   verify_manifest   every file has the SHA-256 listed in MANIFEST.sha256, and no file is unlisted
#   check_counts      the census counts stated in LEDGER.md and the other documents it reads agree with their sources
#   census_table      docs/CENSUS_TABLE.md is what the repository's data generate, byte for byte
#   check_tiers       the tiers of the results in its list, in the front documents and READMEs, agree with LEDGER.md
#   readme_numbers    the other counts of README.md, and (0.9.1) of the five pages its long sections moved to, against
#                     the files they come from
#   check_links       every relative Markdown link resolves; docs/MAP.md names every file it must
#   check_pins        every Python package CI installs is pinned once, in requirements.txt
#   check_sums        every folder checksum list (SHA256SUMS, *.sha256, MANIFEST.txt) holds for the files it names
#   lean_theorems     the theorem lists docs/LEAN_THEOREMS*.md are those of the Lean sources (and the one count)
#   find_result       the results index and its search script (positive and negative controls)
#   check_certs_1977  the 1977 line certificates of G1E's cross-check (tally, hashes, five planted faults)
#   second_routes     0.9.1: the census pairs with a second route by the forced-class sign laws (no count change)
#   topic_tables      0.9.1 (POL): the Results tables of the topic READMEs (and the summary of experiments/README.md)
#                     are what LEDGER.md gives (scripts/tools/topic_tables.py), with a planted tier flip refused
#   cited_files       0.9.1 (INT33): every repository file the papers of papers/ cite is at its path with its SHA-256 of
#                     5322aec (papers/CITED_FILES.tsv), with planted faults refused (a step of CI's job `quick` since the
#                     polish of 0.9.1)
#   surface_w_id      0.9.2 (INT010, R092): the identities of the surface W (LEDGER.md, section "The surface W", tier D) on random
#                     integers, with a planted sign error refused (experiments/exceptional_locus/surface_w/check_surface_w.py)
#   surface_w_ap      0.9.2 (INT010, R092): Theorem 1(d) (surface W)'s point counts against a_p of the congruent-number curve, the
#                     wrong twist refused
# It does not build Lean or rerun the mathematics: REPRODUCE.md, sections "Lean" and "Full".
cd "$(dirname "$0")/../.." || exit 2
fail=0
run() {
  local name="$1"; shift
  local t0=$(date +%s)
  if out=$("$@" 2>&1); then
    printf '%-18s OK    %3ss  %s\n' "$name" "$(( $(date +%s) - t0 ))" "$(printf '%s\n' "$out" | tail -1 | cut -c1-110)"
  else
    printf '%-18s FAIL  %3ss\n' "$name" "$(( $(date +%s) - t0 ))"; printf '%s\n' "$out" | tail -20; fail=1
  fi
}
P="python3 -I -B"
C=experiments/curves_on_the_surface/genus1_classification/run_1977/check_certs_1977.py
run verify_manifest  $P scripts/checks/verify_manifest.py
run check_counts     $P scripts/checks/check_counts.py
run census_table     bash -c "$P scripts/tools/census_table.py | cmp - docs/CENSUS_TABLE.md && echo 'docs/CENSUS_TABLE.md regenerated: equal'"
run check_tiers      $P scripts/checks/check_tiers.py
run check_tiers_ctl  $P scripts/checks/check_tiers.py --selftest
run readme_numbers   $P scripts/checks/check_readme_numbers.py
run readme_nums_ctl  $P scripts/checks/check_readme_numbers.py --selftest
run check_links      $P scripts/checks/check_links.py
run check_pins       $P scripts/checks/check_pins.py
run check_pins_ctl   $P scripts/checks/check_pins.py --selftest
run check_sums       $P scripts/checks/check_sums.py
run check_sums_ctl   $P scripts/checks/check_sums.py --selftest
run lean_theorems    $P scripts/tools/lean_theorems.py --check
run lean_theorems_r  $P scripts/tools/lean_theorems.py --root lean_rank/LeanRank --check
run lean_thm_ctl     $P scripts/tools/lean_theorems.py --selftest
run find_result      $P scripts/tools/find_result.py --selftest
run certs_1977       $P $C
run certs_1977_ctl   $P $C --negative
F=experiments/fibre_arithmetic_and_selmer/forced_class/check_second_routes.py
run second_routes    $P $F
run second_routes_c  $P $F --selftest
run topic_tables     $P scripts/tools/topic_tables.py --check
run topic_tables_c   $P scripts/tools/topic_tables.py --selftest
run cited_files      $P scripts/checks/check_cited_files.py
run cited_files_ctl  $P scripts/checks/check_cited_files.py --selftest
W=experiments/exceptional_locus/surface_w/check_surface_w.py
run surface_w_id     $P $W identities
run surface_w_id_c   $P $W identities --selftest
run surface_w_ap     $P $W ap
run surface_w_ap_c   $P $W ap --selftest
if [ $fail -eq 0 ]; then echo "quick: ALL OK"; else echo "quick: FAILED (above)"; exit 1; fi
