# Methodology

This file defines what belongs in `awesome-ai-math` and how each result is classified.

## Inclusion criteria

A result qualifies if it was produced with a frontier AI system and it either:

- resolves an open research problem, or
- formalizes a significant result in a proof assistant (Lean, Coq, Isabelle).

Benchmark scores and competition-problem solutions on their own do not qualify. This list is about frontier research mathematics.

Exception: if a significant result has no documented AI origin but is widely discussed as AI-assisted, it can be listed with `provenance: UNCONFIRMED`. Such entries are left out of discovery counts.

Note on categories: the dataset also carries `BENCHMARK` and `INFRASTRUCTURE` entries (for example, IMO results and theorem-proving systems). These are context, not discoveries. The core index is the `DISCOVERY` and `FORMALIZATION` entries; benchmarks and infrastructure are kept for completeness and are marked as such.

## Verification dimensions

Each result is assessed along four independent dimensions. A single label such as "verified" is not enough, because publication, formalization, novelty, and autonomy are separate questions.

### Publication status

- `ANNOUNCED` - made public by the authors without a manuscript; code or formal proofs may be available
- `PREPRINT` - the authors' own manuscript is posted but not peer-reviewed
- `UNDER_REVIEW` - submitted to a venue
- `PEER_REVIEWED` - published in a journal after review
- `WITHDRAWN` - retracted or withdrawn

Papers by other people never change this status. An independent exposition of an announced result is recorded as a reference, and the result stays `ANNOUNCED`.

### Formal verification

- `NONE` - no machine-checked proof
- `STATEMENT_ONLY` - the statement is formalized, the proof is not
- `PARTIAL` - part of the result is machine-checked, or the proof assumes other mathematical results
- `FORMALLY_VERIFIED` - a proof assistant checks the full proof
- `INDEPENDENTLY_RECHECKED` - the full proof was also checked by a second, independent group

The field `verification_scope` says how much of the result named in the title is covered:

- `FULL` - the whole result, using only the standard axioms of the proof assistant
- `CONDITIONAL` - a complete proof that assumes additional mathematical results
- `PARTIAL` - only part of the result
- `STATEMENT_ONLY` - the statement without a proof

Notes list parts of a paper that go beyond the title and are not formalized. None of these labels says that the formal statement means what the paper claims. That needs a human reader, and where it is disputed, the notes and [`CORRECTIONS.md`](CORRECTIONS.md) say so.

### Mathematical contribution

- `NEW_THEOREM` - a result not previously known
- `OPEN_PROBLEM_RESOLUTION` - resolves a known open problem
- `COUNTEREXAMPLE` - disproves a conjecture
- `IMPROVED_BOUND` - improves an existing bound
- `NEW_PROOF` - a new proof of a known result
- `FORMALIZATION` - machine-checking an existing proof
- `REDISCOVERY` - a result previously established elsewhere
- `ALGORITHMIC_DISCOVERY` - a new algorithm
- `MIXED` - a study that combines several of the above
- `REASONING_MODEL`, `THEOREM_PROVER`, `FORMAL_LIBRARY` - for `INFRASTRUCTURE` entries

### Human involvement

- `AI_AUTONOMOUS` - the AI worked with minimal human guidance
- `AI_LED` - the AI did most of the work, humans verified
- `HUMAN_AI_COLLABORATION` - joint work
- `HUMAN_LED_AI_ASSISTED` - humans led, AI assisted
- `AI_FORMALIZATION_ONLY` - the AI only formalized a human proof
- `UNDISCLOSED` - the division of labor is not reported

## Attribution and dates

- `organizations` lists the lab that released the result. For work by individuals, it lists the lab that employs an author or whose system was central, and the notes say if the work was personal.
- `systems` lists AI systems, not organizations.
- `publication_date` is the first public release by the authors, not the date of a later version or journal issue.
- `autonomy_basis` says who reported the division of labor. It is almost always the authors.

## Important distinction

Formal verification establishes that a conclusion follows from given definitions and assumptions. It does not by itself establish novelty, correct interpretation of the research question, or autonomous discovery.

A result can be machine-verified, unpublished, independently reproduced, and still awaiting mathematical scrutiny, all at the same time.

## Sources

Prefer primary sources: arXiv, Nature, the lab's own blog, or the official repository. Avoid secondary news coverage as the sole reference for a claim.

Each entry in `references` has two independent labels:

- `type` - what the source is: `JOURNAL_ARTICLE`, `PREPRINT`, `TECHNICAL_REPORT`, `REPOSITORY`, `ARCHIVE`, or `ANNOUNCEMENT`
- `role` - what it does for this result: `PRIMARY_RESEARCH`, `ORIGINAL_ANNOUNCEMENT`, `FORMAL_PROOF`, `INDEPENDENT_VERIFICATION`, `INDEPENDENT_EXPOSITION`, `SUPPORTING_EVIDENCE`, or `RELATED_WORK`

A DOI identifies a specific work. It does not certify the claim, and a DOI on a paper by other people is not a publication of the original result. CI compares every DOI with its registered title.
