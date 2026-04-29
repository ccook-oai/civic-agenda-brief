# Civic Agenda Brief

Civic Agenda Brief is a small Python CLI for turning municipal meeting agenda
JSON into a concise public-facing markdown brief. It is intentionally compact so
developers can inspect it quickly, reason about the data flow, and make changes
without needing external services.

The project is government-adjacent by design: it deals with city council agenda
items, public hearings, department ownership, estimated costs, and accessibility
checks for public notices.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e .
python3 -m unittest discover -s tests
python3 -m civic_agenda brief data/sample_agenda.json
```

You can also run validation:

```bash
python3 -m civic_agenda validate data/sample_agenda.json
```

## Developer Demo Tracks

This repo is built for three short developer demos.

### 1. Understand a repository

Connect Codex to this GitHub repo and ask:

```text
Inspect this repository and write a one-page CODEBASE_REVIEW.md that explains
what it is, how it runs, the core pieces, risks/gaps, and the next best files to
look at.
```

### 2. Turn a vague request into a spec

Ask:

```text
I want this tool to support email-ready agenda digests for city clerks. Interview
me for the missing requirements, then write a SPEC.md before changing code.
```

This shows Codex moving from ambiguous product intent to concrete engineering
requirements.

### 3. Fix a validation bug

Use the issue in [docs/known_issue_duplicate_ids.md](docs/known_issue_duplicate_ids.md):

```text
Read docs/known_issue_duplicate_ids.md. Add a failing regression test, fix the
validator, and run the test suite.
```

There is also a `demo/failing-validation` branch planned for live CI-debugging
style demos, where the regression test exists before the implementation fix.

## Project Layout

```text
.
├── data/sample_agenda.json
├── docs/
│   ├── demo_script.md
│   └── known_issue_duplicate_ids.md
├── src/civic_agenda/
│   ├── analysis.py
│   ├── cli.py
│   ├── models.py
│   └── parser.py
└── tests/
```

## Data Shape

Agenda files are JSON documents with a meeting header and an `items` list. Each
item includes a department, topic, summary, optional cost, and public hearing
metadata. The parser keeps the shape deliberately boring so it is easy to extend
for CSV, RSS, ICS, or email digest outputs.

## Known Backlog

- Detect duplicate agenda item IDs during validation.
- Add CSV export for public records teams.
- Add an email digest format for city clerk distribution lists.
- Add a richer accessibility checklist for hybrid meetings.
