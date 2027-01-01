# Corrections and disputed results

This file tracks corrections, rediscoveries, retractions, and disputes. Most AI achievement lists celebrate successes; this one also records what changed.

## Entries

### January 2027 update

Checked on January 1, 2027 against repositories, papers, and recheck pages.

- Missing results: this list had left out several results from 2026, among them the cycle double cover, Erdős-Sós, Sendov, Crouzeix, Köthe, Courtade-Kumar, and Aaronson-Ambainis conjectures, 3SUM and APSP, the ten advances by OpenAI, most of OpenAI's October release, and the Cogentic papers by Google. They are now included.
- Independence of odd zeta values (OpenAI): changed from formally verified to rechecked. Sutherland's page on Leopoldt's conjecture also covers this statement.
- Schanuel's conjecture (OpenAI): the same page shows that the p-adic form passed every check. The previous entry said that only the complex form had been rechecked.
- Arithmetic tensor curve (OpenAI): all 88 of Sutherland's checks passed on January 1. They cover eleven formal statements. He does not assess whether these statements say what the papers claim.
- Navier-Stokes (Alpöge and Buckmaster): the program that checks the numerical certificate is now public. The check uses interval arithmetic outside Lean, so the record stays partial.
- Random k-SAT threshold (OpenAI): David Gamarnik's exposition credits an earlier resolution to Carenini.
- Erdős-Hajnal conjecture for paths (Google): the authors state that Tung Nguyen was first.
- Sources: [Leopoldt recheck](https://math.mit.edu/~drew/leopoldt/), [arithmetic tensor curve recheck](https://math.mit.edu/~drew/arithmetic-tensor-curve/), [certificate](https://github.com/tristanbuckmaster/navier-stokes/tree/main/certificate), [arXiv:2611.10139](https://arxiv.org/abs/2611.10139), [Erdős-Hajnal notes](https://github.com/google-deepmind/superhuman/blob/main/FutureMath/Erdos-Hajnal/README.md)

### Review of this list, December 31, 2026

Two external audits and a follow-up review were checked against primary sources. These entries were wrong or incomplete in this list; the results themselves did not change.

- Gemini Erdős survey (Google DeepMind): the counts came from the abstract, not from the revised paper. See the entry below.
- Ghys conjecture: the sole author is Jiesong Zhang; Disheng Xu is acknowledged, not an author. The theorem covers codimension one in general, not only complex dimension three, and the Lean proof assumes one classical theorem.
- Weakly quasi-complete rings: Rethlas and Archon are systems, not organizations. The authors are at Peking University, IQuest Research, and other institutions.
- Resolution of singularities: no source documents that AI found the proof. The entry is now marked as unconfirmed provenance and left out of discovery counts.
- Erdős problem #124: the proof covers the first of two questions. The problem is still listed as open.
- Fel's conjecture (Axiom Math): now listed as peer reviewed, with the journal reference.
- Fermat's Last Theorem (Anthropic) and four-dimensional Yang-Mills (OpenAI): independent checks exist and are now credited in the verification status.
- SU(2) Yang-Mills (Sussman and Alpöge) and the IMO 2024 result (Google DeepMind): changed from formally verified to partial. Lean covers one observable in the first and three of the four solved problems in the second.
- Exponential Time Hypothesis, VP and VNP, matrix multiplication, and exotic four-spheres: the contribution type now matches across labs.

### Follow-up audit, December 31, 2026

A second audit covered all 75 records and was checked against primary sources again. Changes:

- Kourovka Notebook (Nilradical): changed from formally verified to partial. Problem 21.35 assumes two published theorems.
- Schanuel's conjecture (OpenAI): the independent recheck covers the complex conjecture, not the p-adic form.
- Stack-sorting fibers (Axiom Math): the record holds a conditional theorem and an unconditional counterexample. Title and contribution type now say so.
- Aletheia and Gemini Deep Think papers (Google DeepMind): no longer marked as autonomous as a whole. The authors describe one autonomous paper, one collaborative paper, and mostly interactive case studies.
- Tau Ceti: changed from autonomous to AI-led, because humans own the roadmap.
- Dates: Jacobian counterexample July 20 (UTC), Erdős #124 November 29, 2025, band matrices November 11, stack-sorting November 10, and the Euler paper by Alpöge, Buckmaster, and Coiculescu November 19.
- Gemini Erdős survey: the link now points to version 3, where the listed counts come from.
- Sources: [21.35 formalization](https://github.com/alunik/kourovka-lean/blob/main/docs/nilradical-21.35/README.md), [Schanuel recheck](https://math.mit.edu/~drew/schanuel/), [arXiv:2602.10177](https://arxiv.org/abs/2602.10177), [arXiv:2602.03837](https://arxiv.org/abs/2602.03837), [Erdős #124 thread](https://www.erdosproblems.com/forum/thread/124)

### Conditional formal proofs

These Lean proofs are complete, but only relative to mathematical results that they assume. This list previously marked the last four as formally verified.

- Bounded gaps between primes (OpenAI): three explicit input axioms.
- Extended Riemann Hypothesis for totally real and CM fields (Axiom Math): three published theorems, on the averaged Colmez and Brumer-Stark conjectures.
- Log-concavity of stack-sorting fibers (Axiom Math): results of Brändén and Huh, among others. The counterexample in the same paper is unconditional.
- Ghys conjecture (Zhang, Peking University): homotopy torus rigidity, proved by Hsiang and Wall in 1969.
- Kourovka Problem 21.35 (Nilradical): Thompson's classification of minimal simple groups, and a statement on commutators in finite quasisimple groups.
- Sources: [PrimeGaps186](https://github.com/openai/PrimeGaps186), [erh-totally-real](https://github.com/AxiomMath/erh-totally-real), [LogNarayana](https://github.com/AxiomMath/LogNarayana), [HolomorphicAnosov](https://github.com/frenzymath/HolomorphicAnosov)

### Google DeepMind, Gemini Erdős survey

- Original claim: 700 problems surveyed, 4 proved.
- Correction: Table 1 of the revised paper (arXiv v3) reports 13 problems: 2 autonomous resolutions (#652, #1051), 2 partial solutions (#654, #1040), 4 independent rediscoveries, and 5 solutions identified in the literature.
- Note: the arXiv abstract still says 5 novel and 8 existing solutions. This list used those numbers until December 31, 2026.
- Source: [arXiv:2601.22401 v3](https://arxiv.org/abs/2601.22401v3)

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

- Birch and Swinnerton-Dyer, December 19 (OpenAI): the rank equality over Q only. The December 25 release proves the full formula over number fields.
- Riemann hypothesis for elliptic curves (OpenAI): higher symmetric powers are not formalized.
- Tate conjecture for divisors (OpenAI): formalized in dimension at most two over finite fields.
- Mumford-Tate for abelian varieties (OpenAI): not covered by the Lean formalization. This list previously marked it as partial.
- Strongly polynomial linear programming (OpenAI): formalized for rational data only.
- Beal's conjecture and exotic four-spheres (OpenAI): the Lean proof differs from the argument in the paper.
- Navier-Stokes (Alpöge and Buckmaster): the interval-arithmetic check of the certificate is not formalized. This list previously marked it as formally verified.
- Sources: [OpenAI scope notes](https://github.com/openai/math/tree/main/lean/docs), [Navier-Stokes repository](https://github.com/tristanbuckmaster/navier-stokes)

### Yang-Mills constructions (OpenAI, Sussman and Alpöge)

- Status: existence results only. Neither construction claims a mass gap, so neither solves the Millennium problem.
- Correction: the review group found OpenAI's own formal statement slightly too weak at first to establish that the constructed theory is Yang-Mills theory. The code later passed the group's stronger tests.
- Still under review: whether the perturbative matching in OpenAI's November code is standard Yang-Mills perturbation theory.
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

- OpenAI withdrew three papers on October 7, 2026 due to a sign error in Weil classes. They covered Weil classes on split abelian eightfolds, Kuga-Satake correspondences for K3 surfaces, and the rational Hodge conjecture for products of K3 surfaces.
- Source: [openai/math history.md](https://github.com/openai/math/blob/main/history.md)

### OpenAI, finiteness of Tate-Shafarevich groups

- On December 25, 2026 OpenAI corrected one sentence, a generator count in the proof of Proposition 18.3. The theorem is unchanged.
- Source: [openai/math history.md](https://github.com/openai/math/blob/main/history.md)

### Challenge files changed after a first rejection

- abc and Vojta (OpenAI): on December 12, Comparator rejected one abc challenge and three Vojta challenges, because the same auxiliary terms were generated differently in the challenge and in the solution. OpenAI adjusted the challenge files. The proofs are unchanged, and every check then passed.
- Sources: [abc](https://math.mit.edu/~drew/abc/), [Vojta](https://math.mit.edu/~drew/vojta/)

### Kernel checks that did not finish

- Birch and Swinnerton-Dyer over number fields (OpenAI): on the published commit, Lean's own kernel ran out of memory on nine of eleven challenges. With two author patches to solution files all 88 checks passed. The statements are the same.
- Schanuel's conjecture and Zilber-Pink (OpenAI): one full replay with Lean's own kernel did not finish. The same replay with lean4lean passed, and nothing was rejected.
- Sources: [full BSD](https://math.mit.edu/~drew/full-bsd/), [Schanuel](https://math.mit.edu/~drew/schanuel/), [Zilber-Pink](https://math.mit.edu/~drew/zilber-pink/)

### Millennium Prize Problems

- The Clay Mathematics Institute still lists the Riemann Hypothesis and Navier-Stokes as active problems, and the Poincaré conjecture as solved.
- Proposed AI solutions to RH, Navier-Stokes, and the Birch and Swinnerton-Dyer conjecture do not have official Millennium Prize recognition.
- CMI issued statements on September 10 and 11, 2026 (Navier-Stokes) and an update now dated December 23, 2026. The update calls Alpöge's RH announcement "a moment of enormous historic significance" and OpenAI's December 19 BSD release comparable in importance. It says that rigorous human understanding still has to be established. It predates OpenAI's releases of December 25 (full BSD formula) and December 31 (unforced Navier-Stokes).
- Sources: [CMI update (Dec 23)](https://www.claymath.org/news/millennium-prize-problems-update/), [Navier-Stokes announcement (Sep 11)](https://www.claymath.org/news/navier-stokes-announcement/), [Millennium Prize Problems](https://www.claymath.org/millennium-problems/)

### Harmonic, Erdős problem #124

- Status: partial resolution. The kernel-verified proof answers the first of two questions. The problem page lists the problem as open and notes ambiguity about which statement Erdős intended.
- Source: [erdosproblems.com/124](https://www.erdosproblems.com/124)

## Categories tracked

- Rediscoveries: results already established in obscure literature.
- Retractions: withdrawn papers and invalidated proofs.
- Statement mismatches: formal proofs that establish a different proposition than intended.
- Partial solutions presented too broadly.
- Attribution corrections: previously uncredited human contributions.
- Verification changes: results subsequently independently checked or challenged.
- Superseded results: stronger bounds or more general proofs.
