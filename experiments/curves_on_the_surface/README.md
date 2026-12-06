Written with Claude (an AI model) for this project.

# `experiments/curves_on_the_surface/`: curves on the surface of 3×3 magic squares of squares

Added in 0.9.0, when `experiments/` was regrouped by topic; the paths in this folder's notes and programs were updated to the new layout (the old paths: [docs/MOVED_IN_0.9.0.md](../../docs/MOVED_IN_0.9.0.md)). Labels used here (tiers, result names such as G1E or M3-12, agent and review ids such as z15 or REV25-A, run numbers) are explained in [docs/GLOSSARY.md](../../docs/GLOSSARY.md).

Research rounds 16 and 17 (the curves of genus 0, Theorem M3-12, and the regular symmetric differentials), the degree bound for curves of genus 1 (G1-B, tier D), the classification of the curves of genus ≤ 1, G1E (tier C, with its hardening H1, the 1977 line certificates and the independent programs), and the work toward genus 2 (partial; stopped on 4 December 2026; tier D). The tiers are those of `LEDGER.md`, sections "Round 16", "Round 17", "Genus 1 (run 20)", "Genus 1, the classification" and "Genus 2". Nothing here changes a census count.

**Pinned files (0.9.0).** `genus1_classification/g1e_lib.py` and `p6_sage.py` name the tensor file by the absolute path of the machine G1E ran on and are pinned by every certificate: run them through `genus1_classification/g1e_run.py`, which reads that path from `g1e_lib.py` and replaces it in memory. `genus1_classification/sym_driver.sh` (the driver of the symbolic check, listed in that folder's `MANIFEST.txt`) also keeps the machine paths of the session that ran it: to run it here, change its `cd` and `PY` lines in a copy. Some scripts of `round16_moonshot/` find the repository one folder short of its root, as they did at 0.8.5 (written for another layout); they were rewritten by path only.

| Folder | What (from its README) | Tier | Until 0.8.5 |
|---|---|---|---|
| [`genus1_bound/`](genus1_bound/README.md) | Curves of genus 1 on the resolved surface `Ṽ`: a degree bound, the low degrees, and the 16 curves over the centre line | D, not counted. | `experiments/genus1_bound/` |
| [`genus1_classification/`](genus1_classification/README.md) | The curves of geometric genus ≤ 1 on the resolved surface `Ṽ`: the classification G1E (tier C) | C (since the review REV25-A, 4 December 2026), not counted. | `experiments/genus1_classification/` |
| [`genus2/`](genus2/README.md) | Toward curves of genus 2–4 on `Ṽ` (agent g2, 2–4 December 2026): **partial; stopped on 4 December 2026; not a theorem**; since 0.9.0 `tierC/`: the low-degree exclusions ([`tierC/low_degree/`](genus2/tierC/low_degree/README.md)) and Theorem 9.6, `H⁰(Ṽ, S²Ω) = 0` and `H⁰(Z, S²Ω_Z) = 0` ([`tierC/thm96/`](genus2/tierC/thm96/README.md)), with written proofs | D; `tierC/`: C since 0.9.0, passed by 0.9.0's hostile review REV09-T, a separate AI review | `experiments/genus2/` |
| [`round16_moonshot/`](round16_moonshot/README.md) | research round 16, "the moon shot" (research session, 29–30 November 2026) | C (M3-12), D (MAP.md) | `experiments/research-pairing/round16_moonshot/` |
| [`round17/`](round17/README.md) | research round 17, "after the census: the surface, and the exceptional locus in families" (30 November 2026) | D (MAP.md) | `experiments/research-pairing/round17/` |
