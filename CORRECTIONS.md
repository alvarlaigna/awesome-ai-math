# Corrections and disputed results

This file tracks corrections, rediscoveries, retractions, and disputes. Most AI achievement lists celebrate successes; this one also records what changed.

## Entries

### Google DeepMind, Gemini Erdős survey

- Original claim: 700 problems surveyed, 4 proved.
- Correction: the revised paper (arXiv v3) reports 5 seemingly novel autonomous solutions and 8 previously existing solutions identified.
- Reason: the authors revised their classification after identifying an independent rediscovery.
- Source: [arXiv:2601.22401 v3](https://arxiv.org/abs/2601.22401)

### Anthropic, abc / Vojta / ERH (December 2026)

- Original status: statements only. Alpöge announced 41 formal statements on December 7, 2026 without proofs.
- Update: Lean proofs were released on December 12. Andrew Sutherland (MIT) reports that all 41 statements are proved and pass independent kernel checks.
- Dispute: every identifier in the released code was replaced by a code. The Advisory Group on Mathematics and Artificial Intelligence criticized this on December 15. Sutherland published a readable edition on December 16, and a shorter rewrite followed on December 18.
- Open question: the statements rely on new definitions outside Mathlib. Sutherland's page states that whether they say what is intended is a separate question.
- Sources: [verification page](https://math.mit.edu/~drew/alpoge-anon-claude/), [readable edition](https://github.com/AndrewVSutherland/alpoge-anon-claude), [shorter rewrite](https://github.com/lsernau/abc-lean), [Quanta](https://www.quantamagazine.org/updates/transformation/among-a-new-set-of-huge-ai-generated-proofs-evidence-of-intentional-obfuscation/)

### Overlapping announcements, OpenAI and Anthropic

- abc, Vojta, Zilber-Pink, and ERH: Anthropic statements December 7, OpenAI papers and Lean proofs December 12, Anthropic Lean proofs December 12.
- Exponential Time Hypothesis: OpenAI October 26, Anthropic October 27 (UTC). Anthropic's paper describes the two results as independent and concurrent.
- This list records dates and does not assign priority.
- Sources: [openai/math history.md](https://github.com/openai/math/blob/main/history.md), [anthropics/formal-math](https://github.com/anthropics/formal-math/tree/main/eth)

### Lean scope narrower than the paper

- Birch and Swinnerton-Dyer (OpenAI): the rank equality over Q only. The leading coefficient is undetermined in general.
- Riemann hypothesis for elliptic curves (OpenAI): higher symmetric powers are not formalized.
- Tate conjecture for divisors (OpenAI): formalized in dimension at most two over finite fields.
- Mumford-Tate for abelian varieties (OpenAI): not covered by the Lean formalization. This list previously marked it as partial.
- Strongly polynomial linear programming (OpenAI): formalized for rational data only.
- Beal's conjecture and exotic four-spheres (OpenAI): the Lean proof differs from the argument in the paper.
- Navier-Stokes (Alpöge and Buckmaster): the interval-arithmetic check of the certificate is not formalized. This list previously marked it as formally verified.
- Sources: [OpenAI scope notes](https://github.com/openai/math/tree/main/lean/docs), [Navier-Stokes repository](https://github.com/tristanbuckmaster/navier-stokes)

### Yang-Mills constructions (OpenAI, Sussman and Alpöge)

- Status: existence results only. Neither construction claims a mass gap, so neither solves the Millennium problem.
- Correction: the review group found OpenAI's first public Lean theorem too weak to establish that the constructed theory is Yang-Mills theory. OpenAI submitted further code in November.
- Sources: [Yang-Mills group](https://github.com/yang-mills-group), [status summary, November 30](https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf)

### Riemann zeta zero bound, wrong paper linked

- Error in this list: the entry linked arXiv:2609.02882, a later, different proof by Youness Lamzouri.
- Correction: the Claude result is arXiv:2608.13637, by Levent Alpöge and Ralph Furman.
- Sources: [arXiv:2608.13637](https://arxiv.org/abs/2608.13637), [arXiv:2609.02882](https://arxiv.org/abs/2609.02882)

### Errors in the literature found during formalization

- Unbalanced Group Theorem (Axiom Math): counterexamples to an assertion used in one published route. The theorem has other proofs.
- Sphere packing (Math, Inc.): a sign error in dimension 8 and an incomplete step in dimension 24, both repaired in the formalization.
- Sources: [Hexagon 2610.00575](https://hexagonmath.org/2610.00575), [Sphere-Packing-Lean](https://github.com/math-inc/Sphere-Packing-Lean)

### OpenAI, October 2026 retractions

- OpenAI withdrew three papers on October 7, 2026 due to a sign error in Weil classes.
- Source: [openai/math history.md](https://github.com/openai/math/blob/main/history.md)

### Millennium Prize Problems

- The Clay Mathematics Institute still lists the Riemann Hypothesis and Navier-Stokes as active problems, and the Poincare conjecture as solved.
- Proposed AI solutions to RH, Navier-Stokes, and the Birch and Swinnerton-Dyer rank conjecture do not have official Millennium Prize recognition.
- CMI issued official statements on September 10 and 11, 2026 (Navier-Stokes) and December 4, 2026, calling Alpöge's RH announcement "a moment of enormous historic significance" while reaffirming that formal verification does not bypass CMI's requirement for rigorous human understanding and unhurried evaluation.
- Sources: [CMI update (Dec 4)](https://www.claymath.org/news/millennium-prize-problems-update/), [Navier-Stokes announcement (Sep 11)](https://www.claymath.org/news/navier-stokes-announcement/), [Millennium Prize Problems](https://www.claymath.org/millennium-problems/)

### Harmonic, Erdős problem #124

- Status: statement mismatch. The Lean proof is kernel-verified, but there is a debated formalization subtlety relative to the intended problem.
- Source: [erdosproblems.com/124](https://www.erdosproblems.com/124)

## Categories tracked

- Rediscoveries: results already established in obscure literature.
- Retractions: withdrawn papers and invalidated proofs.
- Statement mismatches: formal proofs that establish a different proposition than intended.
- Partial solutions presented too broadly.
- Attribution corrections: previously uncredited human contributions.
- Verification changes: results subsequently independently checked or challenged.
- Superseded results: stronger bounds or more general proofs.
