# AGENTS.md — Guidance for AI agents

This file is for **AI agents** (Claude Code, Cursor, Copilot, Codex, and similar) working on this repository. If you are a human, read [`CONTRIBUTING.md`](CONTRIBUTING.md) instead.

## What this repo is

`awesome-ai-math` is a curated list of **formal mathematics and theorem-proving research produced by frontier AI systems** — OpenAI, Anthropic, Google DeepMind, and Chinese labs. It is a single [`README.md`](README.md) with per-lab markdown tables, plus this guide and the contributing guide.

## When asked to add or update a result

1. **Verify against a primary source first.** Check the arXiv abstract page, the Nature article, or the lab's own announcement. Confirm the title, arXiv ID / DOI, date, and authors *before* adding anything.
2. **Never fabricate.** Do not invent a paper, arXiv ID, DOI, date, or result. If you cannot find a real, reachable source, do **not** add the entry — report that you could not verify it instead.
3. Confirm it is **research mathematics** — an open problem or a significant formalization — not a benchmark or competition score.
4. Add exactly one row to the correct lab's table in `README.md`, preserving the format:
   ```
   | Result | Date | System / Lead | Reference |
   ```
5. Link the **canonical source** (arXiv `abs` page, Nature DOI, or the official GitHub repo), not a secondary blog or news article.
6. Mark **verification status** honestly: peer-reviewed / machine-verified / preprint / claimed-only.
7. Update the **Comparison** table only if the change actually moves a dimension (e.g. a lab's first Millennium Prize result, or a step-change in scale).

## Rules

- **Do not remove, demote, or rewrite** another lab's entries to make one lab look better. Keep the list factual and neutral.
- **Do not** add benchmark-leaderboard or competition-submission results as if they were research breakthroughs.
- **Preserve** the English language and the existing markdown table structure.
- **Do not** add promotional, opinionated, or marketing language. Descriptions stay a single factual line.
- **Do not** change the license or remove attribution.

## Commit and PR conventions

- One logical change per commit/PR.
- Commit messages: `add: <lab> — <result>` or `fix: <correction>`.
- Open a pull request rather than pushing directly to `main` when a human maintainer reviews changes.

## Verify before you claim success

Before reporting a change as complete, confirm all of the following:

- `README.md` still renders as valid markdown (all tables intact).
- Every link you added points to a real, reachable source.
- Dates use `YYYY-MM-DD` format.
- The new row appears under the correct lab and in the correct chronological position.

If anything is unverifiable, say so explicitly rather than implying success.
