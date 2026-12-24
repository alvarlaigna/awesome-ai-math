# Awesome AI Math

[![Validate data](https://github.com/alvarlaigna/awesome-ai-math/actions/workflows/validate.yml/badge.svg)](https://github.com/alvarlaigna/awesome-ai-math/actions/workflows/validate.yml)
[![Website](https://img.shields.io/badge/website-live-0b6bcb)](https://alvarlaigna.github.io/awesome-ai-math/)
[![License](https://img.shields.io/badge/license-MIT-1a7f37)](LICENSE)

> A curated, evidence-based index of AI-assisted mathematical discovery, formal proofs, and open problem resolutions by frontier AI systems.

2026 marked an inflection point for AI-assisted mathematics. Beyond competition mathematics, frontier AI systems began producing proposed solutions to longstanding open research problems, including Millennium Prize Problems, alongside large-scale machine-verified formalizations. This repository tracks these developments, their supporting evidence, verification status, and independent assessment.

See [`METHODOLOGY.md`](METHODOLOGY.md) for how results are classified and [`CORRECTIONS.md`](CORRECTIONS.md) for corrections and disputed results.

Live searchable index: https://alvarlaigna.github.io/awesome-ai-math/

The complete, machine-readable dataset (74 results) lives in [`data/results.json`](data/results.json). This README is a curated summary.

## Contents

- [OpenAI](#openai)
- [Anthropic](#anthropic)
- [Google DeepMind](#google-deepmind)
- [Axiom Math](#axiom-math)
- [Meta](#meta)
- [Other Labs & Collaborations](#other-labs--collaborations)
- [Excluded](#excluded)
- [Comparison](#comparison)
- [Methodology](#methodology)
- [Corrections](#corrections)
- [Contributing](#contributing)
- [License](#license)

## OpenAI

[`openai/math`](https://github.com/openai/math): 756 manuscripts across 381 result families (December 19, 2026), with about 42% of top-line results formally verified in Lean. Papers are linked to their preprint below; the full index is in [`CONTENTS.md`](https://github.com/openai/math/blob/main/CONTENTS.md).

| Result | Date | Reference |
|---|---|---|
| Birch and Swinnerton-Dyer rank conjecture over Q | 2026-12-19 | [paper](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), [recheck](https://math.mit.edu/~drew/openai-bsd/) |
| Finiteness of Tate-Shafarevich groups over number fields | 2026-12-19 | [paper](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf) |
| Riemann hypothesis for elliptic curves over Q | 2026-12-19 | [paper](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf) |
| Tate conjecture for divisors in positive characteristic | 2026-12-19 | [paper](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf) |
| Beal's conjecture | 2026-12-14 | [paper](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf), [recheck](https://math.mit.edu/~drew/beal/) |
| Erdős-Mollin-Walsh conjecture | 2026-12-14 | [paper](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf) |
| Extended Riemann Hypothesis (Dedekind zeta) | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) |
| abc conjecture (explicit bound) | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) |
| Vojta's conjecture / Bombieri-Lang | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf) |
| Effective Zilber-Pink | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) |
| Schanuel's conjecture | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf) |
| Mumford-Tate for abelian varieties | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/paper.pdf) |
| Independence of odd zeta values | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf) |
| Exotic four-spheres (disproves the smooth Poincare conjecture) | 2026-12-04 | [paper](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) |
| Matrix multiplication exponent = 9/4 | 2026-11-24 | [paper](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) |
| Strongly polynomial linear programming | 2026-11-24 | [paper](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) |
| VP ≠ VNP | 2026-11-23 | [paper](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf) |
| Four-dimensional Yang-Mills construction (no mass gap) | 2026-11-10 | [Lean repo](https://github.com/yang-mills-group/OpenAI-YM-20261028), [assessment](https://github.com/yang-mills-group/YM) |
| Local smoothing, Kakeya, and Fourier restriction | 2026-10-26 | [paper](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf) |
| ETH is false | 2026-10-26 | [paper](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf) |
| Rational Hodge conjecture for CM abelian varieties | 2026-10-06 | [paper](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf) |
| Quasi-Riemann hypothesis, zero-free region Re(s) > 7/8 | 2026-10-06 | [paper](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf) |
| Zero-free region Re(s) > 11/12 for the zeta function | 2026-10-05 | [paper](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/paper2.pdf) |
| Navier-Stokes (Millennium Prize) | 2026-09-08 | [announcement](https://openai.com/index/navier-stokes-solution/), [Lean repo](https://github.com/openai/NavierStokesAndEuler) |
| Bounded gaps between primes, bound of 186 | 2026-09-03 | [Lean repo](https://github.com/openai/PrimeGaps186), [paper](https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf) |
| Erdős unit distance conjecture, disproved | 2026-05-20 | [announcement](https://openai.com/index/model-disproves-discrete-geometry-conjecture/), [arXiv:2605.20695](https://arxiv.org/abs/2605.20695) |

A Lean check covers the formal statement, which can be narrower than the paper. OpenAI's scope notes in [`lean/docs`](https://github.com/openai/math/tree/main/lean/docs) list what is and is not formalized. Independent kernel rechecks are published by [Andrew Sutherland (MIT)](https://math.mit.edu/~drew/).

## Anthropic

Claude is used for both formalization (machine-checking existing proofs) and novel results.

| Result | Date | Lead / Model | Verification |
|---|---|---|---|
| [abc, Vojta, Zilber-Pink, and ERH (41 statements)](https://github.com/AndrewVSutherland/alpoge-anon-claude) | 2026-12-07 | Alpöge, anonymous colleague / Claude | Lean proofs released Dec 12, [rechecked](https://math.mit.edu/~drew/alpoge-anon-claude/) |
| [Exotic four-sphere, second construction](https://github.com/manolesc/ExoticFourSphere) | 2026-12-06 | Alpöge / Claude | Lean-verified, [rechecked](https://math.mit.edu/~drew/exotic4sphere/) |
| [Invariant subspace problem, counterexample](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces) | 2026-12-02 | Claude | Lean-verified |
| [Four papers on lattice problems](https://github.com/anthropics/formal-math/tree/main/lattices) | 2026-11-30 | Claude | Lean-verified |
| [VP ≠ VNP over every field](https://github.com/anthropics/formal-math/tree/main/vp-vnp) | 2026-11-23 | Claude | Lean-verified |
| [Riemann Hypothesis and GRH for Dirichlet L-functions](https://github.com/lsernau/grh-lean) | 2026-11-20 | Levent Alpöge / Claude | Confirmed by [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) |
| [SU(2) Yang-Mills continuum limit (no mass gap)](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment) | 2026-11-20 | Sussman, Alpöge / Claude + Codex | Lean-verified, one observable |
| [3-SAT in time 2^o(n), refuting ETH](https://github.com/anthropics/formal-math/tree/main/eth) | 2026-10-27 | Claude | Lean-verified |
| [Navier-Stokes](https://github.com/tristanbuckmaster/navier-stokes) and [3D Euler](https://arxiv.org/abs/2611.26772) blow-up | 2026-09-08 | Alpöge, Buckmaster / Claude + Codex | Lean, except the numerical certificate |
| [Fermat's Last Theorem, formalized](https://www.anthropic.com/research/formalizing-fermats-last-theorem) | 2026-09-04 | Tianyi Peng / Claude | 13M lines of Lean |
| [Hopf's problem (complex structure on S6)](https://alpo.ge/s6.pdf) | 2026-08-23 | Alpöge / Claude | Third-party [Lean proof](https://github.com/plby/HopfProblem) |
| [Carathéodory conjecture counterexample](https://x.com/__alpoge__/status/2089971359921156203) | 2026-08-19 | Alpöge, John-Paul Smith / Claude | Explicit counterexample, [simpler construction](https://arxiv.org/abs/2610.34036) |
| [Hadamard matrices (12 new orders below 2000)](https://x.com/__alpoge__/status/2087504785952182273) | 2026-08-12 | Alpöge, Voinov, Reynolds-Haertle / Claude | Computer-verified, [independent check](https://arxiv.org/abs/2610.27175) |
| [Riemann zeta zero bound 41.6% to 67.2%](https://www.anthropic.com/research/riemann-zeta) | 2026-08-10 | Alpöge, Furman, Sumner / Claude | Lean-verified, [arXiv:2608.13637](https://arxiv.org/abs/2608.13637) |
| [Jacobian conjecture counterexample (dim 3)](https://x.com/__alpoge__/status/2079028340955197566) | 2026-07-19 | Alpöge / Claude Fable 5 | Independent [Isabelle proof](https://www.isa-afp.org/entries/Jacobian_Counterexample.html) |

Note: Buckmaster describes the Navier-Stokes and Euler work with Alpöge as a personal collaboration without employer involvement ([statement](https://cims.nyu.edu/~tristanb/statement.pdf)). It is listed here because Alpöge works at Anthropic and Claude was used.

Repositories: [`anthropics/fermats-last-theorem`](https://github.com/anthropics/fermats-last-theorem), [`anthropics/formal-math`](https://github.com/anthropics/formal-math), [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean), [`rh-lean-roadmap/rh-lean-roadmap`](https://github.com/rh-lean-roadmap/rh-lean-roadmap)

Key figure: [Levent Alpöge](https://en.wikipedia.org/wiki/Levent_Alp%C3%B6ge) (Anthropic since 2024), credited with GRH, FLT, Jacobian, Hadamard, Hopf, Carathéodory, and Navier-Stokes (with Tristan Buckmaster).

## Google DeepMind

A neuro-symbolic approach (RL + Lean; LLM + symbolic engine), spanning both formalization infrastructure and open-problem work.

| Result | Date | System | Reference |
|---|---|---|---|
| Matrix multiplication algorithms | 2022-10 | AlphaTensor | [Nature](https://www.nature.com/articles/s41586-022-05172-4) |
| Cap set + bin packing | 2023-12 | FunSearch | [Nature](https://www.nature.com/articles/s41586-023-06924-6) |
| IMO geometry (25/30) | 2024-01 | AlphaGeometry | [Nature](https://www.nature.com/articles/s41586-023-06747-5) |
| IMO silver-medal level (28/42) | 2024-07 | AlphaProof + AlphaGeometry 2 | [Nature](https://www.nature.com/articles/s41586-025-09833-y) |
| Algorithmic discovery (Strassen 49 to 48, kissing numbers) | 2025-05 | AlphaEvolve | [arXiv:2506.13131](https://arxiv.org/abs/2506.13131) |
| 9 of 353 open Erdős problems resolved, 44 of 492 OEIS conjectures proved | 2026-05 | AlphaProof Nexus | [arXiv:2605.22763](https://arxiv.org/abs/2605.22763) |
| Erdős problems survey (700 surveyed; 5 novel solutions, 8 rediscoveries) | 2026-02 | Gemini | [arXiv:2601.22401](https://arxiv.org/abs/2601.22401) |
| Aletheia agent and Gemini Deep Think research papers | 2026-02 | Gemini Deep Think | [arXiv:2602.10177](https://arxiv.org/abs/2602.10177) |
| Formal Papers and PaperLib (tens of thousands of Lean formalizations) | 2026-12 | Gemini | [repo](https://github.com/google-deepmind/formal-papers) |

Repositories: [`google-deepmind/alphatensor`](https://github.com/google-deepmind/alphatensor), [`google-deepmind/funsearch`](https://github.com/google-deepmind/funsearch), [`google-deepmind/alphageometry`](https://github.com/google-deepmind/alphageometry), [`google-deepmind/alphaevolve`](https://github.com/google-deepmind/alphaevolve), [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers)

## Axiom Math

| Result | Date | Reference |
|---|---|---|
| Parity of partition numbers (question of Newman) | 2026-12 | [arXiv:2612.23506](https://arxiv.org/abs/2612.23506), [Lean repo](https://github.com/AxiomMath/NewmanParity) |
| Effective quantum unique ergodicity for the modular surface | 2026-12 | [Hexagon](https://hexagonmath.org/2612.02139) |
| Extended Riemann Hypothesis for totally real and CM fields | 2026-11 | [AxiomMath/erh-totally-real](https://github.com/AxiomMath/erh-totally-real) |
| Quantum unique ergodicity for 1-d Gaussian band matrices | 2026-11 | [arXiv:2611.15085](https://arxiv.org/abs/2611.15085), [Lean repo](https://github.com/AxiomMath/BandMatrixQUE) |
| Log-concavity of stack-sorting fibers | 2026-11 | [arXiv:2611.13479](https://arxiv.org/abs/2611.13479), [Lean repo](https://github.com/AxiomMath/LogNarayana) |
| Classification of Finite Simple Groups (CFSG), formalized | 2026-10 | [AxiomMath/CFSG](https://github.com/AxiomMath/CFSG), [announcement](https://axiommath.ai/research/the-enormous-theorem-formalized/) |
| Unbalanced Group Theorem, alternative proof | 2026-10 | [Hexagon](https://hexagonmath.org/2610.00575), [Lean repo](https://github.com/AxiomMath/CFSG) |
| Explicit positive lower density for the Collatz conjecture | 2026-10 | [Hexagon](https://hexagonmath.org/2610.00249), [Lean repo](https://github.com/AxiomMath/CollatzPositiveDensity) |
| Bachmann-van Ittersum conjecture | 2026-10 | [arXiv:2610.19309](https://arxiv.org/abs/2610.19309), [Lean repo](https://github.com/AxiomMath/TernaryPoly) |
| Zero-free region Re(s) > 31/32 for Dedekind zeta functions | 2026-10 | [Hexagon](https://hexagonmath.org/2610.00200v1), [Lean repo](https://github.com/AxiomMath/DedekindZetaZeroFree) |
| Fel's conjecture | 2026-02 | [proof of concept](https://axiommath.ai/research/proof-of-concept/) |

The CFSG formalization is a complete Lean 4 proof of the Classification of Finite Simple Groups, 43.1M lines, using standard axioms without `sorry` placeholders. It is comparable in scope to Anthropic's Fermat's Last Theorem formalization.

## Meta

| Result | Date | System | Reference |
|---|---|---|---|
| Six Muse Spark research papers (five open problems resolved) | 2026-10 | Muse Spark | [blog](https://research.meta.ai/blog/solving-open-research-problems-together) |
| AutoformBot and Atlas (Lean formalization framework and library) | 2026-05 | AutoformBot | [arXiv:2605.29955](https://arxiv.org/abs/2605.29955) |

The Muse Spark papers resolve five previously open questions with human review and passage-level AI attribution. Atlas is a machine-checked Lean 4 library of 45,000+ declarations autoformalized from 26 textbooks.

## Other Labs & Collaborations

Results from additional organizations, and collaborations spanning multiple companies.

| Result | Date | Organization / System | Reference |
|---|---|---|---|
| Erdős problem #728 | 2026-01-12 | Harmonic (Aristotle) + OpenAI (GPT-5.2 Pro) | [arXiv:2601.07421](https://arxiv.org/abs/2601.07421) |
| Erdős problem #124 | 2025-12 | Harmonic (Aristotle) | [erdosproblems.com/124](https://www.erdosproblems.com/124) |
| Sphere packing in dimensions 8 and 24, formalized | 2026-03 | Math, Inc. (Gauss) | [repo](https://github.com/math-inc/Sphere-Packing-Lean), [announcement](https://math.inc/sphere-packing) |
| Commutative algebra (Anderson 2014), automated resolution | 2026-04 | Rethlas + Archon | [arXiv:2604.03789](https://arxiv.org/abs/2604.03789) |
| Ghys conjecture (complex dim 3) | 2026-09 | Shanghai AI Lab (Intern-S2) | [arXiv:2609.37695](https://arxiv.org/abs/2609.37695) |
| Resolution of singularities in positive and mixed characteristic | 2026-12 | IAS / Princeton (anonymous) | [IAS page](https://www.math.ias.edu/~bhatt/resolutions/index.html) |
| Kourovka Notebook open problems in group theory | 2026 | Nilradical | [repo](https://github.com/alunik/kourovka-lean) |
| Tau Ceti (AI-written Lean 4 library) | 2026 | Tau Ceti | [repo](https://github.com/TauCetiProject/TauCeti) |
| DeepSeek-Prover V1 / V2 / DeepSeek-Math | 2024-2025 | DeepSeek | [V1](https://arxiv.org/abs/2405.14333), [V2](https://arxiv.org/abs/2504.21801), [Math](https://arxiv.org/abs/2402.03300) |

Repositories: [`deepseek-ai/DeepSeek-Prover-V1.5`](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5), [`deepseek-ai/DeepSeek-Prover-V2`](https://github.com/deepseek-ai/DeepSeek-Prover-V2), [`frenzymath/HolomorphicAnosov`](https://github.com/frenzymath/HolomorphicAnosov)

## Excluded

- SpaceX / xAI / Grok (SpaceX Super Intelligence): as of December 2026 there is no published open-problem resolution or significant Lean, Coq, or Isabelle formalization. Their public work is coding, engineering, and knowledge-work benchmarks plus earlier competition evals. Excluded per [`METHODOLOGY.md`](METHODOLOGY.md).

## Comparison

| Dimension | OpenAI | Anthropic | Google DeepMind | Axiom Math | Meta |
|---|---|---|---|---|---|
| Style | LLM depth + scale | LLM depth, verified | Neuro-symbolic breadth | Formalization at scale | Human-AI collaboration |
| Headline | ERH, abc, BSD rank, smooth 4D Poincare (disproved) | RH and GRH, abc, FLT | AlphaProof Nexus, Erdős | CFSG | Muse Spark papers |
| Millennium Prize | Navier-Stokes, RH, BSD rank (proposed); Yang-Mills (partial) | RH, Navier-Stokes (proposed); Yang-Mills (partial) | - | - | - |
| Lean formalized | ~42% of results | FLT, GRH, abc, ETH | AlphaProof, Nexus, Formal Papers | CFSG | AutoformBot, Atlas |

Note: Millennium Prize entries reflect proposed solutions, not official Clay Mathematics Institute recognition. See [`CORRECTIONS.md`](CORRECTIONS.md).

## Methodology

Results are classified across four independent dimensions: publication status, formal verification, mathematical contribution, and human involvement. See [`METHODOLOGY.md`](METHODOLOGY.md).

The machine-readable dataset lives in [`data/results.json`](data/results.json), with the schema in [`data/schema.json`](data/schema.json) and a validator in [`scripts/validate_results.py`](scripts/validate_results.py).

## Corrections

Corrections, rediscoveries, retractions, and disputed results are tracked in [`CORRECTIONS.md`](CORRECTIONS.md).

## Contributing

Contributions welcome, from humans and AI agents alike.

- Humans: see [`CONTRIBUTING.md`](CONTRIBUTING.md).
- AI agents: see [`AGENTS.md`](AGENTS.md).

## License

The list is [MIT](LICENSE)-licensed. The linked papers and proofs retain their own licenses.
