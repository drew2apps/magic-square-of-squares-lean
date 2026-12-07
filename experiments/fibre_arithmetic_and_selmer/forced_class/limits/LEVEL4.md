Written with Claude (an AI model), 6 December 2026 (UTC), research round r32 (the "wall" session); source file `r32/LEVEL4.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph, except: the separate AI review REV-L's replacement texts (reviews/review_revl.md) applied by INT31, each marked "[REV-L item k, applied by INT31]". Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# LEVEL4: a sign law one descent level up (the round's main risk)

AI-written (round 32, 6 December 2026) and **unreviewed**. Rounds 27–31 assumed true. This is the most speculative file
of the round: only §1 and §2 contain arguments; §3–§5 are conjectures and a plan. No novelty claim.

## 0. Results in one table

| statement | status |
|---|---|
| Prop. 4.1: on F⁺ classes with minimal Sel², the only level-4 test left is one sign σ₄ = ⟨c, ŝ0⟩ | proved, given standard facts on the Cassels–Tate pairing (§1) |
| Lemma 4.2: D_c has an explicit quartic model d·w² = g(p, q) over ℚ, explicit up to the constant β of R2.md Lemma H | proved (§2) |
| The level-4 field is the biquadratic field ℚ(√d, √(Nt)) | proved as a statement about the quartic (§2) |
| Conjecture L4: σ₄ = ρ₄(d) · Π (Rédei-type symbols in t), frobenian in t for fixed d | conjectured (§3) |
| Conjecture L4p (N = p prime): σ₄ is an Artin symbol of t in a fixed degree-8 field attached to p | conjectured (§3) |
| Conditional gain: κ ≈ 0.57–0.61 if L4 holds and σ₄ is equidistributed | heuristic (§4) |

## 1. What is left to test at level 4

Let F⁺ be the tier-A classes where Theorem B gives ⟨c, s0⟩ = +1 (s ≡ 0 mod 8 in r31's notation; share 0.4533 of κ's
denominator). Call a class **minimal** if Sel²(E′) = δ(E′[2]) + ⟨c, s0⟩ (dimension 4).

**Proposition 4.1.** On a minimal F⁺ class:
1. c and s0 both lift to Sel⁴(E′).
2. The class c is the class of a rational point only if σ₄ := ⟨c, ŝ0⟩ = +1, where ŝ0 ∈ Sel⁴ is any lift of s0 and
   ⟨·,·⟩ is the Cassels–Tate pairing between Sel² and Sel⁴ (FSS "yoga", §§3–5).
3. σ₄ does not depend on the lift ŝ0.

*Proof.* The Cassels–Tate pairing on Sel² is alternating for elliptic curves (Poonen–Stoll; quoted). So ⟨c, c⟩ = 1,
⟨s0, s0⟩ = 1, the torsion images pair trivially with everything, and ⟨c, s0⟩ = +1 on F⁺. Hence ⟨c, ·⟩ and ⟨s0, ·⟩
vanish on Sel², which is the condition for c and s0 to lie in the image of Sel⁴ (the exact sequence of the
Cassels–Tate pairing, FSS §3). If c = δ(P), its image in Ш is 0, so it pairs trivially with every element of Sel⁴,
including ŝ0. Two lifts of s0 differ by an element x of Sel² (pushed into Sel⁴), and ⟨c, x⟩ = 1 by the first part.
The lifts of the torsion classes pair trivially with c because they come from rational points. ∎

So on minimal F⁺ classes the entire level-4 information is one sign σ₄. A law for σ₄ of the same kind as Theorem B's
(−1)^{s/4} would close about half of these classes.

## 2. The quartic model and the level-4 field

**Lemma 4.2.** With ξ0, z0 from R2.md Lemma H (ξ0 = m f√d (m + f√d) β̄, z0 = 2w, N_K(β) = 2w², K = ℚ(√d)), put
θ = p + q√d and

    u + v√d = ξ0 θ²,   z = z0 (p² − d q²).

This parametrises the cone Q_s: u² − dv² = αz² over ℚ, and D_c becomes the genus-1 quartic

    d w² = u(p, q)² − γ z(p, q)²  =:  g(p, q),     g ∈ ℚ[p, q] homogeneous of degree 4.

*Proof.* N_K(ξ0θ²) = N(ξ0)N(θ)² = αz0²(p² − dq²)² = αz², so (u, v, z) lies on Q_s; the map θ ↦ (u : v : z) is the
standard parametrisation of a conic from one rational point (Hilbert 90). Substituting into the second equation of
D_c gives the quartic. ∎

**The level-4 field.** g = (u − √γ z)(u + √γ z) with γ = Ntn² ≡ Nt mod squares, and each factor is a binary quadratic
form whose coefficients lie in K(√(Nt)). So the second 2-descent on D_c (the 4-descent on E′) takes place over the
biquadratic field

    M = ℚ(√d, √(Nt)) = ℚ(√d, √t)   (N = d f²).

This matches the prompt's "second 2-descent over ℚ(√(c_i c_j))": c = (1, d, d), so c_i c_j ∈ {d, d²}, and the extra
√t comes from the root differences of E′. β enters only through ξ0, as at level 2.

## 3. Conjectures for σ₄

**What the structure suggests.** At level 2 the pairing became a product of Hilbert symbols (L, d)_v because the
Q_s term was a norm from K and the symbol was d. At level 4 the local terms are Hilbert symbols over M (or norm
residue symbols of order 4 over K) of the values of the factors of g at local points. The Q_s point ξ0 = γ0β̄ now
enters through the *splitting of the ideal (m + f√d)* in K (its norm is 2t, so it lies over the primes of 2t), and
through β. Symbols of the form "quadratic residue of an element of K modulo the primes above t" are spin-type symbols
in the sense of Friedlander–Iwaniec–Mazur–Rubin.

**Conjecture L4.** On minimal F⁺ classes with a fixed d,

    σ₄ = ρ₄(d) · ε₂(m, n) · Π_{q | t, q odd} [d, 2, q]^{v_q(t)},

where ρ₄(d) depends only on d (and β), ε₂ is a 2-adic factor (a ray class character mod a power of 2 in r + is), and
[d, 2, q] is a Rédei-type symbol: the Artin symbol of q in K(√2, √β)/K(√2) when (2/q) = 1, and a fixed residue
symbol otherwise. In particular σ₄ would be a frobenian function of t for fixed d.

**Conjecture L4p (prime N).** If N = p is prime (d = p, f = 1), then for minimal F⁺ classes σ₄ equals ε₂(r, s)
times the Artin symbol of t in the degree-8 field ℚ(√p, √2, √β_p), β_p ∈ ℚ(√p) of norm 2·□.

*Why this is the right first target.* For N = p, everything except β_p is a closed expression in r, s, and the field
is fixed by p. Candidates to compare numerically in the hardening round, in order: (a) the Artin-symbol form above;
(b) the octic symbol (2/p)₈ times (−1)^{s/8}; (c) a Scholz-type symbol (ε_p/q)₄ with ε_p the fundamental unit.
**None of these has been derived.**

## 4. What a law would add (heuristic)

If σ₄ is equidistributed on minimal F⁺ classes and independent of the level-2 data, the gain is
½ · 0.4533 · π0, where π0 is the limiting share of minimal classes among F⁺. Twist-family Selmer models
(Heath-Brown; Swinnerton-Dyer; Kane) give positive limits for "no extra Selmer classes". By R2.md Theorem S (an outline, not proved; [REV-L item 6, applied by INT31]) the s_δ
classes do not count against minimality in the limit; classes built on the primes of t do. A plausible range is
π0 ≈ 0.2–0.4, so

    κ ≈ 0.5210 + (0.05 to 0.09) ≈ 0.57 to 0.61   (heuristic only).

An equidistribution proof for a frobenian σ₄ would be Chebotarev plus Selberg–Delange, as for Theorem P. A
spin-type σ₄ would need FIMR-style bilinear sums (Friedlander–Iwaniec–Mazur–Rubin; Koymans–Milovic), which are not
known to apply to this family.

## 5. Plan for the hardening round

1. Compute σ₄ numerically on minimal F⁺ classes with N prime, using a real 4-descent (Magma's or PARI's), and compare
   with L4p's candidates (a)–(c).
2. If one matches, derive it: evaluate the level-4 Cassels formula on the quartic model of Lemma 4.2 place by place,
   as r30 §7–8 did at level 2.
3. Then composite d.

## 6. What a referee must check

1. Prop. 4.1: the alternating property, and the Sel²/Sel⁴ exact sequence as used (quoted from Poonen–Stoll and FSS).
2. Lemma 4.2: the parametrisation and the identification of the level-4 field.
3. §3–§4 are conjectures and a heuristic; check that nothing downstream cites them as results.
