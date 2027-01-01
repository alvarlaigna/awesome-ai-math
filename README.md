# Awesome AI Math

[![Validate data](https://github.com/alvarlaigna/awesome-ai-math/actions/workflows/validate.yml/badge.svg)](https://github.com/alvarlaigna/awesome-ai-math/actions/workflows/validate.yml)
[![Website](https://img.shields.io/badge/website-live-0b6bcb)](https://alvarlaigna.github.io/awesome-ai-math/)
[![License](https://img.shields.io/badge/license-MIT-1a7f37)](LICENSE)

> A curated, evidence-based index of AI-assisted mathematical discovery, formal proofs, and open problem resolutions by frontier AI systems.

2026 marked an inflection point for AI-assisted mathematics. Beyond competition mathematics, frontier AI systems began producing proposed solutions to longstanding open research problems, including Millennium Prize Problems, alongside large-scale machine-verified formalizations. This repository tracks these developments, their supporting evidence, verification status, and independent assessment.

See [`METHODOLOGY.md`](METHODOLOGY.md) for how results are classified and [`CORRECTIONS.md`](CORRECTIONS.md) for corrections and disputed results.

Live searchable index: https://alvarlaigna.github.io/awesome-ai-math/

The complete, machine-readable dataset (<!-- begin:count -->124<!-- end:count --> records) lives in [`data/results.json`](data/results.json). The tables below are generated from it. A record is not always one distinct discovery: some cover several papers, and some problems were solved independently by more than one group.

The Verification column describes what a proof assistant has checked, not whether the mathematics has been reviewed by experts:

- Rechecked: fully formalized, and an independent group repeated the check. The check covers the formal statement, not whether it says what the paper claims.
- Verified: fully formalized.
- Conditional: the formal proof is complete, but assumes other mathematical results.
- Partial: only part of the result is formalized, or some solutions in a collection are not fully formalized.
- None: no proof in a general-purpose proof assistant. Computer searches and symbolic engines are described in the dataset notes.

Most results are preprints or announcements. DOI links identify a publication; they do not certify the claim.

## Contents

- [OpenAI](#openai)
- [Anthropic](#anthropic)
- [Google DeepMind](#google-deepmind)
- [Axiom Math](#axiom-math)
- [Meta](#meta)
- [Other Labs & Collaborations](#other-labs--collaborations)
- [Excluded](#excluded)
- [Not Listed Yet](#not-listed-yet)
- [Comparison](#comparison)
- [Methodology](#methodology)
- [Corrections](#corrections)
- [Contributing](#contributing)
- [License](#license)

## OpenAI

[`openai/math`](https://github.com/openai/math): 821 manuscripts across 386 result families (December 31, 2026), with about 42% of top-line results formally verified in Lean. The table is a selection: families that outside mathematicians have rechecked or explained in a paper, families for which OpenAI published the model's reasoning, and widely known problems. The full index is in [`CONTENTS.md`](https://github.com/openai/math/blob/main/CONTENTS.md).

<!-- begin:OpenAI -->
| Result | Date | People / System | Verification | References |
|---|---|---|---|---|
| Stable blow-up for unforced 3D Navier-Stokes (Clay alternatives A and B disproved) | 2026-12-31 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-IV-Stability-of-a-self-sustaining-cascade-December-28-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/388.md) |
| Grand Riemann Hypothesis and generalized Ramanujan conjecture for GL(n) | 2026-12-31 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/389.md), [recheck by Sutherland](https://math.mit.edu/~drew/arithmetic-tensor-curve/), [reading guide](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf) |
| Langlands reciprocity and functoriality for GL(n) over number fields | 2026-12-31 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/389.md), [recheck by Sutherland](https://math.mit.edu/~drew/arithmetic-tensor-curve/), [reading guide](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf) |
| Bloch-Kato conjecture on orders of vanishing | 2026-12-31 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/389.md), [recheck by Sutherland](https://math.mit.edu/~drew/arithmetic-tensor-curve/), [reading guide](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf) |
| Weak and strong cosmic censorship fail in vacuum | 2026-12-31 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/390.md) |
| Newtonian n-body problem: Simon's conjecture on almost-everywhere global motion | 2026-12-31 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/391.md) |
| The chromatic number of the plane is seven (Hadwiger-Nelson problem) | 2026-12-31 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-chromatic-number-of-the-Euclidean-plane-is-seven-December-9-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/158.md) |
| Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields | 2026-12-25 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/387.md), [recheck by Sutherland](https://math.mit.edu/~drew/full-bsd/) |
| Birch and Swinnerton-Dyer rank conjecture over Q | 2026-12-19 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/386.md), [recheck by Sutherland](https://math.mit.edu/~drew/openai-bsd/) |
| Finiteness of Tate-Shafarevich groups over number fields | 2026-12-19 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/386.md), [recheck by Sutherland](https://math.mit.edu/~drew/openai-bsd/) |
| Riemann hypothesis for elliptic curves over Q and their symmetric powers | 2026-12-19 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/386.md), [recheck by Sutherland](https://math.mit.edu/~drew/openai-bsd/) |
| Tate conjecture for divisors in positive characteristic | 2026-12-19 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/386.md), [recheck by Sutherland](https://math.mit.edu/~drew/openai-bsd/) |
| Beal's conjecture | 2026-12-14 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/385.md), [recheck by Sutherland](https://math.mit.edu/~drew/beal/) |
| Erdős-Mollin-Walsh conjecture on powerful integers | 2026-12-14 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf) |
| Extended Riemann Hypothesis for Dedekind zeta functions | 2026-12-12 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/384.md), [recheck by Sutherland](https://math.mit.edu/~drew/erh/) |
| abc conjecture (explicit bound) | 2026-12-12 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/383.md), [recheck by Sutherland](https://math.mit.edu/~drew/abc/) |
| Vojta's conjecture / Bombieri-Lang | 2026-12-12 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/383.md), [recheck by Sutherland](https://math.mit.edu/~drew/vojta/) |
| Effective Zilber-Pink for mixed Shimura varieties | 2026-12-12 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/383.md), [recheck by Sutherland](https://math.mit.edu/~drew/zilber-pink/) |
| Schanuel's conjecture | 2026-12-12 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/382.md), [recheck by Sutherland](https://math.mit.edu/~drew/schanuel/) |
| Mumford-Tate for abelian varieties | 2026-12-12 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/382.md) |
| Independence of odd zeta values | 2026-12-12 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/382.md), [recheck by Sutherland](https://math.mit.edu/~drew/leopoldt/) |
| Leopoldt's conjecture and the Gross-Kuz'min conjecture | 2026-12-12 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/382.md), [recheck by Sutherland](https://math.mit.edu/~drew/leopoldt/) |
| Exotic four-spheres (disproves the smooth Poincaré conjecture) | 2026-12-04 | internal model | Rechecked | [paper](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/381.md), [recheck by Sutherland](https://math.mit.edu/~drew/exotic4sphere/) |
| Matrix multiplication exponent = 9/4 | 2026-11-24 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/107.md), [constructive proof of the upper bound, arXiv:2610.28627](https://arxiv.org/abs/2610.28627) ([DOI](https://doi.org/10.48550/arXiv.2610.28627)), [exposition, arXiv:2611.09716](https://arxiv.org/abs/2611.09716) ([DOI](https://doi.org/10.48550/arXiv.2611.09716)) |
| Strongly polynomial linear programming | 2026-11-24 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/380.md), [exposition, arXiv:2612.02217](https://arxiv.org/abs/2612.02217) ([DOI](https://doi.org/10.48550/arXiv.2612.02217)) |
| VP differs from VNP | 2026-11-23 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf), [first paper](https://github.com/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/379.md) |
| Construction of four-dimensional Yang-Mills theory (no mass gap) | 2026-11-10 | internal model | Rechecked | [Lean proof](https://github.com/yang-mills-group/OpenAI-YM-20261028), [group assessment](https://github.com/yang-mills-group/YM) |
| Local smoothing, Kakeya, and Fourier restriction in all dimensions | 2026-10-26 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/079.md), [exposition, arXiv:2611.30274](https://arxiv.org/abs/2611.30274) ([DOI](https://doi.org/10.48550/arXiv.2611.30274)) |
| Exponential Time Hypothesis is false | 2026-10-26 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/378.md), [exposition, arXiv:2611.00517](https://arxiv.org/abs/2611.00517) ([DOI](https://doi.org/10.48550/arXiv.2611.00517)) |
| Selmer converse for elliptic curves at every prime | 2026-10-07 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf), [exposition, arXiv:2612.09147](https://arxiv.org/abs/2612.09147) ([DOI](https://doi.org/10.48550/arXiv.2612.09147)) |
| Hilbert's tenth problem over the rational numbers | 2026-10-07 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf) |
| Rational Hodge conjecture for CM abelian varieties | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/032.md) |
| Quasi-Riemann hypothesis, zero-free region Re(s) > 7/8 | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/003.md) |
| Landau-Siegel zeros do not exist | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/003.md), [exposition, arXiv:2610.15483](https://arxiv.org/abs/2610.15483) ([DOI](https://doi.org/10.48550/arXiv.2610.15483)), [exposition, arXiv:2610.21099](https://arxiv.org/abs/2610.21099) ([DOI](https://doi.org/10.48550/arXiv.2610.21099)) |
| Two-point Chowla conjecture and corrected Elliott conjecture | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/007.md) |
| Deligne-Drinfeld conjecture | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Deligne-Drinfeld-conjecture-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/008.md), [exposition, arXiv:2610.15592](https://arxiv.org/abs/2610.15592) ([DOI](https://doi.org/10.48550/arXiv.2610.15592)) |
| The irrationality exponent of pi is 2 | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/017.md) |
| Optimal length of Egyptian fractions | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Short-Egyptian-fractions-September-25-2026/Short-Egyptian-fractions-September-25-2026.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/025.md), [exposition, arXiv:2611.33241](https://arxiv.org/abs/2611.33241) ([DOI](https://doi.org/10.48550/arXiv.2611.33241)) |
| Nagata's conjecture on plane curves | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/039.md), [exposition, arXiv:2610.30050](https://arxiv.org/abs/2610.30050) ([DOI](https://doi.org/10.48550/arXiv.2610.30050)), [exposition, arXiv:2612.12634](https://arxiv.org/abs/2612.12634) ([DOI](https://doi.org/10.48550/arXiv.2612.12634)) |
| Bases of Lagrangian fibrations are projective spaces | 2026-10-06 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf), [exposition, arXiv:2611.29056](https://arxiv.org/abs/2611.29056) ([DOI](https://doi.org/10.48550/arXiv.2611.29056)) |
| Kobayashi's canonical-ampleness conjecture | 2026-10-06 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/canonical-ampleness.pdf), [exposition, arXiv:2611.35597](https://arxiv.org/abs/2611.35597) ([DOI](https://doi.org/10.48550/arXiv.2611.35597)), [exposition, arXiv:2611.26524](https://arxiv.org/abs/2611.26524) ([DOI](https://doi.org/10.48550/arXiv.2611.26524)) |
| Falconer distance conjecture in all dimensions | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/073.md), [exposition, arXiv:2611.13789](https://arxiv.org/abs/2611.13789) ([DOI](https://doi.org/10.48550/arXiv.2611.13789)) |
| Erdős similarity conjecture for geometric progressions | 2026-10-06 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/084.md), [exposition, arXiv:2611.02454](https://arxiv.org/abs/2611.02454) ([DOI](https://doi.org/10.48550/arXiv.2611.02454)) |
| Symmetric and general Mahler conjectures | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/087.md) |
| Gaussian propeller conjecture in every dimension | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/main.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/096.md), [exposition, arXiv:2610.32158](https://arxiv.org/abs/2610.32158) ([DOI](https://doi.org/10.48550/arXiv.2610.32158)) |
| Unique Games Conjecture | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/102.md) |
| Derandomization of logarithmic space: L = RL = BPL | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/103.md) |
| Approximate counting of perfect matchings in general graphs | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/A-Fully-Polynomial-Randomized-Approximation-Scheme-for-Perfect-Matchings-in-General-Graphs-September-23-2026/main.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/113.md), [exposition, arXiv:2610.26803](https://arxiv.org/abs/2610.26803) ([DOI](https://doi.org/10.48550/arXiv.2610.26803)) |
| Maximum matching in general graphs in almost-linear time | 2026-10-06 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/main.pdf), [exposition, arXiv:2612.48720](https://arxiv.org/abs/2612.48720) ([DOI](https://doi.org/10.48550/arXiv.2612.48720)) |
| Uniform bounds for limit cycles (second part of Hilbert's sixteenth problem) | 2026-10-06 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/143.md) |
| Hadwiger's conjecture, disproved | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/157.md) |
| Erdős conjecture on arithmetic progressions | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) |
| Harary-Hill and Zarankiewicz crossing-number conjectures | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/165.md), [exposition, arXiv:2610.34444](https://arxiv.org/abs/2610.34444) ([DOI](https://doi.org/10.48550/arXiv.2610.34444)) |
| Talagrand's conjecture on expectation thresholds | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Integral-and-fractional-expectation-thresholds-are-equivalent-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/175.md), [exposition, arXiv:2612.46441](https://arxiv.org/abs/2612.46441) ([DOI](https://doi.org/10.48550/arXiv.2612.46441)) |
| Barnette's conjecture on Hamiltonian cycles | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/180.md), [exposition, arXiv:2610.30490](https://arxiv.org/abs/2610.30490) ([DOI](https://doi.org/10.48550/arXiv.2610.30490)) |
| Serre's positivity conjecture on intersection multiplicities | 2026-10-06 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/paper.pdf), [exposition, arXiv:2612.34277](https://arxiv.org/abs/2612.34277) ([DOI](https://doi.org/10.48550/arXiv.2612.34277)) |
| Kaplansky's zero-divisor conjecture, disproved | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Group-Algebra-with-Zero-Divisors-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/196.md) |
| Kaplansky's direct-finiteness conjecture, disproved | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/197.md), [exposition, arXiv:2611.08268](https://arxiv.org/abs/2611.08268) ([DOI](https://doi.org/10.48550/arXiv.2611.08268)) |
| Saxl's conjecture on Kronecker coefficients | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/A-Cyclic-Polytabloid-Proof-of-Saxls-Conjecture-September-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/205.md), [exposition, arXiv:2612.02906](https://arxiv.org/abs/2612.02906) ([DOI](https://doi.org/10.48550/arXiv.2612.02906)) |
| No percolation at criticality on quasi-transitive graphs | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/213.md), [exposition, arXiv:2610.30063](https://arxiv.org/abs/2610.30063) ([DOI](https://doi.org/10.48550/arXiv.2610.30063)) |
| Mézard-Parisi formula for diluted spin glasses | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/221.md) |
| Satisfiability threshold for random k-SAT | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/article.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/235.md), [exposition, arXiv:2611.10139](https://arxiv.org/abs/2611.10139) ([DOI](https://doi.org/10.48550/arXiv.2611.10139)) |
| Thompson's group F is not amenable | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/248.md), [exposition, arXiv:2610.18360](https://arxiv.org/abs/2610.18360) ([DOI](https://doi.org/10.48550/arXiv.2610.18360)), [exposition, arXiv:2612.04474](https://arxiv.org/abs/2612.04474) ([DOI](https://doi.org/10.48550/arXiv.2612.04474)) |
| Dixmier's unitarizability problem | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/251.md), [exposition, arXiv:2612.48798](https://arxiv.org/abs/2612.48798) ([DOI](https://doi.org/10.48550/arXiv.2612.48798)) |
| Spontaneous magnetization in the quantum Heisenberg ferromagnet | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/271.md) |
| Parity is not in QAC0 | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/274.md), [exposition, arXiv:2612.13040](https://arxiv.org/abs/2612.13040) ([DOI](https://doi.org/10.48550/arXiv.2612.13040)) |
| Isomorphism of the free group factors | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/An-isomorphism-of-the-free-group-factors-September-23-2026.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/287.md) |
| Kaplansky's quasitrace conjecture, disproved | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/294.md), [exposition, arXiv:2612.08292](https://arxiv.org/abs/2612.08292) ([DOI](https://doi.org/10.48550/arXiv.2612.08292)) |
| Independence of the separable quotient problem | 2026-10-06 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/323.md), [exposition, arXiv:2611.21328](https://arxiv.org/abs/2611.21328) ([DOI](https://doi.org/10.48550/arXiv.2611.21328)) |
| Global smooth solutions of the 3D relativistic Vlasov-Maxwell system | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/362.md) |
| Hot spots conjecture for simply connected planar domains | 2026-10-06 | internal model | Verified | [paper](https://github.com/openai/math/blob/main/preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/369.md), [exposition, arXiv:2611.41068](https://arxiv.org/abs/2611.41068) ([DOI](https://doi.org/10.48550/arXiv.2611.41068)) |
| Interior regularity of infinity-harmonic functions | 2026-10-06 | internal model | None | [paper](https://github.com/openai/math/blob/main/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf), [exposition, arXiv:2612.45934](https://arxiv.org/abs/2612.45934) ([DOI](https://doi.org/10.48550/arXiv.2612.45934)) |
| Zero-free region Re(s) > 11/12 for the zeta function, alternative proof | 2026-10-05 | internal model | Partial | [paper](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/paper2.pdf), [Lean scope](https://github.com/openai/math/blob/main/lean/docs/003.md) |
| Navier-Stokes blow-up with smooth forcing (Clay alternatives C and D) | 2026-09-08 | internal model | Verified | [paper](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf), [announcement](https://openai.com/index/navier-stokes-solution/), [Lean proof](https://github.com/openai/NavierStokesAndEuler), [Euler paper](https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf), [simplified proof by Lei and Ren, arXiv:2611.41379](https://arxiv.org/abs/2611.41379) ([DOI](https://doi.org/10.48550/arXiv.2611.41379)) |
| Bounded gaps between primes, bound of 186 | 2026-09-03 | GPT-6 Astra | Conditional | [Lean proof](https://github.com/openai/PrimeGaps186), [paper](https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf), [model announcement](https://openai.com/blog/gpt-6-astra/) |
| Erdős unit distance conjecture, disproved | 2026-05-20 | internal model | None | [paper](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf), [announcement](https://openai.com/index/model-disproves-discrete-geometry-conjecture/), [human-verified version, arXiv:2605.20695](https://arxiv.org/abs/2605.20695) ([DOI](https://doi.org/10.48550/arXiv.2605.20695)) |
<!-- end:OpenAI -->

A Lean check covers the formal statement, which can be narrower than the paper. OpenAI's scope notes in [`lean/docs`](https://github.com/openai/math/tree/main/lean/docs) list what is and is not formalized. Independent kernel rechecks are published by [Andrew Sutherland (MIT)](https://math.mit.edu/~drew/).

## Anthropic

Claude is used for both formalization (machine-checking existing proofs) and novel results.

<!-- begin:Anthropic -->
| Result | Date | People / System | Verification | References |
|---|---|---|---|---|
| abc, Vojta, Zilber-Pink, and ERH (41 statements, Lean proofs) | 2026-12-07 | Levent Alpöge, anonymous colleague / Claude | Rechecked | [Lean proof, readable edition](https://github.com/AndrewVSutherland/alpoge-anon-claude), [recheck by Sutherland](https://math.mit.edu/~drew/alpoge-anon-claude/), [shorter rewrite](https://github.com/lsernau/abc-lean), [announcement on X](https://x.com/__alpoge__/status/2130080183470411888) |
| Exotic four-sphere, second construction | 2026-12-06 | Levent Alpöge / Claude | Rechecked | [paper](https://github.com/manolesc/ExoticFourSphere/blob/main/exotic4sphere.pdf), [Lean proof](https://github.com/manolesc/ExoticFourSphere), [recheck by Sutherland](https://math.mit.edu/~drew/exotic4sphere/) |
| Counterexample to the invariant subspace problem on Hilbert space | 2026-12-02 | Claude | Verified | [paper](https://github.com/anthropics/formal-math/blob/main/isp-hilbert-spaces/paper.pdf), [Lean proof](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces) |
| Four papers on lattice problems and lattice-based cryptography | 2026-11-30 | Claude | Verified | [papers](https://github.com/anthropics/formal-math/tree/main/lattices/papers), [Lean proof](https://github.com/anthropics/formal-math/tree/main/lattices) |
| VP differs from VNP over every field | 2026-11-23 | Claude | Verified | [paper](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf), [Lean proof](https://github.com/anthropics/formal-math/tree/main/vp-vnp) |
| SU(2) Yang-Mills continuum limit in four dimensions (no mass gap) | 2026-11-20 | Ethan Sussman, Levent Alpöge / Claude, Codex | Partial | [manuscript](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/main/YM4/YM4_1400.pdf), [Lean proof](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment) |
| Riemann Hypothesis and GRH for Dirichlet L-functions | 2026-11-20 | Levent Alpöge, Luke Sernau / Claude | Rechecked | [Lean proof](https://github.com/lsernau/grh-lean), [remark](https://alpo.ge/remark.pdf), [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), [recheck by Sutherland](https://math.mit.edu/~drew/grh/) |
| A 2^o(n) time algorithm for 3-SAT (refutes ETH) | 2026-10-27 | Claude | Verified | [Hexagon:2610.00577](https://hexagonmath.org/2610.00577), [Lean proof](https://github.com/anthropics/formal-math/tree/main/eth) |
| Navier-Stokes and 3D Euler blow-up (Alpöge and Buckmaster) | 2026-09-08 | Levent Alpöge, Tristan Buckmaster, Matei P. Coiculescu / Claude, Codex | Partial | [Navier-Stokes paper](https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf), [Lean proof](https://github.com/tristanbuckmaster/navier-stokes), [Euler paper, arXiv:2611.26772](https://arxiv.org/abs/2611.26772) ([DOI](https://doi.org/10.48550/arXiv.2611.26772)), [statement by Buckmaster](https://cims.nyu.edu/~tristanb/statement.pdf) |
| Fermat's Last Theorem, formalized | 2026-09-04 | Tianyi Peng / Claude | Rechecked | [announcement](https://www.anthropic.com/research/formalizing-fermats-last-theorem), [Lean proof](https://github.com/anthropics/fermats-last-theorem), [recheck by Sutherland](https://math.mit.edu/~drew/flt/) |
| Hopf's problem (complex structure on S6) | 2026-08-23 | Levent Alpöge / Claude | Verified | [paper](https://alpo.ge/s6.pdf), [third-party Lean proof](https://github.com/plby/HopfProblem), [exposition by Engel, arXiv:2609.38442](https://arxiv.org/abs/2609.38442) ([DOI](https://doi.org/10.48550/arXiv.2609.38442)), [announcement on X](https://x.com/__alpoge__/status/2091639597193368014) |
| Carathéodory conjecture counterexample | 2026-08-19 | Levent Alpöge, John-Paul Smith / Claude | None | [independent construction, arXiv:2610.34036](https://arxiv.org/abs/2610.34036) ([DOI](https://doi.org/10.48550/arXiv.2610.34036)), [announcement on X](https://x.com/__alpoge__/status/2089971359921156203) |
| Hadamard matrices (12 new orders below 2000) | 2026-08-12 | Levent Alpöge, Philippe Voinov, Saul Reynolds-Haertle / Claude | None | [independent check, arXiv:2610.27175](https://arxiv.org/abs/2610.27175) ([DOI](https://doi.org/10.48550/arXiv.2610.27175)), [announcement on X](https://x.com/__alpoge__/status/2087504785952182273) |
| Riemann zeta zero bound 41.6% to 67.2% | 2026-08-10 | Levent Alpöge, Ralph Furman, Jarred Sumner / Claude | Verified | [arXiv:2608.13637](https://arxiv.org/abs/2608.13637) ([DOI](https://doi.org/10.48550/arXiv.2608.13637)), [announcement](https://www.anthropic.com/research/riemann-zeta), [Lean proof](https://github.com/anthropics/formal-math/tree/main/zeta23), [different proof by Lamzouri, arXiv:2609.02882](https://arxiv.org/abs/2609.02882) ([DOI](https://doi.org/10.48550/arXiv.2609.02882)) |
| Jacobian conjecture counterexample (dim 3) | 2026-07-20 | Levent Alpöge / Claude Fable 5 | Rechecked | [independent Isabelle proof](https://www.isa-afp.org/entries/Jacobian_Counterexample.html), [derivation by van den Essen, arXiv:2609.17795](https://arxiv.org/abs/2609.17795) ([DOI](https://doi.org/10.48550/arXiv.2609.17795)), [announcement on X](https://x.com/__alpoge__/status/2079028340955197566) |
<!-- end:Anthropic -->

Note: Buckmaster describes the Navier-Stokes and Euler work with Alpöge as a personal collaboration without employer involvement ([statement](https://cims.nyu.edu/~tristanb/statement.pdf)). It is listed here because Alpöge works at Anthropic and Claude was used.

Repositories: [`anthropics/fermats-last-theorem`](https://github.com/anthropics/fermats-last-theorem), [`anthropics/formal-math`](https://github.com/anthropics/formal-math), [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean), [`rh-lean-roadmap/rh-lean-roadmap`](https://github.com/rh-lean-roadmap/rh-lean-roadmap)

Key figure: [Levent Alpöge](https://en.wikipedia.org/wiki/Levent_Alp%C3%B6ge) (Anthropic since 2024), credited with GRH, Jacobian, Hadamard, Hopf, Carathéodory, and Navier-Stokes (with Tristan Buckmaster).

## Google DeepMind

A neuro-symbolic approach (RL + Lean; LLM + symbolic engine), spanning both formalization infrastructure and open-problem work.

<!-- begin:Google DeepMind -->
| Result | Date | People / System | Verification | References |
|---|---|---|---|---|
| Formal Papers and PaperLib (tens of thousands of Lean formalizations) | 2026-12-05 | Gemini | Conditional | [repository](https://github.com/google-deepmind/formal-papers), [website](https://google-deepmind.github.io/formal-papers/) |
| 9 of 353 Erdős problems, 44 of 492 OEIS conjectures | 2026-05-21 | AlphaProof Nexus | Verified | [arXiv:2605.22763](https://arxiv.org/abs/2605.22763) ([DOI](https://doi.org/10.48550/arXiv.2605.22763)) |
| Aletheia agent and Gemini Deep Think research papers | 2026-02-10 | Aletheia, Gemini Deep Think | None | [agent paper, arXiv:2602.10177](https://arxiv.org/abs/2602.10177) ([DOI](https://doi.org/10.48550/arXiv.2602.10177)), [case studies, arXiv:2602.03837](https://arxiv.org/abs/2602.03837) ([DOI](https://doi.org/10.48550/arXiv.2602.03837)), [eigenweights, arXiv:2601.23245](https://arxiv.org/abs/2601.23245) ([DOI](https://doi.org/10.48550/arXiv.2601.23245)), [independence polynomials, arXiv:2602.02450](https://arxiv.org/abs/2602.02450) ([DOI](https://doi.org/10.48550/arXiv.2602.02450)) |
| Erdős problems survey (700 surveyed; 2 autonomous resolutions, 2 partial solutions, 9 literature-based results) | 2026-01-29 | Aletheia, Gemini Deep Think | Partial | [arXiv:2601.22401v3](https://arxiv.org/abs/2601.22401v3) ([DOI](https://doi.org/10.48550/arXiv.2601.22401)) |
| Algorithmic discovery (Strassen 49 to 48, kissing numbers) | 2025-05-14 | AlphaEvolve | None | [arXiv:2506.13131](https://arxiv.org/abs/2506.13131) ([DOI](https://doi.org/10.48550/arXiv.2506.13131)), [announcement](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) |
| IMO silver-medal level (28/42) | 2024-07-25 | AlphaProof, AlphaGeometry 2 | Partial | [Nature](https://www.nature.com/articles/s41586-025-09833-y) ([DOI](https://doi.org/10.1038/s41586-025-09833-y)), [announcement](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/) |
| IMO geometry (25/30) | 2024-01-17 | AlphaGeometry | None | [Nature](https://www.nature.com/articles/s41586-023-06747-5) ([DOI](https://doi.org/10.1038/s41586-023-06747-5)) |
| Cap set + bin packing | 2023-12-14 | FunSearch | None | [Nature](https://www.nature.com/articles/s41586-023-06924-6) ([DOI](https://doi.org/10.1038/s41586-023-06924-6)) |
| Matrix multiplication algorithms | 2022-10-05 | AlphaTensor | None | [Nature](https://www.nature.com/articles/s41586-022-05172-4) ([DOI](https://doi.org/10.1038/s41586-022-05172-4)) |
<!-- end:Google DeepMind -->

Repositories: [`google-deepmind/alphatensor`](https://github.com/google-deepmind/alphatensor), [`google-deepmind/funsearch`](https://github.com/google-deepmind/funsearch), [`google-deepmind/alphageometry`](https://github.com/google-deepmind/alphageometry), [`google-deepmind/alphaevolve`](https://github.com/google-deepmind/alphaevolve), [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers)

## Axiom Math

<!-- begin:Axiom Math -->
| Result | Date | People / System | Verification | References |
|---|---|---|---|---|
| Prescribing the parity of partition numbers | 2026-12-15 | Ken Ono / AxiomProver | Verified | [arXiv:2612.23506](https://arxiv.org/abs/2612.23506) ([DOI](https://doi.org/10.48550/arXiv.2612.23506)), [Lean proof](https://github.com/AxiomMath/NewmanParity) |
| Effective quantum unique ergodicity for the modular surface | 2026-12-14 | Jesse Thorner / AxiomProver | None | [Hexagon:2612.02139](https://hexagonmath.org/2612.02139) |
| Extended Riemann Hypothesis for totally real and CM fields | 2026-11-29 | AxiomProver | Conditional | [Hexagon:2611.01389](https://hexagonmath.org/2611.01389), [Lean proof](https://github.com/AxiomMath/erh-totally-real) |
| Quantum unique ergodicity for 1-d Gaussian band matrices | 2026-11-11 | Promit Ghosal, Guillaume Remy / AxiomProver | Verified | [arXiv:2611.15085](https://arxiv.org/abs/2611.15085) ([DOI](https://doi.org/10.48550/arXiv.2611.15085)), [Lean proof](https://github.com/AxiomMath/BandMatrixQUE) |
| Log-concavity and failure of real-rootedness in stack-sorting fibers | 2026-11-10 | Colin Defant / AxiomProver | Conditional | [arXiv:2611.13479](https://arxiv.org/abs/2611.13479) ([DOI](https://doi.org/10.48550/arXiv.2611.13479)), [Lean proof](https://github.com/AxiomMath/LogNarayana) |
| Unbalanced Group Theorem, alternative proof | 2026-10-27 | Colin Defant, Ken Ono / AxiomProver | Verified | [Hexagon:2610.00575](https://hexagonmath.org/2610.00575), [Lean proof](https://github.com/AxiomMath/CFSG) |
| Classification of Finite Simple Groups, formalized | 2026-10-26 | AxiomProver | Verified | [Lean proof](https://github.com/AxiomMath/CFSG), [announcement](https://axiommath.ai/research/the-enormous-theorem-formalized/) |
| Explicit positive lower density for the Collatz conjecture | 2026-10-14 | Kenny Lau / AxiomProver | Verified | [Hexagon:2610.00249](https://hexagonmath.org/2610.00249), [Lean proof](https://github.com/AxiomMath/CollatzPositiveDensity) |
| Bachmann-van Ittersum conjecture on ternary polynomial relations | 2026-10-13 | Vasily Ilin, Ken Ono / AxiomProver | Verified | [arXiv:2610.19309](https://arxiv.org/abs/2610.19309) ([DOI](https://doi.org/10.48550/arXiv.2610.19309)), [Lean proof](https://github.com/AxiomMath/TernaryPoly) |
| Zero-free region Re(s) > 31/32 for Dedekind zeta functions | 2026-10-12 | Dean Cureton, Jesse Thorner / AxiomProver | Verified | [Hexagon:2610.00200](https://hexagonmath.org/2610.00200v1), [Lean proof](https://github.com/AxiomMath/DedekindZetaZeroFree) |
| Fel's conjecture on syzygies of numerical semigroups | 2026-02-03 | Evan Chen et al. / AxiomProver | Verified | [J. Combin. Theory Ser. A](https://doi.org/10.1016/j.jcta.2026.106237), [arXiv:2602.03716](https://arxiv.org/abs/2602.03716) ([DOI](https://doi.org/10.48550/arXiv.2602.03716)), [announcement](https://axiommath.ai/research/proof-of-concept/) |
<!-- end:Axiom Math -->

The CFSG formalization is a complete Lean 4 proof of the Classification of Finite Simple Groups, 43.1M lines, using standard axioms without `sorry` placeholders. It is comparable in scope to Anthropic's Fermat's Last Theorem formalization.

## Meta

<!-- begin:Meta -->
| Result | Date | People / System | Verification | References |
|---|---|---|---|---|
| Six Muse Spark research papers (five open problems resolved) | 2026-10-02 | Muse Spark | None | [announcement](https://research.meta.ai/blog/solving-open-research-problems-together), [biharmonic NLS paper](https://ai.meta.com/research/publications/finite-time-blow-up-of-radial-negative-energy-solutions-for-the-mass-critical-biharmonic-nonlinear-schrodinger-equation/) |
| AutoformBot and Atlas (Lean formalization framework and library) | 2026-05-27 | AutoformBot | Verified | [arXiv:2605.29955](https://arxiv.org/abs/2605.29955) ([DOI](https://doi.org/10.48550/arXiv.2605.29955)), [publication page](https://ai.meta.com/research/publications/autoformbot-formalizing-mathematics-at-scale/) |
<!-- end:Meta -->

The Muse Spark papers answer five previously open questions with human review and passage-level AI attribution. Atlas is a machine-checked Lean 4 library of 45,000+ declarations autoformalized from 26 textbooks.

## Other Labs & Collaborations

Results from additional organizations, and collaborations spanning multiple companies.

<!-- begin:other -->
| Result | Date | Organization / People / System | Verification | References |
|---|---|---|---|---|
| Resolution of singularities in positive and mixed characteristic | 2026-12-06 | Anonymous (hosted at IAS) / AI use unconfirmed | Verified | [project page with Lean proof](https://www.math.ias.edu/~bhatt/resolutions/index.html), [related work, arXiv:2612.13506](https://arxiv.org/abs/2612.13506) ([DOI](https://doi.org/10.48550/arXiv.2612.13506)) |
| Ghys conjecture for codimension-one holomorphic Anosov diffeomorphisms | 2026-09-29 | Shanghai AI Laboratory, Peking University / Jiesong Zhang / Intern-S2, SHEAF | Conditional | [arXiv:2609.37695](https://arxiv.org/abs/2609.37695) ([DOI](https://doi.org/10.48550/arXiv.2609.37695)), [Lean proof](https://github.com/frenzymath/HolomorphicAnosov) |
| Kourovka Notebook open problems in group theory | 2026-09-07 | Nilradical / autonomous agent | Partial | [Lean proofs](https://github.com/alunik/kourovka-lean) |
| Tau Ceti (AI-written Lean 4 library) | 2026-06-01 | Tau Ceti / AI agents | Verified | [repository](https://github.com/TauCetiProject/TauCeti) |
| Weakly quasi-complete rings need not be quasi-complete (Anderson 2014) | 2026-04-04 | Peking University, IQuest Research / Rethlas, Archon | Verified | [arXiv:2604.03789](https://arxiv.org/abs/2604.03789) ([DOI](https://doi.org/10.48550/arXiv.2604.03789)), [Lean proof](https://github.com/frenzymath/Anderson-Conjecture) |
| Sphere packing in dimensions 8 and 24, formalized | 2026-03-02 | Math, Inc. / Sidharth Hariharan et al. / Gauss | Verified | [Lean proof](https://github.com/math-inc/Sphere-Packing-Lean), [announcement](https://math.inc/sphere-packing) |
| Erdős problem #728 | 2026-01-12 | Harmonic, OpenAI / Kevin Barreto, Nat Sothanaphan / Aristotle, GPT-5.2 Pro | Verified | [arXiv:2601.07421](https://arxiv.org/abs/2601.07421) ([DOI](https://doi.org/10.48550/arXiv.2601.07421)) |
| Erdős problem #124, first question | 2025-11-29 | Harmonic / Boris Alexeev / Aristotle | Verified | [erdosproblems.com/124](https://www.erdosproblems.com/124), [announcement](https://www.erdosproblems.com/forum/thread/124) |
| DeepSeek-Prover V2 | 2025-04-30 | DeepSeek / DeepSeek-Prover | None | [arXiv:2504.21801](https://arxiv.org/abs/2504.21801) ([DOI](https://doi.org/10.48550/arXiv.2504.21801)) |
| DeepSeek-Prover V1 | 2024-05-23 | DeepSeek / DeepSeek-Prover | None | [arXiv:2405.14333](https://arxiv.org/abs/2405.14333) ([DOI](https://doi.org/10.48550/arXiv.2405.14333)) |
| DeepSeekMath | 2024-02-05 | DeepSeek / DeepSeekMath | None | [arXiv:2402.03300](https://arxiv.org/abs/2402.03300) ([DOI](https://doi.org/10.48550/arXiv.2402.03300)) |
<!-- end:other -->

Repositories: [`deepseek-ai/DeepSeek-Prover-V1.5`](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5), [`deepseek-ai/DeepSeek-Prover-V2`](https://github.com/deepseek-ai/DeepSeek-Prover-V2), [`frenzymath/HolomorphicAnosov`](https://github.com/frenzymath/HolomorphicAnosov), [`frenzymath/Anderson-Conjecture`](https://github.com/frenzymath/Anderson-Conjecture)

## Excluded

- SpaceX / xAI / Grok (SpaceX Super Intelligence): no qualifying public result was found as of December 31, 2026, meaning an open-problem resolution or a significant Lean, Coq, or Isabelle formalization. Corrections with a primary source are welcome. Excluded per [`METHODOLOGY.md`](METHODOLOGY.md).

## Not Listed Yet

- Langlands reciprocity for GL(n) over number fields: an anonymous Lean repository, [`constantterm/gln`](https://github.com/constantterm/gln), has been public since December 2026. It has no paper and does not mention AI. [Independent checks](https://math.mit.edu/~drew/gln/) by Andrew Sutherland (MIT) passed 6 of 8 as of December 30, 2026. The other two gave no verdict because the export is too large for that checker, and nothing was rejected. Not listed until its AI origin is documented.

## Comparison

| Dimension | OpenAI | Anthropic | Google DeepMind | Axiom Math | Meta |
|---|---|---|---|---|---|
| Style | LLM depth + scale | LLM depth, verified | Neuro-symbolic breadth | Formalization at scale | Human-AI collaboration |
| Headline | ERH, abc, BSD, smooth 4D Poincaré (disproved) | RH and GRH, abc, FLT | AlphaProof Nexus, Erdős | CFSG | Muse Spark papers |
| Millennium Prize | Navier-Stokes, RH, BSD (proposed); Yang-Mills (partial) | RH, Navier-Stokes (proposed); Yang-Mills (partial) | - | - | - |
| Lean formalized | ~42% of results | FLT, GRH, abc, ETH | AlphaProof, Nexus, Formal Papers | CFSG | AutoformBot, Atlas |

Note: Millennium Prize entries reflect proposed solutions, not official Clay Mathematics Institute recognition. See [`CORRECTIONS.md`](CORRECTIONS.md).

## Methodology

Results are classified across four independent dimensions: publication status, formal verification, mathematical contribution, and human involvement. See [`METHODOLOGY.md`](METHODOLOGY.md).

The machine-readable dataset lives in [`data/results.json`](data/results.json), with the schema in [`data/schema.json`](data/schema.json). CI [validates it](scripts/validate_results.py), checks that the README tables [match the data](scripts/generate_readme.py), and [compares every DOI](scripts/check_dois.py) with its registered title.

## Corrections

Corrections, rediscoveries, retractions, and disputed results are tracked in [`CORRECTIONS.md`](CORRECTIONS.md).

## Contributing

Contributions welcome, from humans and AI agents alike.

- Humans: see [`CONTRIBUTING.md`](CONTRIBUTING.md).
- AI agents: see [`AGENTS.md`](AGENTS.md).

## License

The list is [MIT](LICENSE)-licensed. The linked papers and proofs retain their own licenses.
