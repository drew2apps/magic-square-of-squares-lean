# roadmap-g: Roadmap G of the long-running session (run 6; not counted)

Written with Claude (an AI model) for this project (agent i17c, run 17, 30 November 2026). Added in run 17 so that every folder of
`experiments/` has a README; the files of this folder are unchanged.

**What.** Four parts, each with its `NOTES.md` and the session's `REPORT_G<n>.md`: `g1/` a stress test of the four-class reduction on 340,000 random ratios to `m = 10⁹` with an exact local test at odd primes (no survivor); `g2/` which primes empty the four-class set (test 6 of `docs/COMPLETE.md` §7 answered no); `g3/` the census of the two degenerate types for `11000 < m ≤ 14000`; `g4/` a search for points on the square-type curves to `m ≤ 20,000` (numerical, not a certificate). **Tier.** D; not counted. **LEDGER.** Tier D rows "Random ratios to `m = 10⁹`: no survivor", "Test 6 of `COMPLETE.md` §7 answered no", "Degenerate types, `11000 < m ≤ 14000`" and the search row after it. **CI.** The job `descents` reruns the exact local test with its controls and two ranges of the stress test (with review x6's checks, `reviews/checks/x6/`).
