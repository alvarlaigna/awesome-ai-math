# Contributing to Awesome AI Math

Thanks for wanting to contribute — this list stays alive because people (and agents) care enough to keep it accurate and complete. 💙

This list tracks **frontier AI systems solving open math problems and formalizing proofs**. If you've found a result that belongs here, spotted a broken link, or want to fix an error, you're in the right place.

## What belongs here

A result qualifies if it was produced **by a frontier AI system** — a lab's research model (OpenAI, Anthropic, Google DeepMind, DeepSeek, and similar) — and one of the following holds:

- It solves an **open research problem** (not a benchmark or competition exercise), or
- It is a **formalization** of a significant result in a proof assistant (Lean, Coq, Isabelle, …).

> A *benchmark score* or *competition-problem solution* on its own generally does **not** belong here. This list is about frontier **research** mathematics.

## How to contribute

1. **Fork** the repository and create a branch.
2. Add or edit the relevant lab's table in [`README.md`](README.md).
3. Keep the format: `| Result | Date | System / Lead | Reference |`.
4. Link a **primary source** — arXiv, Nature, the lab's own blog, or an official GitHub repository.
5. Mark the **verification status** honestly (see below).
6. Open a **pull request** with a short description of what changed and why.

### Verification status

Always be transparent about how well a result has been checked:

| Label | Meaning |
|---|---|
| 🟢 **Peer-reviewed** | Published in a journal after formal review |
| 🔵 **Machine-verified** | Proof checked by Lean / Coq / Isabelle |
| 🟡 **Preprint** | Posted but not yet peer-reviewed |
| ⚠️ **Claimed only** | Announced, but no proof released |

Most of 2026's results are still preprints — mark them as such rather than implying certainty.

## Style

- **English** throughout.
- **Neutral and factual** — this is a reference, not a lab leaderboard.
- Link the lab's repository or blog where possible.
- Keep descriptions to a single, factual line.

## Etiquette

- Be kind and constructive in discussions and pull-request reviews.
- Credit the original researchers and link their work.
- Unsure whether something belongs? **Open an issue first** and ask — better than guessing.

## License

By contributing, you agree that your contributions are licensed under the [MIT](LICENSE) license. The linked papers and proofs retain their own licenses.
