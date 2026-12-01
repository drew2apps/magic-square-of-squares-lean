import LeanRank.QuadCert809
import LeanRank.QuadCert861
import LeanRank.QuadCertD45241
import LeanRank.QuadCertDm1

/-!
# Forged claims for `QuadCert` (each must fail to elaborate)

Written by an AI model (k12, run 18); not read by a person.  Not part of the library: run with
`lake env lean scripts/QuadCertForge.lean`; every `example` below must produce exactly one error, at its own line,
and nothing else must.  The Python twin (`k12/forge_twin.py`, the generator's `check_cert`) refuses the same
certificates, at the sub-check named in each comment.
-/

open LeanRank.QuadCert MagicSquareOfSquares.E1Rank

-- F1 (check2): the survivor `(1, 809)` of 809 dropped: no test excludes that class.
example : ({ LeanRank.QuadCert809.cert with surv := [] } : QCert).check = true := by decide +kernel

-- F2 (checkBasic, check1): the 809 certificate read for the curve with `b + 1`.
example : ({ LeanRank.QuadCert809.cert with b := 286616173619549765 } : QCert).check = true := by decide +kernel

-- F3 (checkEta): `η_{92833}` of 861 with a wrong component (norm no longer `92833`).
example : ({ LeanRank.QuadCert861.cert with
    eta := [⟨1, 1, 0, 1, []⟩, ⟨17755657, 4189, -456, 1, [17755657]⟩, ⟨92833, 88, 292, 1, [13, 37, 193]⟩,
      ⟨1648310906281, 497595, 1183516, 1, [13, 37, 193, 17755657]⟩] } : QCert).check = true := by decide +kernel

-- F4 (check2): the Euler test at 409 with a residue map `s = 98`, `98² ≢ 2 (mod 409)`.
example : ({ LeanRank.QuadCert809.cert with
    T2s := [.cl 3 842156056, .cl 7 360924024, .eq 409 [98, 312], .cl 641 3941448, .re, .tM,
      .t4 809 614 4610572 3122952] } : QCert).check = true := by decide +kernel

-- F5 (checkMask): the square mask of `ℤ[√2]/128` emptied.
example : ({ LeanRank.QuadCert809.cert with mask := 0 } : QCert).check = true := by decide +kernel

-- F6 (checkSurv): two non-trivial survivors (the count `2 + #surv ≤ 3` would fail).
example : ({ LeanRank.QuadCert809.cert with surv := [(1, 809), (1, 3)] } : QCert).check = true := by decide +kernel

-- F7 (checkSurv): a trivial class with a wrong root (`2·1 ≠ 2·2²`).
example : ({ LeanRank.QuadCert809.cert with triv := [(1, 2, true)] } : QCert).check = true := by decide +kernel

-- F8 (checkBasic): normalisation prime `q₀ = 3`, which does not divide `D = 2`.
example : ({ LeanRank.QuadCert809.cert with q0 := 3 } : QCert).check = true := by decide +kernel

-- F9 (check1): the stage-1 tests dropped.
example : ({ LeanRank.QuadCert809.cert with T1s := [] } : QCert).check = true := by decide +kernel

-- F10: rank `0` claimed for the neighbouring curve `b + 1` from the 809 certificate (type mismatch).
example : Module.finrank ℤ (Wc (3729952748 : ℚ) 286616173619549765).Point = 0 :=
  LeanRank.QuadCert809.finrank_E809

-- F11 (check2): 861 without the Euler test at 17755657.
example : ({ LeanRank.QuadCert861.cert with
    T2s := [.cl 5 108807548577040992, .cl 7 77719677555029280, .eq 13 [5, 8], .cl 31 17549604609200160,
      .eq 37 [6, 31], .eq 193 [81, 112], .t4 241 64 9500071375141444 2257418020270560,
      .t4 1481 465 1545926537075684 367344863528160] } : QCert).check = true := by decide +kernel

-- F12 (check2): 861 without the two tests at `p ∣ a`, `p ∣ f` (241, 1481).
example : ({ LeanRank.QuadCert861.cert with
    T2s := [.cl 5 108807548577040992, .cl 7 77719677555029280, .eq 13 [5, 8], .cl 31 17549604609200160,
      .eq 37 [6, 31], .eq 193 [81, 112], .eq 17755657 [2297342, 15458315]] } : QCert).check = true := by
  decide +kernel

-- F13 (check2): 809 without the real place.
example : ({ LeanRank.QuadCert809.cert with
    T2s := [.cl 3 842156056, .cl 7 360924024, .eq 409 [97, 312], .cl 641 3941448, .tM,
      .t4 809 614 4610572 3122952] } : QCert).check = true := by decide +kernel

-- F14: a number that is not prime in `primes` (the only hypothesis left to the user).
example : ∀ p ∈ ([2, 9] : List ℕ), p.Prime := by
  intro p hp
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl <;> norm_num

-- F15 (check1): the norm test at the ramified prime 7 dropped from the certificate over `ℚ(√45241)`.
example : ({ LeanRank.QuadCertD45241.cert with T1s := [.eulC 13, .eulC 17, .eulC 229] } : QCert).check = true := by
  decide +kernel

-- F16 (checkTabs): the prime-power table of the certificate over `ℚ(i)` for `(601,7)`'s class with an empty mask.
example : ({ LeanRank.QuadCertDm1.cert with tabs := [(3, 9, 3, 0)] } : QCert).check = true := by decide +kernel

-- F17 (check2): that certificate's test `tP` pointing past the end of `tabs`.
example : ({ LeanRank.QuadCertDm1.cert with
    T2s := [.eq 5 [2, 3], .cl 11 1104993792, .eq 17 [4, 13], .cl 19 639733248, .tP 1] } : QCert).check = true := by
  decide +kernel
