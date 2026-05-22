# Hapa Spec Scaffold

Append-only Hapa specification scaffold and deterministic tests for small protocol/spec validations.

## Status

Source workspace normalized for local Hapa development on 2026-05-22.

## Setup

```bash
No package install required for the base scaffold.
```

## Run

```bash
Edit SPEC.md and add cases under tests/.
```

## Test / verification

```bash
python3 tests/run_all.py
```

## Project structure

- Source, tests, scripts, and app files live in this repository root unless noted otherwise.
- Generated artifacts, databases, dependency folders, build outputs, and secrets are intentionally ignored by `.gitignore`.

## Screenshots

No README screenshot has been captured yet for this source workspace. If a UI is promoted as canonical, store screenshots under `docs/assets/screenshots/` and embed them here.

## License

MIT License under Hapa.ai / Calder Wong. See `LICENSE`.


<!-- HAPA-README-QUALITY-PASS-2026-05-22 -->

## Hapa ecosystem context

### Purpose

Small append-only specification scaffold for keeping Hapa protocol specs and deterministic tests together.

### Current status

- Status: **spec/test scaffold**.
- Local source root: `/Users/calderwong/Desktop/hapa-spec-scaffold`.
- This README is intended to be useful to both human operators and future agents: it should explain what the node is for, what it consumes, what it emits, how it connects to other Hapa nodes, and what should stay out of git.

### Inputs

- SPEC.md changes, deterministic test case files, expected outputs

### Outputs

- Spec validation results, test reports, and minimal protocol evidence

### Interfaces

- Markdown SPEC.md
- tests/run_all.py
- tests/T-* cases

### Related Hapa nodes

- [Hapa AG / Dev Proto](file:///Users/calderwong/Desktop/hapa-dev-proto) — Primary local-first app; many nodes feed it cards, assets, chat, debug, or projection data.
- [Hapa Worldbuilding Wiki](file:///Users/calderwong/Desktop/Hapa_Worldbuilding_Wiki) — Canonical Markdown graph for lore, nodes, names, cards, systems, and provenance.
- [Overwatch](file:///Users/calderwong/Desktop/.Overwatch) — Operations map: inventory, source index, task inbox, protocols, and runbooks.
- [Hapa Telemetry Node](file:///Users/calderwong/Desktop/hapa-telemetry-node) — Discovery/monitoring hub for node health, capabilities, launchers, and relationships.
- [Hapa Keys Node](file:///Users/calderwong/Desktop/hapa-keys-node) — Local key vault used by authenticated nodes and tools.
- [Hapa Lore Node](file:///Users/calderwong/Desktop/hapa-lore-node) — Chronicle/canon service for daily progress, lore, and searchable wisdom.
- [Hapa Anvil Node](file:///Users/calderwong/Desktop/hapa-anvil-node) — Card standardization/evaluation/forge node for turning raw card ideas into usable artifacts.
- [Hapa Janus World Node](file:///Users/calderwong/Desktop/hapa-janus-world-node) — World-state truth kernel and event tape for Janus/desktop simulation work.
- [Hapa MLX Station](file:///Users/calderwong/hapa-mlx-station) — Apple Silicon media-generation station that produces visual/audio assets for cards, wiki, and production runs.
- [Hapa Lance Node](file:///Users/calderwong/Desktop/hapa-lance-node) — Local indexing/projection layer for cards, wiki chunks, embeddings, and multimodal records.

### Operating contract

- Treat generated media, local databases, model weights, dependency folders, build outputs, app bundles, and secrets as runtime artifacts unless this README explicitly says otherwise.
- Prefer loopback/local operation first; expose network services only with explicit auth and operator intent.
- When this node produces artifacts for another node, record enough provenance for the receiving node or wiki page to recover the source path, command, prompt, or API request.
- Keep `README.md`, `LICENSE`, `NOTICE.md` where applicable, and repo-local screenshots current as the node evolves.
