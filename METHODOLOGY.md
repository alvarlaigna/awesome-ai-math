# Methodology

This file defines what belongs in `awesome-ai-math` and how each result is classified.

## Inclusion criteria

A result qualifies if it was produced with a frontier AI system and it either:

- resolves an open research problem, or
- formalizes a significant result in a proof assistant (Lean, Coq, Isabelle).

Benchmark scores and competition-problem solutions on their own do not qualify. This list is about frontier research mathematics.

Note on categories: the dataset also carries `BENCHMARK` and `INFRASTRUCTURE` entries (for example, IMO results and theorem-proving systems). These are context, not discoveries. The core index is the `DISCOVERY` and `FORMALIZATION` entries; benchmarks and infrastructure are kept for completeness and are marked as such.

## Verification dimensions

Each result is assessed along four independent dimensions. A single label such as "verified" is not enough, because publication, formalization, novelty, and autonomy are separate questions.

### Publication status

- `ANNOUNCED` - announced, no artifact released
- `PREPRINT` - posted but not peer-reviewed
- `UNDER_REVIEW` - submitted to a venue
- `PEER_REVIEWED` - published in a journal after review
- `WITHDRAWN` - retracted or withdrawn

### Formal verification

- `NONE` - no machine-checked proof
- `STATEMENT_ONLY` - the statement is formalized, the proof is not
- `PARTIAL` - parts of the proof are machine-checked
- `FORMALLY_VERIFIED` - a proof assistant checks the full proof
- `INDEPENDENTLY_RECHECKED` - verified by a second, independent group

### Mathematical contribution

- `NEW_THEOREM` - a result not previously known
- `OPEN_PROBLEM_RESOLUTION` - resolves a known open problem
- `COUNTEREXAMPLE` - disproves a conjecture
- `IMPROVED_BOUND` - improves an existing bound
- `NEW_PROOF` - a new proof of a known result
- `FORMALIZATION` - machine-checking an existing proof
- `REDISCOVERY` - a result previously established elsewhere
- `ALGORITHMIC_DISCOVERY` - a new algorithm

### Human involvement

- `AI_AUTONOMOUS` - the AI worked with minimal human guidance
- `AI_LED` - the AI did most of the work, humans verified
- `HUMAN_AI_COLLABORATION` - joint work
- `HUMAN_LED_AI_ASSISTED` - humans led, AI assisted
- `AI_FORMALIZATION_ONLY` - the AI only formalized a human proof
- `UNDISCLOSED` - the division of labor is not reported

## Important distinction

Formal verification establishes that a conclusion follows from given definitions and assumptions. It does not by itself establish novelty, correct interpretation of the research question, or autonomous discovery.

A result can be machine-verified, unpublished, independently reproduced, and still awaiting mathematical scrutiny, all at the same time.

## Sources

Prefer primary sources: arXiv, Nature, the lab's own blog, or the official repository. Avoid secondary news coverage as the sole reference for a claim.
