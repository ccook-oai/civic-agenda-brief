# Demo Script

Use this guide to run three developer-facing demos against the repo.

## Demo 1: Repository Review One-Pager

Prompt:

```text
Connect to this repository, inspect the codebase, and write CODEBASE_REVIEW.md.
Keep it to one page with Snapshot, How It Runs, Core Pieces, Risks / Gaps, and
Next Look.
```

What to show:

- Codex identifies the Python package, CLI entry point, tests, and sample data.
- The final markdown is concise enough for a reviewer to skim before touching code.

## Demo 2: Requirements Before Code

Prompt:

```text
I want this tool to support email-ready agenda digests for city clerks. Interview
me for missing requirements, then write SPEC.md before changing production code.
```

What to show:

- Codex asks targeted product and engineering questions.
- Codex inspects the repo before drafting a spec.
- The resulting spec links requirements to likely files and tests.

## Demo 3: Bug Fix With Regression Test

Prompt:

```text
Read docs/known_issue_duplicate_ids.md. Add a failing regression test, fix the
validator, and run the test suite.
```

What to show:

- Codex writes a focused test first.
- Codex makes a small validator change.
- The test suite passes and the diff is easy to review.

## Optional Live CI Variant

Use the `demo/failing-validation` branch if you want Codex to start from a
pre-existing failing test branch instead of writing the regression test itself.
