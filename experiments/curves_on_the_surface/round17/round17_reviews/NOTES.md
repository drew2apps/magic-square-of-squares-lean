Written by an AI model, not read by a person.

# NOTES: round17_reviews (four hostile reviews by AI sub-agents, 30 November 2026)

Each reviewer was a separate sub-agent that had not seen how the reviewed work was produced, was told to break
it, and worked with its own code. A review by an AI model is not a review by a person; tier D throughout.

| folder | reviewed | verdict | what happened to the corrections |
|---|---|---|---|
| `g3check_m3_proofs/` | `round17_m3_proofs/` (first version, 19 pages) | NOT BROKEN, 21 items (0 errors affecting M3-12, 3 not affecting, 10 gaps, 8 wording) | 20 applied by the author, 1 needed no change; the corrected version (22 pages) was not re-read |
| `g2check_m2u_families/` | `round17_m2u_families/` (first version) | NOT BROKEN, 11 corrections (0 errors affecting a theorem) | applied; item 4(ii) kept as a hypothesis; G2-9′ added afterwards is unreviewed |
| `g2bcheck_rank_one_routes/` | `round17_rank_one_routes/` (first version) | NOT BROKEN, 9 corrections | applied |
| `g1xcheck_tensor_scan/` | `round17_tensor_scan/` (first session, before its §8 to §10) | NOT BROKEN, 5 corrections + 1 for G1-7 (2) | recorded in the two folders' `NOTES.md`, not applied to the texts |

Each reviewed folder carries an unchanged copy of its review. The reviewers' scripts end with `# matches` where
they compare with a saved output; they were not re-run by the coordinator. Paths in the reviews of the form
`/tmp/...` are the sandbox locations at the time of the review (the reviewed folders are the ones of this
bundle); they are not paths of the repository. Not reviewed at all: `round17_genus1_bound/` as a whole,
`round17_contracted_locus/`, `round17_cuboid_scouting/`.
