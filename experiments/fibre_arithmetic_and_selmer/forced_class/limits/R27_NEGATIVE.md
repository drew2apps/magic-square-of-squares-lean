Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (the "wall" session); source file `r27/item4/NOTE.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Item 4: negative results (one note)

AI-written (Claude), unreviewed. Nothing here has been checked by a person. Status words are kept to what the
scripts show. Material is from round 26 (Dec 5, timebox_dec5/ct_obstruction/NOTE2.md and NOTE3.md); the parts
marked "rechecked" were rerun for this tarball on Dec 5–6, 2026.

Notation: m > n ≥ 1 coprime, b = m² + n², E′ = the repository's E_a, c = (1, 2b, 2b) ∈ Sel²(E′) at edge-norm
ratios (item 1), D its 2-covering z0² = n²X + m², z1² = m²X + n², z2² = 2b(X+1).

## 1. The class c is not always obstructed: a rational point at 143:28 (rechecked)
At m:n = 143:28 (b = 21233 = 17·1249, m odd, 4 | n, so the edge-norm law holds), X = 5217/37249 = 5217/193²
makes n²X + m², m²X + n² and 2b(X+1) all rational squares (check_143_28.py, exact arithmetic). So D(Q) ≠ ∅,
c is the image of a rational point of E′, and ⟨c, s⟩ = 1 for every s ∈ Sel²(E′). Consequence: no argument that
uses only c can rule out every law ratio; the E′ route closes a ratio exactly when c lies in Sha(E′)[2] and is
detected at level 2. In round 26 (ceil2.out, 120 admissible ratios m < 1000): pairing closes 75, Sha shown by exact
rank 11, class realised 1 (143:28), undecided 33.

## 2. No étale-cover finiteness at exponent 2: q(T) = 0 for the tuple torsor (not rechecked)
The (Z/2)⁴ tuple torsor T → S (the repository's descent) is étale; over Q(i) it is the exponent-2 abelian cover of
P¹×P¹ branched on ten (1,1)-graphs. By Pardini's formula q = Σ_χ h¹(P¹×P¹, L_χ⁻¹) over nontrivial characters χ,
and h¹(O(−a,−b)) = 0 when a, b ≥ 1 (Künneth). Round 26 found every L_χ of bidegree ≥ (1,1), so q(T) = 0: T has
no Albanese map and Faltings on curves in Alb(T) gives nothing. Argument as recorded in round 26; the per-character
bidegrees were not recomputed this round.

## 3. No fibration onto a hyperbolic orbifold curve among small pencils (rechecked)
Searched every pencil of bidegree (1,1), (2,1), (1,2), (2,2), (3,1), (1,3), (3,2), (2,3), (4,1), (1,4) spanned by
products of branch curves (arr2.py; arr.py lists the planes of the arrangement). A fibration S → C onto an orbifold
curve with Σ(1 − 1/mᵢ) > 2 would give finiteness off the fibres by Chevalley–Weil plus Faltings. Best found:
Σ(1 − 1/mᵢ) = 1.5 with multiplicities (2, 2, 2), e.g. the (2,2) pencil ⟨g0·g0b, g8·g8b⟩ ∋ l1·l2·l3·l4 (this is the
pencil ⟨F0, F8⟩ ∋ F4; F0 + F8 = F4/2 and L + U = 2F4). Spherical, so no conclusion. The search is limited to pencils
spanned by products of branch curves; it does not exclude other fibrations.

## 4. Invariants of the G1 surface S (partly rechecked)
S is the (Z/2)⁵ cover of P¹×P¹ branched on F0, F8, L, U, F4. Abelian-cover formulas (round 26): q = 0, p_g = 111,
K² = 576, so S is of general type. Rechecked: the branch arrangement has 44 double points and 16 ordinary triple
points and no tangencies (sing.py; "points by number of components through: {2: 44, 3: 16}"), giving 64 A1 points.
Prior art (repository PRIOR_ART.md, Auel–Singer arXiv:2609.09351): the nine-line model Ṽ has q = 0 and π1 = 1, so no
étale cover or Albanese map exists at all; this note's q(T) = 0 is a special case of that.

## What these rule out, together
Using only c on E′ (§1), an exponent-2 étale cover (§2), or a small pencil (§3) cannot finish the problem
unconditionally. Round 26's reading, unchanged: a proof for every ratio is Bombieri–Lang (or non-density of V(Q))
for a simply connected surface of general type, for which no method is known.

## Files
- check_143_28.py: exact check of the 143:28 point. Usage: python3 -I check_143_28.py (under 1 s).
- sing.py → sing.out: singular points of the branch arrangement (about 7 s; needs sympy).
- arr.py → arr.out, arr2.py → arr2.out: pencil search (under 1 s and about 32 s; need sympy).
  sing.py, arr.py, arr2.py are copied unchanged from round 26.
