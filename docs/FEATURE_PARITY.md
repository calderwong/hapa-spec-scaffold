# Hapa Spec Scaffold — Feature Parity

Last reviewed: 2026-05-26
Review task: `t_731adb81`
Standard reference: `${HAPA_SYSTEM_ROOT}/ops/overwatch/overwatch/SOURCE/ecosystem/HAPA_NODE_APP_STANDARDS.md`

## Determination

`hapa-spec-scaffold` is a spec/test scaffold, not an active Hapa node app runtime.

Evidence inspected:

- No `package.json` or app package manifest was present.
- No server entry point, API router, UI shell, or runtime launcher was present.
- Existing repo purpose is documented as append-only `SPEC.md` plus deterministic tests under `tests/T-*`.
- Existing executable verification is the Python standard-library test runner `tests/run_all.py`.

The truthful compliance posture is therefore `exception: scaffold`. Adding fake API/UI/CLI wrappers would reduce integrity because there is no canonical app capability beyond documentation and deterministic replay tests.

## Parity matrix

| Capability | API | CLI | UI | Data source | Auth | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Append-only specification ledger | Not applicable; Markdown file, no runtime service | Edit/review `SPEC.md` with normal file tools | Not applicable; no UI shell | `SPEC.md` | Local filesystem permissions | Manual inspection of `SPEC.md`; append-only policy documented | scaffold exception |
| Deterministic test replay | Not applicable; no loopback API | `python3 tests/run_all.py` | Not applicable; no UI shell | `tests/T-*/test.json`, `expected.json`, `expected.sha256`, optional `run.sh` | Local filesystem permissions | 2026-05-26: `python3 tests/run_all.py` => Passed: 1 Failed: 0 | verified scaffold surface |
| README / Markdown viewer | Not applicable; no API docs endpoint | Raw Markdown available in repo | Not applicable; no UI shell to host Docs/README/Protocol/Help | `README.md`, `AGENTS.md`, `docs/FEATURE_PARITY.md` | Local filesystem permissions | 2026-05-26 docs inspection; explicit exception recorded | scaffold exception |

## Promotion requirements

If this scaffold becomes an active node app, do not mark it compliant until all of these exist and have smoke evidence:

1. A real canonical feature spine beyond static docs/tests.
2. Loopback-first API endpoints such as `/health`, `/capabilities`, and relevant `/v1/*` routes.
3. Scriptable CLI commands that exercise the same feature spine.
4. UI surface for human discovery/control/status.
5. UI Docs/README/Protocol/Help viewer that renders `README.md`, shows provenance/source path and load time, keeps raw Markdown available when safe, and avoids executing arbitrary HTML/scripts.
6. Updated parity rows for each real capability with exact verification commands and outputs.

## Remaining caveats

- This pass does not add an API because the repo is not currently an active app runtime.
- This pass does not add a UI README viewer because no UI shell exists.
- The existing `tests/T-0001` is a scaffold/sample deterministic test; future specs should add concrete tests and link them from `SPEC.md`.
