---
name: rick-rubin-cut
description: Ruthless reductive architecture, product, and code editing protocol ("Start with 10, cut to 5, cut all the way down to 3, and be ruthless about what ever earns its way back") inspired by Rick Rubin's reductive production philosophy and DHH's "Less Software" discipline. Use when asked to "run rick rubin cut", "ruthless cut", "less software", "simplify this", "cut bloat", "collapse duplicate systems", "de-slop this architecture", "what can we delete", or before adding a major feature to an already-growing surface. Proactively suggest whenever a PR adds a parallel registry, per-tool UI card sprawl, redundant wrapper, or speculative compatibility layer.
metadata:
  author: tcxcx
  version: "1.0.0"
  argument-hint: <path-or-PR-or-feature-or-product-surface>
---

# The Rick Rubin Cut Protocol

> "Start with 10. Cut down to 5. Cut all the way down to 3. Then be ruthless about what ever earns its way back."
> — Reductive editing, from Rick Rubin's studio philosophy to DHH's "Less Software"

A reductive engineering and product protocol for the AI era. Run it **before** adding a new feature to a sprawling surface, **during** an architecture refactor, or **after** months of AI-accelerated shipping have turned a focused product into a blob.

Most engineering skills help you add things safely. This skill exists to **delete** things safely: dead layers, parallel registries, bespoke one-off UI cards, speculative abstractions, half-wired feature flags, and compatibility shims nobody calls anymore.

## The Origins: Rubin's Mute Button + DHH's "Less Software"

In the studio, producer Rick Rubin is famous for walking into a dense 48-track mix and reaching straight for the mute buttons. Strip the arrangement down until muting one more instrument breaks the song. Everything that remained muted without breaking the song was noise masquerading as craft. Only the indispensable elements earn their way back into the mix.

In software, David Heinemeier Hansson (DHH) built the first version of Basecamp in 380 hours working 10 hours a week, and launched 37signals under a two-word tagline: **"Less software."** Fewer features. Less to learn. Less to teach. Less to break. Every hour you spend maintaining ten half-finished surfaces is an hour stolen from making three core workflows unforgettable.

Put the two together and you get the central discipline of building great software when code is cheap:

> **Start with 10. Cut to 5. Cut all the way down to 3. Make those 3 extraordinary. Never let #4 back in without proof that the 3 cannot carry the song.**

## Why This Matters Now: The AI Blob Hazard

Before coding agents, engineering friction acted as a natural immune system against bloat. Adding a second tool registry, forty bespoke display cards, or a parallel API adapter took weeks, so teams thought twice before saying yes.

AI destroyed that friction. Writing code is now nearly free, which flips the primary failure mode of software teams:

1. **Additive drift:** Agents default to *adding* a new helper, route, card, or compatibility layer beside the old one instead of replacing the old one.
2. **Parallel spines:** Every new channel (web, CLI, mobile, MCP, bots, widgets) quietly grows its own registry, executor, prompt format, and renderer.
3. **Display-card sprawl:** Every backend tool spawns a bespoke read-only UI component that rots the moment a field changes.
4. **Speculative scaffolding:** Abstractions built for "future flexibility" with a single caller and three layers of indirection.
5. **Half-wired breadth:** Fifteen demo-grade features that look busy on a landing page while the three flows customers pay for still leak edge cases.

Because AI makes writing code effortless, **restraint is now the scarce engineering skill**. Without a deliberate reductive pass, every AI-assisted codebase converges into a blob.

## When to Run

Invoke explicitly whenever complexity is outpacing user value. High-leverage moments:

- Before adding a major new feature to a file, module, or product surface over ~500 lines
- When two or more channels/clients duplicate orchestration, tool registries, or UI renderers
- After an intense sprint of AI-generated code where diff volume grew faster than test clarity
- When a core component (`message.tsx`, `router.ts`, `dashboard.tsx`, `engine.ts`) has turned into a giant switch statement of special cases
- When onboarding a new engineer (or agent) takes pages of caveats just to explain which path is "the real one"
- Before a v2 architecture cutover or public launch

Skip for: tiny isolated bug fixes, security patches, compliance invariants, or already-minimal leaf utilities.

## The Four Laws of the Ruthless Cut

### 1. Start at 10, Cut to 5, Cut to 3

Incremental trimming ("let's shave 10% off") preserves the broken structure. Force an order-of-magnitude reduction first: ask what the surface looks like if you are only allowed **three** primitives, **three** flows, or **one** canonical renderer. The constraint exposes the real spine immediately.

### 2. Subtract Before You Add

Every non-trivial change must declare what dies in the same wave. Never bolt a new architecture beside a legacy architecture and promise "we'll clean up the old one later." Later never arrives; the two systems cross-pollinate and double every future bug fix.

- Adding a canonical schema-driven UI renderer? Delete the legacy bespoke read cards in the same PR.
- Migrating callers to a unified harness? Migrate the callers and delete the legacy adapter in the same wave.
- Introducing a shared service client? Collapse the private per-route copies before merging.

### 3. One Canonical Spine, Bespoke Only for Trust

Unify read, analysis, query, and projection surfaces behind **one** shared execution harness and **one** canonical generative/declarative renderer. Never author bespoke per-tool display cards or channel-specific executors.

Reserve custom bespoke code strictly for:

- **Trust Ceremonies:** irreversible money movement, device/passkey signing, human-in-the-loop approvals, auth/onboarding gates, destructive confirmations.
- **Core Interactive Craft:** rich canvas editors, spreadsheets, direct-manipulation surfaces where bespoke interaction *is* the product.

Everything else earns simplicity by flowing through the single canonical spine.

### 4. Earn Your Way Back With Evidence

Nothing survives a cut on vibes, sunk cost, or hypothetical reuse. For any component, flag, shim, or abstraction to survive or return, its advocate must pass the **Earn-Back Trial**:

> *Name the exact real user workflow, persisted data record, or trust boundary that breaks today if this code is deleted.*

"We might need it later," "someone might still pass the old param," or "the AI already wrote it" are automatic disqualifications.

## The Six-Pass Reductive Audit Protocol

Walk all six passes in order. Do not skip directly to deleting files before inventorying callers and trust boundaries.

### Pass 1 — Inventory the 10 (Expose the Real Surface)

Measure the target scope with actual commands (`wc -l`, `find`, `git grep`), never guesses:

- Total files and total lines of code (LOC) in scope
- Every parallel spine (registries, executors, routers, prompt builders, renderers doing the same job)
- Every single-caller wrapper, pass-through helper, or dead feature flag
- Every bespoke read/display component that merely formats structured data
- Every Trust Ceremony and persisted-data boundary that **must** be preserved

### Pass 2 — Cut to 5 (Delete Dead Weight and Legacy Shims)

Identify everything removable with zero behavior loss:

- [ ] Unreferenced files, components, hooks, types, and orphan tests (verified by repo-wide `git grep`)
- [ ] Legacy compatibility shims whose callers can be migrated in this same change
- [ ] One-caller wrapper functions and pass-through modules that add indirection without isolating a real boundary
- [ ] Duplicated channel-specific copies of shared domain logic
- [ ] Speculative abstractions ("factory of factories", unused plugin hooks, dead config branches)

### Pass 3 — Cut to 3 (Collapse to Canonical Primitives)

Collapse structural sprawl into the smallest durable shape:

- [ ] Replace N bespoke read/display components with 1 schema-driven declarative renderer plus a compact fallback receipt for historical persisted payloads
- [ ] Replace N narrow channel-specific tool catalogs with 1 shared harness (`search` / `describe` / `execute` or single typed RPC spine)
- [ ] Replace giant switch statements with data tables or discriminated-union dispatch over a clean domain model
- [ ] Keep every Trust Ceremony isolated, explicit, and loud (never bury signing/approvals inside generic fallback cards)

### Pass 4 — The Studio Mute Test (Break Test)

Walk every surviving piece and ask: *"If I mute this channel right now, does a real user workflow or security invariant break?"*

- If **YES**: keep it and write down the exact workflow or invariant it protects.
- If **NO**: mark it `CUT` (or move it to the Earn-Back Backlog if someone argues it belongs in a future release).

### Pass 5 — The Earn-Back Trial

Review every contested item someone wants to keep. Require concrete proof:

| Item | Claimed Reason to Keep | Fails Real Workflow Today? | Verdict |
| ---- | ---------------------- | -------------------------- | ------- |
| `LegacyBurnRateCard.tsx` | "Old saved chats had `tool-getBurnRate`" | No — compact `<ToolResultReceipt>` renders historical tool parts safely | **CUT** |
| `YellowTrayApprovalCard.tsx` | "Human signs money transfers here" | Yes — Trust Ceremony boundary | **KEEP** |
| `chatOnlyToolRegistry.ts` | "Web chat used it before MCP" | No — web chat routes through shared MCP Code Mode harness | **CUT** |

### Pass 6 — Safe Deletion and Proof

Deletion without verification is vandalism. Before declaring the cut done:

1. Run repo-wide `git grep` for every deleted symbol, filename, and export (confirm 0 dangling imports).
2. Confirm persisted/historical database records degrade cleanly (e.g., compact receipt or schema fallback) instead of crashing old threads.
3. Confirm every Trust Ceremony, auth boundary, rate limit, and audit log stayed intact.
4. Run typecheck, lint, unit/integration tests, and bundle-size diff.
5. Measure exact before/after metrics: **LOC deleted**, **files deleted**, **spines collapsed**, **bundle KB delta**.

## Bloat Scorecard

Score the target surface **before** and **after** the cut on a 0–10 scale (10 = ruthlessly clean, 0 = full blob). Any score below 6 after a cut means the cut stopped at 7 instead of 3.

| Dimension | Before | After | Evidence |
| --------- | ------ | ----- | -------- |
| Surface simplicity | | | File count, LOC, branching depth |
| Single spine integrity | | | Zero parallel registries or duplicate executors? |
| Bespoke-only-for-trust | | | Bespoke UI limited to Trust Ceremonies & interactive craft? |
| Zero dead weight | | | Zero orphan files, unused exports, or 1-caller wrappers? |
| Historical/migration safety | | | Old saved records degrade cleanly without legacy bloat? |
| Maintainability for next engineer | | | Can a new contributor read the spine in 5 minutes? |

## Six Recurring Cut Buckets

Most codebases yield 80% of their simplification from one or two of these buckets:

### C1 — Bespoke Display Card Sprawl
Dozens of custom read-only React/UI cards rendering metrics, tables, lists, or summaries for individual tools. **Cut:** replace with one canonical declarative/generative renderer + compact receipt fallback; keep only Trust Ceremonies bespoke.

### C2 — Parallel Channel Spines
Web chat, CLI, mobile, MCP, and bots each maintaining their own tool list, prompt glue, or execution adapter. **Cut:** route every surface through one shared harness and delete the per-channel registries.

### C3 — Legacy Compatibility Strata
"Old v1" code left running beside "new v2" behind flags or silent fallbacks long after cutover. **Cut:** migrate remaining callers, add a tiny boundary normalizer if persisted data needs it, and delete v1 completely.

### C4 — Wrapper Tax and Pass-Through Layers
Three files of thin forwarding functions (`service -> manager -> handler -> helper`) with 1:1 calls and zero real boundary enforcement. **Cut:** inline trivial wrappers into deep modules with small, honest public interfaces.

### C5 — Speculative Feature Bloat
Half-wired tabs, settings, flags, or endpoints built "just in case" that dilute focus and expand the attack surface. **Cut:** remove the surface until a real user workflow forces it to earn its way back.

### C6 — AI-Accumulated Duplication
Helpers copied across four directories because four separate agent sessions didn't search before writing. **Cut:** extract once into the canonical shared utility, migrate every caller, delete every copy.

## Red Flags (Blob Smells)

Stop and trigger a Rick Rubin Cut when you spot any of these:

- A single orchestration or message-rendering file exceeding 800 lines of `if`/`switch` branches
- Two files in different packages doing the same normalization, auth, or tool dispatch with subtle drift
- A PR adding 600+ lines with 0 deletions on an already mature feature
- Comments like `// legacy fallback - keep for now` or `// temporary bridge` older than one release
- Per-tool display components outnumbering actual Trust Ceremonies 10-to-1
- An agent proposing a "v2 adapter alongside v1 to stay safe" when all callers are inside the same repo

## Ruthless Cut Report Template

End every Rick Rubin Cut with a concrete written report backed by measured numbers:

```markdown
## Rick Rubin Cut Report

**Scope:** <module / feature / product surface>
**Date:** <YYYY-MM-DD>
**Editor:** <agent or human>

### Measured Delta

| Metric | Before | After | Delta |
| ------ | ------ | ----- | ----- |
| Files in scope | | | |
| Lines of code (LOC) | | | |
| Parallel spines / registries | | | |
| Bespoke display components | | | |
| Bundle size (if applicable) | | | |

### What Was Cut (10 -> 5 -> 3)
1. ...
2. ...

### What Survived (The 3 — and Why)
1. **Canonical Spine:** ...
2. **Trust Ceremonies Preserved:** ...
3. **Core Craft Preserved:** ...

### Earn-Back Backlog (Deleted Unless Real Pain Proves Otherwise)
- ...

### Safety Verification
- [ ] Repo-wide grep confirms 0 dangling imports
- [ ] Persisted/historical records degrade cleanly
- [ ] Trust Ceremonies, auth, and rate limits preserved
- [ ] Typecheck, lint, and tests pass (`<exact command & count>`)

### Scorecard (Before -> After)
...
```

## How an Agent Should Run This Skill

1. Inspect the named scope using real file reads, `wc -l`, and `git grep` (never estimate from memory).
2. Walk Passes 1 through 5 in order: inventory the 10, mark what cuts to 5, propose the 3-primitive spine, run the Studio Mute Test, and challenge every keep-claim with the Earn-Back Trial.
3. If the user asked for an **audit / plan**, present the Cut Report and wait before deleting; if the user asked you to **execute the cut**, apply the deletions and collapses cleanly in one wave, then run Pass 6 verification.
4. Pair naturally with `/gateman-analysis`: `/rick-rubin-cut` removes everything that should not exist; `/gateman-analysis` verifies that everything left standing is airtight.

## What This Skill Is Not

- It is **not** reckless deletion. Never cut tests that catch real regressions, security boundaries, Trust Ceremonies, audit logs, or observability.
- It is **not** premature micro-golfing. Deleting 20 lines by turning readable code into cryptic one-liners makes software *harder* to maintain, not simpler. Cut *concepts, layers, and surfaces*, not clarity.
- It is **not** a post-implementation security or correctness audit — run `/gateman-analysis` after the cut to audit what remains.

**Start with 10. Cut to 5. Cut to 3. Make only the indispensable earn its way back.**
