#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

lean_names_check.py: every Lean declaration that LL5_NOTE.md and GUIDE_195_28.md name is looked up in the file the
documents give for it (a text search for "theorem NAME", "def NAME", ... at the start of a line; no Lean is run,
so this shows that the name is declared there, not that the file compiles or what the statement is).
It also checks that the `#print axioms` lines quoted by the documents are in the sources.

Run from the repository root:   python3 -I experiments/research-pairing/ll5_note_and_guide/lean_names_check.py
Pure Python; deterministic; under 1 second.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MS = "MagicSquareOfSquares/"
LR = "lean_rank/LeanRank/"

NAMES = {
    # ---- LL5_NOTE.md
    MS + "LocalLaw.lean": [
        "GSqF", "GSqPair", "g0", "g8", "gL", "gU", "Passes", "GSqF.conj", "GSqF.swap_two", "GSqF.of_sq_mul",
        "passes_swap", "passes_of_sq_mul", "passes_tau_iff", "gsq_integral", "gsq_int_of_gsqF", "GSqZ",
        "gsqZ_of_gsqPair", "passes_reduce"],
    MS + "LocalLawFive.lean": [
        "sqList25", "Ok25", "ok25_sq", "ok25_of_gsqZ", "OK5", "cert25_A1", "cert25_A2", "cert25_B1", "cert25_B2",
        "cert25_C1", "cert25_C2", "cert25_D1", "cert25_D2", "cert25", "unit25_inv", "sqclass25", "mul_unit25",
        "chart25", "gsqZ_scale", "g0_smul", "g8_smul", "gL_smul", "gU_smul", "ok5_of_scaled", "coprime_mod25",
        "sum_sq_zero_of_ok", "dvd_of_passes_five", "gsq5_lift", "ι5", "compP", "compM", "gsqF_of_comps",
        "form_gsq5", "EntryOk", "table5_ok", "table5_complete", "res25", "table5_length", "passes_five_of_dvd",
        "passes_five_iff", "passes_five_iff_minus", "passes_five_four_three", "not_passes_five_controls",
        "passes_two_five_iff"],
    MS + "LocalLawFiveTable.lean": ["W5", "table5", "table5_0", "table5_4"],
    MS + "LocalLawTwo.lean": ["passes_two_iff", "passes_two_iff_minus"],
    MS + "ClassHensel.lean": ["sq_lift", "gsq_of_two_roots", "not_pow_dvd_mul"],
    MS + "ClassLocal.lean": ["exists_sq_modEq_pow"],
    MS + "ClassPadic.lean": ["padic_gsq_of_forall"],
    # ---- GUIDE_195_28.md
    MS + "Defs.lean": ["IsMagic", "IsMSS"],
    MS + "G1.lean": ["DiagonalSquares"],
    MS + "G1Full.lean": ["FullSquares", "exists_coprime_squares_full"],
    MS + "G1Bridge.lean": ["IsMSS.fullSquares"],
    MS + "G1Relations.lean": ["partner_forms"],
    MS + "CensusLink.lean": ["exists_coprime_squares_full_abs", "class_195_28_of_fullSquares_abs"],
    MS + "CensusLocalStep.lean": [
        "boxesSqW", "sq_of_boxesSqW", "entryCls4", "forms_ne_zero", "cls_of_entryCls4", "Vb", "Vb_eq_gm",
        "Vb_eq_coords", "gsq_Vb", "gsq_Vb_class", "class_of_entryCls4", "e195", "e195_ok", "class_195_28",
        "norms5_of_full", "class_195_28_of_fullSquares"],
    MS + "CoverDescent.lean": [
        "GSq", "GSqP", "nrm", "P0", "P8", "PL", "PU", "exists_classes4", "line4", "exists_line4", "MasksOk",
        "candA", "candB", "keep8"],
    MS + "CoverDescentTable.lean": ["masks", "masks_ok"],
    MS + "SecondDescentIdentities.lean": ["quartic_b", "coords_quartic_b"],
    MS + "GaussDescent.lean": ["quartic_b_frey"],
    MS + "CensusPartners.lean": ["fullSquares_223_167"],
    LR + "RankZeroGen.lean": ["excludedAt", "realExcluded", "classesOf", "Cert", "Cert.classOK", "Cert.check",
                              "Cert.TablesOK"],
    LR + "RankZeroGenCurve.lean": ["curve", "RealizesTriple", "finrank_eq_zero_of"],
    LR + "RankZero195.lean": ["c_195_28", "heavy195", "excludedAt_of_fast", "c_195_28_light", "c_195_28_check",
                              "c_195_28_tables", "finrank_195_28", "frey_195_28"],
    LR + "SecondDescent195.lean": [
        "W₃", "Ep3", "base3", "cardp3", "red3_injective", "card_le_four", "pts", "points_195", "affine_195", "K",
        "ι", "EK", "σ", "σ_σ", "fixed_195", "minus_part", "hab_of", "curve_of", "hzz_of", "case_O", "case_final",
        "sq_of_neg", "case_T", "core_195"],
    LR + "CensusClosureMSS.lean": ["bd_bf_of_nodup"],
    LR + "NoMSS195.lean": [
        "fullSquares_195_28", "fullSquares_195_28_one", "fullSquares_195_28_neg_one", "core_195_sharp",
        "prelude_of", "step11", "no_mss_195_28", "control_195_28", "control_195_28_not_vacuous"],
    LR + "NoMSS195Final.lean": ["fullSquares_195_28", "no_mss_195_28", "points_195"],
}

# names used by the chain but declared outside the repository (M. Stoll's EllipticCurves; not in this tree):
# they must at least be *used* in the file named
USED = {
    LR + "RankZeroGenCurve.lean": ["fg_point_of_numberField"],
    LR + "SecondDescent195.lean": ["eq_zero_of_isOfFinAddOrder_of_red_eq_zero"],
}

AXIOM_LINES = {
    LR + "NoMSS195Final.lean": "#print axioms LeanRank.NoMSS195Final.no_mss_195_28",
    LR + "NoMSS195.lean": "#print axioms LeanRank.NoMSS195.no_mss_195_28",
    LR + "SecondDescent195.lean": "#print axioms LeanRank.SecondDescent195.core_195",
    LR + "RankZero195.lean": "#print axioms LeanRank.RankZero195.finrank_195_28",
    MS + "CensusLocalStep.lean": "#print axioms MagicSquareOfSquares.CoverDescent.class_195_28",
    MS + "CensusLink.lean": "#print axioms MagicSquareOfSquares.CoverDescent.class_195_28_of_fullSquares_abs",
    MS + "LocalLawFive.lean": "#print axioms MagicSquareOfSquares.LocalLaw.passes_five_iff",
}

KW = r"(?:theorem|lemma|def|abbrev|structure|instance|inductive)"

def main():
    ok = True
    tot = found = 0
    for f in sorted(NAMES):
        src = (ROOT / f).read_text(encoding="utf-8")
        missing = []
        for name in NAMES[f]:
            tot += 1
            pat = r"^(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable )*" + KW + r"\s+" + re.escape(name) + r"(?![\w.₀-₉'])"
            if re.search(pat, src, re.M):
                found += 1
            else:
                missing.append(name)
        print("%-52s %2d of %2d declared%s" % (f, len(NAMES[f]) - len(missing), len(NAMES[f]),
                                               "" if not missing else "  MISSING: " + ", ".join(missing)))
        ok = ok and not missing
    print("declarations found: %d of %d" % (found, tot))
    u = 0
    for f in sorted(USED):
        src = (ROOT / f).read_text(encoding="utf-8")
        for name in USED[f]:
            hit = name in src
            u += hit
            ok = ok and hit
    print("names from M. Stoll's library used in the files named: %d of %d" % (u, sum(len(v) for v in USED.values())))
    a = 0
    for f in sorted(AXIOM_LINES):
        lines = (ROOT / f).read_text(encoding="utf-8").split("\n")
        hit = AXIOM_LINES[f] in lines
        a += hit
        ok = ok and hit
    print("#print axioms lines present in the sources: %d of %d" % (a, len(AXIOM_LINES)))
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    hit = "ok = {'propext', 'Classical.choice', 'Quot.sound'}" in ci
    ok = ok and hit
    print("CI line \"ok = {'propext', 'Classical.choice', 'Quot.sound'}\" present in .github/workflows/ci.yml:", hit)
    nd = 0
    for f in sorted(NAMES):
        if f.startswith(LR) or "LocalLaw" in f or "CensusL" in f:
            for line in (ROOT / f).read_text(encoding="utf-8").split("\n"):
                if "native_decide" in line and "No " not in line and "no `native_decide`" not in line:
                    nd += 1
    print("lines with native_decide other than the docstring sentences 'No native_decide' in these files:", nd)
    ok = ok and nd == 0
    print("# matches" if ok else "# DIFFERS")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
