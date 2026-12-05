> Integrator's note (I25, release 0.8.5): written by an AI model (an outside AI session), not read by a person; copied unedited below this note (received file sha256 a6e1c03ba0b64150…).

# Addendum — Drew's feedback on the A–F research (3 Dec 2026)

Drew's feedback, received 3 Dec 2026 with an updated wall doc
(`workspace/user/files/Magic_squares_of_squares_past_the_wall-d366f7ce.md`,
Dec 4, 2026). This addendum corrects
`blockers-A-to-F-research.md` (pin 0f3cc52). Nothing in the original report
was edited; corrections live here.

## Drew's own mistake — the six hard rows (matters most)

All six hard on-locus rows already have tier-D closures in the repo's
"another closure" column (since 0.8.2), which the conductor missed when
briefing the moonshot agent and the long runner:

- (11165,7548), (12204,9853), (13899,1180): closed by X9's second descent
  at their twice-square partner ratios.
- The other three: closed by the earlier (run-7) Demjanenko–Manin chain.
- The reviewer found the partner closures "hold with gaps" (tier D).

Consequence, per Drew: recent row work, including the other session's row 3,
gives a second, independent proof of rows already closed — not new closures.
Value remains, but closing the remaining rows is now **hardening, not
research**. The wall doc now says this. **Row work is deprioritised,
including the row-3 Chabauty step** — still worth finishing if Magma comes
back, as a cleaner second proof.

Independently verified at d477b59 (3 Dec 2026, by git grep, not by the
research lanes): the "another closure" column exists
(`experiments/census-extended/CENSUS_EXTENDED.tsv` header, README, and
`build_table.py`); `LEDGER.md:185` states each of the six rows open in the
table has a computed closure elsewhere, the three X9 closures "hold with
gaps, step 3 by one program per ratio", tier D, not counted. The research
report's "all six hard rows are OPEN at the pin" verdict is therefore
superseded for the extended census as a whole: open *in the table's main
route*, closed-with-gaps *in the another-closure column*. The B
reclassification (hardening) follows.

## Accepted by Drew (doc updated)

- A: a uniform theorem is unlikely as stated. First step: write E_08's
  Selmer matrix M(m,n) explicitly; cheap and decisive.
- C: Salberger's bound is for non-singular surfaces in P^3 and does not
  carry over without new geometry. What would need removing is the rational
  curves, not genus-2 curves. (Updated doc: sharp bound B^(3/sqrt(d));
  only B^(2+eps) follows directly for V; near B^(3/8) needs a projection
  to P^3, a determinant argument for its singular image, and the rational
  curves in that embedding.)
- Naming clash: "Theorem D" already names a different repo statement, and
  the moonshot agent's "L5" is not the repo's. Both to be renamed before
  release. (Updated doc adds: density theorem is Loughran–Smeets Thm 1.2
  given Delta = 1/2; "Not the repo's Theorem D (a class-descent
  statement); rename before release.")
- No v0.8.4 tag: release_0_8_4.sh has not been run yet. Run once CI is
  green on d477b59, as before. (Checked 3 Dec: no file with "release" in
  its name exists in the repo tree at d477b59; the script, if it exists,
  is not in the repo. Tagging held pending a CI-green check and Drew's
  go-ahead — no tag or push was made.)

## Where Drew says the research was wrong (conceded; recheck ordered)

1. **Degree 2^8, not 2^6.** Drew: 64 is the degree of V in P^8; the map
   to P^2 is given by quadrics, so its degree is 4 x 64 = 256 = 2^8.
   Directly: a general point has 2^9 sign choices, 256 once x is
   identified with -x. The research's "loose phrasing / degree-64 2^6-cover"
   correction is withdrawn pending recheck against Auel–Singer's
   Theorem 1. Recheck ordered (primary text, read directly).
2. **Br(U) dead for rational points too.** Drew: by Harari's formal lemma,
   classes ramified along the boundary impose no condition; classes
   extending over the resolution give no obstruction because of local
   points near the degenerate squares. It would only matter for integral
   points. The research's "Br(U) still open" leg is withdrawn pending
   recheck against Harari's formal lemma (primary/authoritative source,
   labelled).
3. **Geometric half done at tier D.** Lang's exceptional set contains only
   curves of genus 0 and 1, so genus 2 is not part of it. Drew's wording
   now says "done at tier D". The research's "geometric half isn't done
   because genus 2 isn't" objection is withdrawn on this ground; the
   remaining question is the tier-D status of the genus-0/1
   classifications, not genus 2.

## What Drew directed next

- **Top priority (the research's own cheapest experiment):** write E_08's
  Selmer matrix M(m,n) and compute the 20 j-invariants j(t). If M does not
  simplify on any subfamily, A is dead and work stops there. (Ordered;
  see the Selmer-matrix report when it lands.)
- **Two quick checks before building on either point:** (a) the 2^8
  degree against Auel–Singer Theorem 1; (b) Harari's formal lemma against
  the Br(U) claim. (Ordered with the Selmer work.)
- **Re-pin to 0.8.4 once tagged.** Held: CI-green check + Drew's explicit
  go-ahead still outstanding at the time of this addendum.
- **Unreleased notes:** Drew packaged them with a README at
  `~/rh-replay/mss/scratch/for_agents_lr23/unreleased_notes_20261204.tgz`
  and left sharing to Muse's call. **That path does not exist in this VM**
  (no `~/rh-replay` at all; verified 3 Dec 2026). The notes were NOT
  read and no conclusion in the research rests on them. Drew needs to
  upload the bundle (or its files) into this workspace for the research
  to use them. Until then, doc claims resting on the notes remain
  conductor-reported, unverified.
- **Updated ranking (wall doc, revised 4 Dec):** A first as the explicit
  Selmer-matrix computation, together with F's cheap check of the 20
  j-invariants and generic ranks. B mostly hardening. E next only if a
  counterexample hunt is wanted. C and D new work with no arithmetic
  shortcut. Rest of F a long shot.

## Status words

The research report remains tier D, AI-written, not read by a person.
This addendum is likewise AI-written from Drew's feedback and the
verifications noted above, not read by a person.
