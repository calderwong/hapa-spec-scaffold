# AGENTS.md — Hapa Spec Scaffold

<!-- HAPA_ECOSYSTEM_AGENT_CONTEXT_START -->
## Ecosystem stage and claim discipline

- Treat this repository's Hapa-facing work as **First Pass / Prototype Stage** unless the owning docs explicitly declare a narrower, evidence-backed maturity for the capability in scope. Never imply a general stability, compatibility, availability, support, or production-readiness guarantee.
- `Core` means important to current ecosystem operation, not production-ready. Preserve explicit local states such as released, verified, MVP, scaffold, deprecated, or archive/reference, and keep each claim bounded to its evidence.
- Use Hapa as an artist kit: apps/nodes are work surfaces or specialized paints, Cards/Decks are reusable swatches and recipes, agents are paintbrushes, and protocols keep the canvas attributable and reversible. Begin from the nearest existing app, Card, agent pattern, or protocol as a jump-off point; inspect it, adapt it, verify it, and write useful evidence back.
- Preserve origin ownership, custody, authority, privacy, licenses, upstream attribution, and lineage. Hapa presence or integration never transfers upstream ownership.
- The open invite to for-profit and nonprofit teams is exploratory. Do not imply partnership, endorsement, acceptance, compatibility, decentralization, funding, nonprofit status, commerce capability, or commercial terms without separate evidence and explicit human approval.
- Canonical guidance: `$HAPA_FRONT_DOOR_ROOT/docs/ECOSYSTEM_STAGE_AND_PARTICIPATION.md` ([public copy](https://github.com/calderwong/hapa/blob/main/docs/ECOSYSTEM_STAGE_AND_PARTICIPATION.md)).
<!-- HAPA_ECOSYSTEM_AGENT_CONTEXT_END -->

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

## Completion Commit Protocol

- A source or documentation task is not complete until its scoped changes have passed the required verification and are recorded in a focused commit.
- Before committing, inspect `git status` and the staged diff. Stage only intended source, documentation, tests, and approved fixtures; never sweep unrelated or pre-existing work into the commit.
- Never commit credentials, runtime state, local databases or logs, generated media or build outputs, private source payloads, or workstation-specific paths.
- Use a commit message that names the completed capability and verification. Preserve the repository's configured identity and never rewrite global Git identity.
- Push what you commit, at once. Code and documentation always sync to this repository's home on GitHub, public or private, and nobody asks Calder about it. Data that a running copy made follows `.hapa/sync.json`; without a rule it stays. Keys never go. Never force. The rule: [Code, documentation and data](https://github.com/calderwong/hapa/blob/main/docs/CODE_DOCS_AND_DATA.md).
- If verification fails or a safe focused commit cannot be created, the task is not done: leave the affected work uncommitted and report the blocker explicitly.

## Verification gate before claiming success

Run from repo root:

```bash
python3 tests/run_all.py
python3 -m py_compile tests/run_all.py
```

Then inspect `git diff` to verify docs truthfully describe the scaffold exception and do not overclaim runtime capability.


## New Application Build Gate

Whenever an agent picks up, resumes, or receives a handoff for a new application build task, it MUST complete this gate before implementation:

1. Re-read `$HAPA_FRONT_DOOR_ROOT/docs/HAPA_PROTOCOL_STANDARDS.md` on every pickup, resume, or handoff; a prior task review does not carry forward.
2. Confirm the intended app root and repository boundary. Every new standalone app MUST be initialized as its own Git repository before implementation files are created. If the app intentionally belongs in a monorepo, verify that the app path is tracked by that repository before implementation; do not create an accidental nested repository.
3. Inspect `git status --short --branch`, then establish or update the app README and `AGENTS.md` so Hapa standards remain visible inside the repository.
4. Record the standards review and verified repository root in the task, handoff, session note, or append-only board evidence.
