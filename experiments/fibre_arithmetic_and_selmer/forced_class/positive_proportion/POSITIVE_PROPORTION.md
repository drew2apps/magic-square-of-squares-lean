Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (the "wall" session); source file `r30/proportion/POSITIVE_PROPORTION.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph, except one note marked "[INT31b, REF091 item 13: …]". Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Positive proportion by partner classes: the exact statement, the route, and where it stops

AI-written and unreviewed. This is a proof outline, not a proof. Status words are no stronger than what is shown.

## Statement

**Count.** For X ≥ 2, let 𝒯(X) be the number of tier-A partner classes {m : n both odd, R : S opposite parity} with
N := (m² + n²)/2 = R² + S² ≤ X and N not a square. "Tier A" means that both members pass the census's tier-A tests;
by fullSquares_partner a closure of either member closes the class (PROOF.md §10.3). Let 𝒯_B(X) be the number of these
classes in Theorem B's family F with s ≡ 4 (mod 8), where (r, s) is the OP member.

**Proposition P (outline).** 𝒯_B(X) / 𝒯(X) → κ_B > 0 as X → ∞, with

    κ_B = ½ · Π_{p ≡ 5 (8)} (p² − 1)/(p² + 1) · ρ₂,

where ρ₂ is a 2-adic correction factor (defined in Step 4). Step 4 shows ρ₂ = 1, which gives κ_B = 0.4533. The numbers
agree:
- odd–odd survivors with m ≤ 32,000 show 0.4536 against ½Π = 0.4533;
- the conductor's count of OP survivors whose partner Theorem B closes is 45.4%. [INT31b, REF091 item 13: the 45.4% is the same count, 22,970 / 50,643, read from the other member of each partner class (over the opposite-parity survivors whose odd partner has m + n ≤ 32,000): not a second observation]

**Corollary (outline).** A positive proportion of tier-A partner classes, ordered by N, have no `FullSquares`
solution (Corollaries 2 and 4). The same holds for B′ (κ ≈ 0.0225 more) and for the OP analogue (κ ≈ 0.0445 more),
once their remaining local places are proved (OP_ANALOGUE.md).

The ordering is by N. Ordering by height max(m, n) instead adds a sector condition on arg(r + is); see Step 5.

## Route

Work in ℤ[i]. A class corresponds to the primitive π = r + is with r odd and s even, up to units and conjugation, with
N(π) = N. The census conditions are of three kinds:
- **(a) prime support:** primes ≡ 3 (mod 4) never occur; primes ≡ 5 (mod 8) only to even powers (tier A) or not at all (F).
  Primes ≡ 1 (mod 8) are unrestricted.
- **(b) congruence conditions:** m/n mod q is outside the class table for each of the 34 primes q of modp_classes.txt;
  m² + n² is a square mod 7, 17, 31 and 47; cond8 and cond32; s ≡ 4 (mod 8). Each is a condition on π modulo a fixed
  ideal 𝔪 = 2^k · Π q.
- **(c) N not a square:** the squares are O(X^{1/2+ε}) and negligible.

**Step 1 (Selberg–Delange with frobenian support).**
- Let g be the multiplicative function on ideals of ℤ[i] that is 1 on primes over p ≡ 1 (mod 8) and 0 on primes over
  p ≡ 5 (mod 8), and similarly with even-power weights for tier A.
- Its Dirichlet series is ζ_{ℚ(ζ₈)}(s)^{1/2} times a holomorphic, non-vanishing factor near s = 1. The degree-1 primes
  of ℤ[i] over p ≡ 1 (mod 8) have Dirichlet density ½ among the prime ideals of ℤ[i].
- So Σ_{N𝔞 ≤ X} g(𝔞) ~ C X/(log X)^{1/2} (Selberg–Delange; Serre 1976, Odoni). The tier-A weight has the same
  exponent ½, because the ≡ 5 (mod 8) primes enter only through convergent even-power factors.
- So both 𝒯 and 𝒯_B are ≍ X/√log X, and their ratio is a ratio of Euler products. This is where
  Π_{p≡5(8)} (p²−1)/(p²+1) comes from.

**Step 2 (primitivity).** Restrict to primitive π (no rational integer factor). This changes each count by the same
convergent Euler factor at primes ≡ 1 (mod 8): only π π̄ = p is excluded. It cancels in the ratio.

**Step 3 (congruence conditions).**
- Twist by Hecke characters ψ of ℤ[i] modulo 𝔪. The twisted series is ζ-free near s = 1 unless ψ is trivial on all
  degree-1 primes over p ≡ 1 (mod 8).
- For 𝔪 coprime to 2, such ψ factor through Gal(ℚ(ζ₈)/ℚ(i)), so they are trivial on (ℤ[i]/𝔪)^×. Hence the conditions
  at the 34 odd primes are independent of the prime support, and their local densities cancel between 𝒯 and 𝒯_B.
  The same holds for the mod 7, 17, 31, 47 square conditions.

**Step 4 (the sign s ≡ 4 mod 8, and the factor ρ₂).**
- On π with all prime factors ≡ 1 (mod 8), normalised with s ≡ 0 (mod 4), χ(π) = (−1)^{s/4} is multiplicative. It is
  additive mod 8 by the lemma of PROOF.md §9.
- On a prime it equals (2/p)₄ (Gauss). The primes p ≡ 1 (mod 8) with (2/p)₄ = ±1 each have density 1/8 among all
  primes (Chebotarev in ℚ(ζ₈, 2^{1/4})).
- So Σ g(π)χ(π) N(π)^{−s} has exponent ¼ − ¼ = 0 at s = 1, the twisted sum is o(X/√log X), and the sign is
  equidistributed. This gives the ½.
- ρ₂ is the conditional density of the tier-A 2-adic conditions given F and s ≡ 4 (mod 8), divided by their
  unconditional density.
- **It equals 1.** The tier-A tests at 2 are cond8 and cond32, from gen_census1000.py `closed()`. No modp_classes
  prime is 2; the smallest is 7.
  - Enumerating r odd and s even mod 256 (check_rho2.py, rho2.txt) shows that a class fails the 2-adic tests, on
    either member, exactly when s ≡ 2 (mod 4).
  - When 4 | s, cond32 never fires on the odd member m = r + s, n = |r − s|: m and n land in the same one of
    {±1}, {±3} mod 8.
- So the tier-A condition at 2 is exactly N ≡ 1 (mod 8), i.e. π lies in the subgroup H of classes with norm ≡ 1 (mod 8).
- Every product of primes ≡ 1 (mod 8) (and of squares of primes ≡ 5 mod 8) lies in H automatically. The sign
  s ≡ 4 vs 0 (mod 8) is equidistributed within H by the character argument above.

**Step 5 (ordering by height).**
- Ordering by m ≤ H instead of N ≤ X restricts arg π to a sector that depends on the class (m = r + s or the larger of
  r, s).
- Equidistribution in sectors needs Hecke Größencharacters ψ_k(π) = (π/|π|)^{4k} in Step 1. Their twisted series are
  holomorphic and non-vanishing on Re s = 1 for k ≠ 0, so the angular distribution is uniform, and the ratio is
  unchanged.

## Where it stops

1. **ρ₂ = 1** was settled this round by the finite check in Step 4. That removes the only non-standard input.
2. **Uniformity and error terms.** Steps 1, 3 and 4 use standard Selberg–Delange with finitely many twists. No uniformity
   in 𝔪 is needed because 𝔪 is fixed. Hence positivity of the lower density follows once Steps 1–4 are written out;
   none of this has been checked line by line.
3. **What it does not cover.** The recount's closure rates (88–95% of classes, below) use computed pairings and
   PARI rank bounds class by class. There is no route from them to a density statement. Only the families with an
   explicit sign law (B, B′, the OP analogue) feed Proposition P.
4. **Prior art.** Selberg–Delange for frobenian multiplicative functions (Serre 1976, "Divisibilité de certaines
   fonctions arithmétiques"; Odoni) is classical. Results of exactly this type for 2-Selmer and Cassels–Tate
   statistics in families defined by Gaussian norms appear in the literature on 4-ranks and Rédei symbols. Xu
   arXiv:2609.03238 and Lei–Xu arXiv:2609.23419 were cited by the conductor; they were not re-opened this round, so
   no claim is made about how they compare.
