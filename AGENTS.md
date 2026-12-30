# AGENTS.md

Guidance for AI agents (Claude Code, Cursor, Copilot, Codex, and similar) working on this repository. Humans should read [`CONTRIBUTING.md`](CONTRIBUTING.md) instead.

## What this repo is

`awesome-ai-math` is a curated index of AI-assisted mathematical discovery and formal proofs by frontier AI systems. The source of truth is [`data/results.json`](data/results.json), validated by [`scripts/validate_results.py`](scripts/validate_results.py). Human-readable output lives in [`README.md`](README.md), [`METHODOLOGY.md`](METHODOLOGY.md), and [`CORRECTIONS.md`](CORRECTIONS.md).

## Adding or updating a result

1. Verify against a primary source first. Check the arXiv abstract page, the Nature article, or the lab's announcement. Confirm the title, arXiv ID or DOI, date, and authors before adding anything.
2. Never fabricate. Do not invent a paper, arXiv ID, DOI, date, or result. If you cannot find a real source, do not add the entry. Report that you could not verify it.
3. Confirm it is research mathematics (an open problem or a significant formalization), not a benchmark or competition score.
4. Add one entry to [`data/results.json`](data/results.json), matching the schema in [`data/schema.json`](data/schema.json), then regenerate the README tables with `python3 scripts/generate_readme.py`. Do not edit text between `begin:` and `end:` markers by hand.
5. Use the date rule in [`METHODOLOGY.md`](METHODOLOGY.md): the authors' own release date, otherwise the UTC date of the first post or of arXiv version 1. Read the arXiv date from the submission history, not from a search result.
6. Link the canonical source (arXiv abs page, Nature DOI, or the official GitHub repo), not a secondary blog. Give each reference a `type` and a `role`, and copy its URL to `sources`. References with a DOI also need the registered `title`. Every arXiv ID in the notes needs its own reference.
7. Mark verification status honestly using the four dimensions in [`METHODOLOGY.md`](METHODOLOGY.md): publication, formal verification, mathematical contribution, and human involvement.
8. Update the Comparison table only if the change moves a dimension.

## Rules

- Do not remove, demote, or rewrite another lab's entries. Keep the list factual and neutral.
- Do not add benchmark or competition results as if they were research breakthroughs.
- Preserve English and the existing markdown table structure.
- Do not add promotional or opinionated language. Descriptions stay one factual line.
- Do not change the license or remove attribution.

## Style

- Plain, concise English with correct grammar.
- No em-dashes. Use commas or short hyphens.
- Use `-` for bullets and `1.` for numbered lists. Never use `·`, `•`, or other dot characters.
- No decorative emoji.
- No filler, excessive adjectives, or unnecessary labels.

## Commit and PR conventions

- One logical change per commit or PR.
- Commit messages: `add: <lab> <result>` or `fix: <correction>`.
- Open a pull request instead of pushing to `main` when a human maintainer reviews.

## Verify before claiming success

Before reporting a change complete, confirm:

- `python3 scripts/validate_results.py` passes.
- `python3 scripts/generate_readme.py --check` passes.
- The `Check DOIs` workflow passes. It needs network access to doi.org.
- Every link points to a real, reachable source.
- Dates use `YYYY-MM-DD` format.
- The new row appears under the correct lab, newest first.

If anything is unverifiable, say so instead of implying success.
