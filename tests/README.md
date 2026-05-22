# tests/ — Deterministic Test Harness

This folder contains **replayable**, **deterministic** tests referenced by `SPEC.md`.

## Conventions

Each test lives in its own folder:

```
tests/
  T-0001/
    test.json        # machine-readable Given/When/Then + inputs
    expected.json    # expected outputs / snapshot(s)
    expected.sha256  # optional content hash for quick verification
    run.sh           # optional runner (curl/cli) that produces out/
    out/             # generated outputs (ignored by git)
```

## Determinism requirements

Every test must fix:
- `seed` (integer)
- `state` (versions + environment)
- `beat` (operation name / endpoint / CLI command)

## Running all tests

From repo root:

```
python3 tests/run_all.py
```

That script:
- discovers `tests/T-*/test.json`
- runs each test runner if present (`run.sh`), otherwise validates structure
- verifies expected snapshots/hashes if present

## Add a test

1) Copy template:
```
cp -R tests/_template tests/T-0002
```

2) Edit `tests/T-0002/test.json` and snapshots

3) Link the test ID in `SPEC.md` under a Fact/Choice.
