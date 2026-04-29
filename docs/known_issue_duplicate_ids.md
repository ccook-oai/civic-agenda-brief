# Known Issue: Duplicate Agenda Item IDs

The validator currently checks for missing agenda item IDs, but it does not
reject duplicate IDs within a single meeting notice.

## Expected behavior

If two agenda items share the same `id`, validation should return an error like:

```text
Duplicate agenda item id: A-101.
```

## Why it matters

City clerks and public records teams often refer to agenda items by ID. Duplicate
IDs make it harder to cite the correct item in minutes, public comments, and
follow-up records requests.

## Suggested developer workflow

1. Add a regression test in `tests/test_analysis.py`.
2. Update `validate_notice` in `src/civic_agenda/analysis.py`.
3. Run `python3 -m unittest discover -s tests`.
