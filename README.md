# Awesome AI Math

> A curated list of formal mathematics and theorem-proving research produced by frontier AI systems. Open problems solved, conjectures resolved, and proofs machine-verified in proof assistants (Lean and others) by major AI labs.

In 2026, frontier models moved past competition problems and began resolving open research questions, including two of the seven Millennium Prize Problems.

Most of these results are preprints, not yet peer-reviewed. Lean verification is the strongest signal of correctness available today, but independent review is still catching up.

## Contents

- [OpenAI](#openai)
- [Anthropic](#anthropic)
- [Google DeepMind](#google-deepmind)
- [Chinese Labs](#chinese-labs)
- [Comparison](#comparison)
- [Contributing](#contributing)
- [License](#license)

## OpenAI

[`openai/math`](https://github.com/openai/math): 748 manuscripts across 379 result families, with about 42% of top-line results formally verified in Lean. See [`history.md`](https://github.com/openai/math/blob/main/history.md) for the changelog and [`CONTENTS.md`](https://github.com/openai/math/blob/main/CONTENTS.md) for the full index.

| Result | Date | Notes |
|---|---|---|
| Extended Riemann Hypothesis (Dedekind zeta) | 2026-12-12 | Family 384; implies RH over the rationals |
| abc conjecture (explicit bound) | 2026-12-12 | Family 383 |
| Vojta's conjecture / Bombieri-Lang | 2026-12-12 | Family 383 |
| Effective Zilber-Pink | 2026-12-12 | Family 383 |
| Schanuel's conjecture | 2026-12-11 | Family 382 (transcendence) |
| Mumford-Tate for abelian varieties | 2026-12-11 | Family 382 |
| Independence of odd zeta values | 2026-12-11 | Family 382 |
| Exotic four-spheres | 2026-12-04 | Family 381 (Khovanov homology) |
| Smooth Poincaré conjecture | 2026-12-04 | Family 381 |
| Matrix multiplication exponent = 9/4 | 2026-11-24 | Breaks Strassen's barrier |
| Strongly polynomial linear programming | 2026-11-24 | Resolves Smale's 9th problem |
| VP ≠ VNP | 2026-11-23 | Algebraic analogue of P ≠ NP |
| ETH is false | 2026-10-26 | Subexponential 3-SAT algorithm |
| Navier-Stokes (Millennium Prize) | 2026-09-08 | 166-page proof |

A unifying thread is OpenAI's arithmetic tensor geometry, a framework that emerged from the matrix-multiplication work and proved useful for transcendence and number theory.

## Anthropic

Claude is used for both formalization (machine-checking existing proofs) and novel results.

| Result | Date | Lead / Model | Verification |
|---|---|---|---|
| [Fermat's Last Theorem, formalized](https://www.anthropic.com/research/formalizing-fermats-last-theorem) | 2026-09-04 | Tianyi Peng / Claude | First complete computer-checked proof; 13M lines of Lean |
| [Generalized Riemann Hypothesis](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis) | 2026-11-20 | Levent Alpöge / Claude | 17.4M lines, reduced to 76K/300K (Sernau); verified by Lean FRO |
| [Riemann zeta zero bound 41.6% to 67.2%](https://www.anthropic.com/research/riemann-zeta) | 2026-08-10 | Jarred Sumner / Claude | [arXiv:2609.02882](https://arxiv.org/abs/2609.02882) |
| Jacobian conjecture counterexample (dim 3) | 2026-07-19 | Alpöge / Claude Fable 5 | Independently verified |
| Hadamard matrices (12 new orders below 2000) | 2026-08-12 | Alpöge, Voinov, Reynolds-Haertle / Claude | Computer-verified |
| abc / Vojta / ERH (statements only) | 2026-12-07 | Alpöge / Claude | Formal statements released, no proofs |

Repositories: [`anthropics/fermats-last-theorem`](https://github.com/anthropics/fermats-last-theorem), [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean), [`rh-lean-roadmap/rh-lean-roadmap`](https://github.com/rh-lean-roadmap/rh-lean-roadmap)

Key figure: [Levent Alpöge](https://en.wikipedia.org/wiki/Levent_Alp%C3%B6ge) (Anthropic since 2024), credited with GRH, FLT, Jacobian, Hadamard, Hopf, and Navier-Stokes (with Tristan Buckmaster).

## Google DeepMind

A neuro-symbolic approach (RL + Lean; LLM + symbolic engine), emphasizing breadth over single grand conjectures.

| Result | Date | System | Reference |
|---|---|---|---|
| Matrix multiplication algorithms | 2022-10 | AlphaTensor | [Nature](https://www.nature.com/articles/s41586-022-05172-4) |
| Cap set + bin packing | 2023-12 | FunSearch | [Nature](https://www.nature.com/articles/s41586-023-06924-6) |
| IMO geometry (25/30) | 2024-01 | AlphaGeometry | [Nature](https://www.nature.com/articles/s41586-023-06747-5) |
| IMO silver-medal level (28/42) | 2024-07 | AlphaProof + AlphaGeometry 2 | [Nature](https://www.nature.com/articles/s41586-025-09833-y) |
| Algorithmic discovery (Strassen 49 to 48, kissing numbers) | 2025-05 | AlphaEvolve | [arXiv:2506.13131](https://arxiv.org/abs/2506.13131) |
| Erdős problems survey (700 surveyed, 4 proved) | 2026-02 | Gemini | [arXiv:2601.22401](https://arxiv.org/abs/2601.22401) |

Repositories: [`google-deepmind/alphatensor`](https://github.com/google-deepmind/alphatensor), [`google-deepmind/funsearch`](https://github.com/google-deepmind/funsearch), [`google-deepmind/alphageometry`](https://github.com/google-deepmind/alphageometry), [`google-deepmind/alphaevolve`](https://github.com/google-deepmind/alphaevolve)

## Chinese Labs

Strong in formal theorem-proving infrastructure, with a few open-problem results, mostly via a human plus AI collaboration pattern.

| Result | Date | Lab / Model | Reference |
|---|---|---|---|
| DeepSeek-Prover V1 | 2024 | DeepSeek | [arXiv:2405.14333](https://arxiv.org/abs/2405.14333) |
| DeepSeek-Prover V2 | 2025 | DeepSeek | [arXiv:2504.21801](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Math | 2024 | DeepSeek | [arXiv:2402.03300](https://arxiv.org/abs/2402.03300) |
| Ghys conjecture (complex dim 3) | 2026-10 | Shanghai AI Lab (Intern-S2) | [arXiv:2609.37695](https://arxiv.org/abs/2609.37695) |
| Commutative algebra (Anderson 2014) | 2026-04 | - | [arXiv:2604.03789](https://arxiv.org/abs/2604.03789) |

Repositories: [`deepseek-ai/DeepSeek-Prover-V1.5`](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5), [`deepseek-ai/DeepSeek-Prover-V2`](https://github.com/deepseek-ai/DeepSeek-Prover-V2), [`frenzymath/HolomorphicAnosov`](https://github.com/frenzymath/HolomorphicAnosov) (Ghys Lean formalization)

## Comparison

| Dimension | OpenAI | Anthropic | Google DeepMind | Chinese labs |
|---|---|---|---|---|
| Style | LLM depth + scale | LLM depth, verified | Neuro-symbolic breadth | Infrastructure + human/AI collaboration |
| Headline | ERH, abc, Poincaré | GRH (verified), FLT | IMO silver, Erdős x4 | Ghys 3D, DeepSeek-Prover |
| Millennium Prize | Navier-Stokes | RH (Alpöge) | - | - |
| Lean formalized | ~42% of results | FLT + GRH | AlphaProof | DeepSeek-Prover, Ghys |
| Scale | 748 manuscripts | dozens | dozens | a few |

## Contributing

Contributions welcome, from humans and AI agents alike.

- Humans: see [`CONTRIBUTING.md`](CONTRIBUTING.md).
- AI agents: see [`AGENTS.md`](AGENTS.md).

The short version: results must come from a frontier AI system, link primary sources (arXiv, Nature, lab blog, GitHub), and mark the verification status.

## License

The list is [MIT](LICENSE)-licensed. The linked papers and proofs retain their own licenses.
