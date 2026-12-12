# Karttunen's convolution conjecture for fourth-power-free divisors

**Authors:** Haobo Ma, Wenlin Zhang

We give a generating-function proof of the conjecture in the Formula section of OEIS A252505 (Antti Karttunen, 14 May 2025, revision 47): A252505(n) = sum_{d|n} A018892(d) A378214(n/d) for every positive integer n. This decomposition also gives proofs of both convolution conjectures in A369255 and an analogue for divisors free of mth powers for every m >= 2.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24877887](https://doi.org/10.5281/zenodo.24877887)
- Concept DOI: [https://doi.org/10.5281/zenodo.24877886](https://doi.org/10.5281/zenodo.24877886)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [oeis-a252505-fourth-power-free-convolution](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a252505-fourth-power-free-convolution?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Karttunen's convolution conjecture for fourth-power-free divisors. Mathesis, version 2. https://doi.org/10.5281/zenodo.24877887

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/Arith/Divisors/OeisA252505FourthPowerFreeConvolution.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/Arith/Divisors/OeisA252505FourthPowerFreeConvolution.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/Arith/Divisors/OeisA252505FourthPowerFreeConvolution.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/Arith/Divisors/OeisA252505FourthPowerFreeConvolution.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
