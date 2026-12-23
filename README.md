# Awesome AI Math

[![Validate data](https://github.com/alvarlaigna/awesome-ai-math/actions/workflows/validate.yml/badge.svg)](https://github.com/alvarlaigna/awesome-ai-math/actions/workflows/validate.yml)
[![Website](https://img.shields.io/badge/website-live-0b6bcb)](https://alvarlaigna.github.io/awesome-ai-math/)
[![License](https://img.shields.io/badge/license-MIT-1a7f37)](LICENSE)

> A curated, evidence-based index of AI-assisted mathematical discovery, formal proofs, and open problem resolutions by frontier AI systems.

2026 marked an inflection point for AI-assisted mathematics. Beyond competition mathematics, frontier AI systems began producing proposed solutions to longstanding open research problems, including Millennium Prize Problems, alongside large-scale machine-verified formalizations. This repository tracks these developments, their supporting evidence, verification status, and independent assessment.

See [`METHODOLOGY.md`](METHODOLOGY.md) for how results are classified and [`CORRECTIONS.md`](CORRECTIONS.md) for corrections and disputed results.

Live searchable index: https://alvarlaigna.github.io/awesome-ai-math/

The complete, machine-readable dataset (48 results) lives in [`data/results.json`](data/results.json). This README is a curated summary.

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

[`openai/math`](https://github.com/openai/math): 748 manuscripts across 379 result families, with about 42% of top-line results formally verified in Lean. Papers are linked to their preprint below; the full index is in [`CONTENTS.md`](https://github.com/openai/math/blob/main/CONTENTS.md).

| Result | Date | Reference |
|---|---|---|
| Extended Riemann Hypothesis (Dedekind zeta) | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) |
| abc conjecture (explicit bound) | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) |
| Vojta's conjecture / Bombieri-Lang | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf) |
| Effective Zilber-Pink | 2026-12-12 | [paper](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) |
| Schanuel's conjecture | 2026-12-11 | [paper](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf) |
| Mumford-Tate for abelian varieties | 2026-12-11 | [paper](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/paper.pdf) |
| Independence of odd zeta values | 2026-12-11 | [paper](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf) |
| Exotic four-spheres (disproves the smooth Poincare conjecture) | 2026-12-04 | [paper](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) |
| Matrix multiplication exponent = 9/4 | 2026-11-24 | [paper](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) |
| Strongly polynomial linear programming | 2026-11-24 | [paper](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) |
| VP ≠ VNP | 2026-11-23 | [paper](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf) |
| ETH is false | 2026-10-26 | [paper](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf) |
| Zero-free region Re(s) > 11/12 for the zeta function | 2026-10-05 | [paper](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/paper2.pdf) |
| Navier-Stokes (Millennium Prize) | 2026-09-08 | [announcement](https://openai.com/index/navier-stokes-solution/), [Lean repo](https://github.com/openai/NavierStokesAndEuler) |
| Erdős unit distance conjecture, disproved | 2026-05-20 | [announcement](https://openai.com/index/model-disproves-discrete-geometry-conjecture/), [arXiv:2605.20695](https://arxiv.org/abs/2605.20695) |

Additional results documented in the repository include the Hodge conjecture for CM abelian varieties, Kakeya and Stein restriction conjecture results, and an improved prime gap bound of 186.

## Anthropic

Claude is used for both formalization (machine-checking existing proofs) and novel results.

| Result | Date | Lead / Model | Verification |
|---|---|---|---|
| [Fermat's Last Theorem, formalized](https://www.anthropic.com/research/formalizing-fermats-last-theorem) | 2026-09-04 | Tianyi Peng / Claude | 13M lines of Lean |
| [Generalized Riemann Hypothesis for Dirichlet L-functions](https://github.com/lsernau/grh-lean) | 2026-11-20 | Levent Alpöge / Claude | Lean-verified by Lean FRO |
| [Riemann zeta zero bound 41.6% to 67.2%](https://www.anthropic.com/research/riemann-zeta) | 2026-08-10 | Jarred Sumner / Claude | [arXiv:2609.02882](https://arxiv.org/abs/2609.02882) |
| Jacobian conjecture counterexample (dim 3) | 2026-07-19 | Alpöge / Claude Fable 5 | Independently verified |
| Hadamard matrices (12 new orders below 2000) | 2026-08-12 | Alpöge, Voinov, Reynolds-Haertle / Claude | Computer-verified |
| Hopf's problem (complex structure on S6) | 2026-08-23 | Alpöge / Claude | Third-party Lean formalization |
| Carathéodory conjecture counterexample | 2026-08-19 | Alpöge, John-Paul Smith / Claude | Explicit counterexample |
| Navier-Stokes and 3D Euler blow-up | 2026-08-15 | Alpöge, Buckmaster / Claude + Codex | Lean-verified |
| abc / Vojta / ERH (statements only) | 2026-12-07 | Alpöge / Claude | Formal statements released, no proofs |

Repositories: [`anthropics/fermats-last-theorem`](https://github.com/anthropics/fermats-last-theorem), [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean), [`rh-lean-roadmap/rh-lean-roadmap`](https://github.com/rh-lean-roadmap/rh-lean-roadmap)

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
| Classification of Finite Simple Groups (CFSG), formalized | 2026-10 | [AxiomMath/CFSG](https://github.com/AxiomMath/CFSG), [announcement](https://axiommath.ai/research/the-enormous-theorem-formalized/) |
| Extended Riemann Hypothesis for totally real and CM fields | 2026-11 | [AxiomMath/erh-totally-real](https://github.com/AxiomMath/erh-totally-real) |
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
| Commutative algebra (Anderson 2014), automated resolution | 2026-04 | Rethlas + Archon | [arXiv:2604.03789](https://arxiv.org/abs/2604.03789) |
| Ghys conjecture (complex dim 3) | 2026-10 | Shanghai AI Lab (Intern-S2) | [arXiv:2609.37695](https://arxiv.org/abs/2609.37695) |
| Resolution of singularities in positive and mixed characteristic | 2026-12 | IAS / Princeton (anonymous) | [IAS page](https://www.math.ias.edu/~bhatt/resolutions/index.html) |
| Division-free resultants, all-density modular subset-sum, and elliptic-curve syzygies | 2026-12-17 | DX Research Group (Amnesic Orchestration) | [arXiv:2612.29654](https://arxiv.org/abs/2612.29654), [arXiv:2612.29781](https://arxiv.org/abs/2612.29781), [repo](https://github.com/ProjectDXAI/math) |
| Kourovka Notebook open problems in group theory | 2026 | Nilradical | [repo](https://github.com/alunik/kourovka-lean) |
| Tau Ceti (AI-written Lean 4 library) | 2026 | Tau Ceti | [repo](https://github.com/TauCetiProject/TauCeti) |
| DeepSeek-Prover V1 / V2 / DeepSeek-Math | 2024-2025 | DeepSeek | [V1](https://arxiv.org/abs/2405.14333), [V2](https://arxiv.org/abs/2504.21801), [Math](https://arxiv.org/abs/2402.03300) |

Repositories: [`deepseek-ai/DeepSeek-Prover-V1.5`](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5), [`deepseek-ai/DeepSeek-Prover-V2`](https://github.com/deepseek-ai/DeepSeek-Prover-V2), [`frenzymath/HolomorphicAnosov`](https://github.com/frenzymath/HolomorphicAnosov), [`ProjectDXAI/math`](https://github.com/ProjectDXAI/math)

## Excluded

- SpaceX / xAI / Grok (SpaceX Super Intelligence): as of December 2026 there is no published open-problem resolution or significant Lean, Coq, or Isabelle formalization. Their public work is coding, engineering, and knowledge-work benchmarks plus earlier competition evals. Excluded per [`METHODOLOGY.md`](METHODOLOGY.md).

## Comparison

| Dimension | OpenAI | Anthropic | Google DeepMind | Axiom Math | Meta |
|---|---|---|---|---|---|
| Style | LLM depth + scale | LLM depth, verified | Neuro-symbolic breadth | Formalization at scale | Human-AI collaboration |
| Headline | ERH, abc, Poincare | GRH (verified), FLT | AlphaProof Nexus, Erdős | CFSG | Muse Spark papers |
| Millennium Prize | Navier-Stokes (proposed) | RH (proposed) | - | - | - |
| Lean formalized | ~42% of results | FLT + GRH | AlphaProof, Nexus, Formal Papers | CFSG | AutoformBot, Atlas |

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
