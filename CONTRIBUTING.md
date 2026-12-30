# Contributing to Awesome AI Math

Thanks for contributing. This list tracks frontier AI systems solving open math problems and formalizing proofs.

## What belongs here

A result qualifies if it was produced by a frontier AI system (a lab's research model: OpenAI, Anthropic, Google DeepMind, DeepSeek, or similar), and it either solves an open research problem or formalizes a significant result in a proof assistant (Lean, Coq, Isabelle).

A benchmark score or competition-problem solution on its own does not belong here. This list is about frontier research mathematics.

## How to contribute

1. Fork the repository and create a branch.
2. Add or edit an entry in [`data/results.json`](data/results.json), matching [`data/schema.json`](data/schema.json).
3. Link a primary source: arXiv, Nature, the lab's own blog, or an official GitHub repository. Add the DOI and its registered title if the work has one.
4. Run `python3 scripts/validate_results.py`, then `python3 scripts/generate_readme.py` to update the README tables.
5. Mark the verification status honestly.
6. Open a pull request with a short description.

## Verification status

See [`METHODOLOGY.md`](METHODOLOGY.md) for the full framework. Results are assessed across four independent dimensions: publication status, formal verification, mathematical contribution, and human involvement.

Most 2026 results are still preprints. Mark them as such rather than implying certainty.

## Style

- English throughout.
- Neutral and factual. This is a reference, not a leaderboard.
- No em-dashes. Use commas or short hyphens.
- Plain markdown bullets (`-`) and numbers (`1.`). No `·`, `•`, or other dot characters.
- No decorative emoji.
- Keep descriptions to a single factual line.
- Link the lab's repository or blog where possible.

## Etiquette

- Be kind and constructive in discussions and reviews.
- Credit the original researchers and link their work.
- Unsure whether something belongs? Open an issue first.

## License

By contributing, you agree that your contributions are licensed under the [MIT](LICENSE) license. The linked papers and proofs retain their own licenses.
