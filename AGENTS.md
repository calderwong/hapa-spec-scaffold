# AGENTS.md — Hapa Spec Scaffold

This repo is a spec/test scaffold, not an active Hapa node app runtime.

## Source of truth

1. `SPEC.md` is append-only ground truth for facts, design choices, tests, changelog entries, and open questions.
2. `tests/T-*` folders are deterministic replay evidence linked from `SPEC.md`.
3. `README.md` and `docs/FEATURE_PARITY.md` describe repo status and standard exceptions.

## Safe edit boundaries

- Prefer appending to `SPEC.md`; do not rewrite prior facts, choices, tests, or changelog entries.
- Add new deterministic tests under `tests/T-####/` by copying `tests/_template/`.
- Keep generated outputs under `tests/**/out/`; they are ignored by git.
- Do not add secrets, local credentials, dependency folders, build outputs, databases, or generated media to git.

## Hapa node-app standard determination

This repository is intentionally a lightweight Markdown + Python deterministic-test scaffold. It currently has no package manifest, no server process, no UI shell, and no canonical feature spine that would justify a fake API/UI implementation.

Therefore the correct standard posture is: explicit scaffold exception. API, CLI, UI, and README/Markdown viewer parity are not claimed as implemented node-app surfaces. The only verified executable surface is the local test harness:

```bash
python3 tests/run_all.py
```

If this repo is later promoted into an active node app, future agents must add real surfaces over the same canonical feature spine before claiming parity:

- loopback-first API, normally `/health`, `/capabilities`, and relevant `/v1/*` endpoints;
- scriptable CLI commands for the same capabilities;
- UI with a Docs/README/Protocol/Help entry rendering `README.md` safely with provenance;
- updated `docs/FEATURE_PARITY.md` rows with verification evidence.

## Verification gate before claiming success

Run from repo root:

```bash
python3 tests/run_all.py
python3 -m py_compile tests/run_all.py
```

Then inspect `git diff` to verify docs truthfully describe the scaffold exception and do not overclaim runtime capability.
