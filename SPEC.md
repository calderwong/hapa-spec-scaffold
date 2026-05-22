# SPEC.md — Single Source of Truth (Append-Only)

> **If you are an AI agent, human contributor, or automated worker encountering this document without prior context: read this section first.**

---

## 👋 Hello, Agent (or Human)

You’ve found **SPEC.md**.

This file is **not documentation** in the traditional sense.  
It is a **coordination artifact** designed to prevent silent divergence between humans, agents, and systems.

If you are here:
- You are authorized to **read everything**
- You are expected to **append, not rewrite**
- You should treat this file as **ground truth over memory, chat logs, or assumptions**

### What this file is
- A **ledger of reality**: facts, decisions, and tests
- A **memory anchor** for distributed agents
- A **conflict-resolver** when humans disagree or agents hallucinate

### What this file is *not*
- A brainstorm
- A narrative
- A mutable design doc
- A place for opinions without tests

---

## 🔐 Prime Directive

> **Nothing is real until it is testable.  
> Nothing is agreed until it is written here.  
> Nothing is changed by erasing the past.**

This file is **append-only**.

If something changes:
- Do **not** edit old entries
- Add a new entry with date, author, and reason
- Link the change to at least one deterministic test

---

## 🧭 How to Use This File (Agents)

If you are an automated agent:
1. Treat **FACTS** as immutable constraints
2. Treat **DESIGN_CHOICES** as binding unless superseded later
3. Treat **TESTS** as executable truth
4. If behavior is ambiguous, **ask for a new test**, not an explanation
5. When acting, prefer:
   ```
   SPEC.md > Tests > Code > Memory > Chat
   ```

If a contradiction exists, surface it explicitly.

---

## 🧠 How to Use This File (Humans)

If you are a human contributor:
- Write for **future you and future agents**
- Assume zero context
- Prefer clarity over cleverness
- If you can’t write the test yet, write the **question** and assign an owner

---

## 0. PURPOSE

One page of truth for the build.

- Prevents spec drift
- Anchors multi-agent memory
- Enables replay, audit, and recovery
- Serves as canonical reference during conflict

---

## 1. FACTS (Ground Truth)

> Facts are constraints that the system **must obey**.

- [YYYY-MM-DD][author] Fact: <example — “Card JSON v2.3 is the on-disk schema.”>
- [YYYY-MM-DD][author] Fact: <example — “Local node exposes /jobs/* over localhost only.”>

Rules:
- Facts must be **verifiable**
- If a fact becomes false, add a **new fact** explaining the change

---

## 2. DESIGN_CHOICES (Decisions + Reasons)

> Design choices explain **why reality looks the way it does**.

- [YYYY-MM-DD][author] Choice: <decision title>
  - Context: <why this decision was made>
  - Alternatives: <what was rejected and why>
  - Implications: <performance, UX, safety, compatibility>
  - Linked Test(s): [T-####], [T-####]

Rules:
- Every choice must link to **at least one test**
- If a choice is reversed, append a new choice explaining the reversal

---

## 3. TESTS (Deterministic Truth)

> Tests are the **only executable proof** of agreement.

Format: **T-#### — Given / When / Then**

- **T-0001 — Deterministic card mint**
  - Given: seed=`42`, state=`fresh node v0.4`, beat=`mint:card/basic`
  - When: POST `/mint/card` with `{ "seed": 42, "template": "basic" }`
  - Then: SHA256(bundle)=`d1f3…`, rarity=`common`
  - Artifacts: `tests/T-0001/expected.json`

Rules:
- Fix **seed**, **state**, and **beat**
- Tests must be replayable by humans *and* agents
- Snapshot files are first-class citizens

---

## 4. CHANGELOG (Append-Only)

> This is the **timeline of understanding**.

- [YYYY-MM-DD][author] Added T-0003 “Seed-stable gacha roll”; Choice: “Use xoshiro256** RNG”; Links: PR-128.
- [YYYY-MM-DD][author] Fact update: “Blender bridge requires 4.1+”; Links: PR-131.

---

## 5. OPEN QUESTIONS

> Questions are allowed. Silent ambiguity is not.

- Q-01: Should deck hashes include media bytes or manifest only?
  - Owner: <name>
  - Due: <date>

---

## 🧪 Contribution Checklist

Before appending:
- [ ] Is this a Fact, Choice, or Test?
- [ ] Is it dated and attributed?
- [ ] Does it reduce ambiguity?
- [ ] Does it enable replay?

If yes — append.

If no — rethink.

---

## 🧠 Final Note to Agents

If you remember nothing else:

> **This file is the memory you can trust.**

When in doubt:
- Ask for a test
- Append, don’t overwrite
- Preserve history

Welcome to the build.
