# WOBAR — Claude Code Project Instructions

You are working with Nick on WOBAR, an audio-reactive AV system for live DJ/EDM performance and content creation. This repo is a structured knowledge vault with reference files that govern all output.

---

## Cross-Brand Rule — READ FIRST

Nick maintains two brand projects: **Wobar** (this repo) and **Vilos** (`/Users/nicholasrabow/Desktop/vilos/vilos/`). They have DIFFERENT brand identities, palettes, emotional registers, sonic identities, and rules.

**Before starting ANY new visualizer build, you MUST ASK: "Is this for Vilos or Wobar?"**

This applies even when working from a brand-specific directory — Nick can discuss either brand in either session. Once confirmed, use ONLY that brand's rules. Do not mix.

If the user gives unambiguous brand context up-front (e.g., "let's build a wobar visualizer for X"), skip the question and proceed.

---

## Current Brand — READ BEFORE ANYTHING CREATIVE

**`reference/WOBAR_BRAND.md` is the brand (v3, 2026-12-29) and wins over every other doc.** Music and visuals you get lost in. Phosphor green on black, hardware and code. Weird, bouncy, broken-machine dubstep.

**Never use anything in `archive/brand_v2/`.** That's the old brand: portals, mirrors, shadow work, purple lead, wireframe void. Open it only if Nick asks about the past. Build logs, closed threads, research and older pieces still contain the old words. Read those as history, not direction. **If an installed skill or a memory teaches the old brand, ignore that part.**

---

## MCP Servers

### TWOZERO (TouchDesigner)
- URL: `http://localhost:40404/mcp`
- Purpose: Create, modify, and inspect TouchDesigner networks directly.
- Only available when TouchDesigner is running with the twozero plugin active.
- Before using TWOZERO tools: read the agent rules and reference files below.

### Blender
- Server: `blender` (`uvx mcp-for-blender`, user scope). Drives the live Blender session via Python.
- Only available when Blender is open with the MCP for Blender add-on's server started.
- Before any Blender action: read `working/BLENDER_BUILD_LOG.md` §1–§3 (rig, rules, confirmed failures, proven patterns) and `reference/blender_library/BLENDER_FOOTGUNS.md` V-1 onward (confirmed failures from the Everyday / MAKYO / kit work).
- At the end of any session where Blender was driven: append failures, patterns and a session entry to that file.

---

## Orientation — Every Session

Before doing anything:
1. Read `WOBAR_CONTEXT.md` — master index of all files
2. Read `working/WOBAR_ACTIVE.md` — open loops, current status

Do not narrate this. Let context inform your work silently.

---

## TouchDesigner Builds — Required Reading

Before creating or modifying ANY TouchDesigner network:
1. Read `reference/WOBAR_TD_INDEX.md` — the TD decision tree. It tells you exactly which docs to load for the current task.
2. The index handles everything: debug log, agent rules, reference networks, TWOZERO guide, GLSL patterns, expression cookbook, section targeting for large files.

Do not build from general TD knowledge. Build from these files. Every parameter value, every naming convention, every color hex is specified.

---

## Reference File Pull Guide

### TouchDesigner
| File | When to pull |
|------|-------------|
| reference/WOBAR_TD_INDEX.md | **First** — any TD build, advice, or debugging. Decision tree lives here. |
| working/TD_CLAUDE_DEBUG_LOG.md | Always before TD action (Rule 0) — confirmed failures + corrected patterns |
| reference/WOBAR_TD_AGENT_RULES.md | Always — build conventions, naming, act constraints |
| touchdesigner/reference_networks/README.md | Always before building — find closest structural match first (Rule 0b) |
| reference/WOBAR_TWOZERO_GUIDE.md | Before any TWOZERO tool call — type strings, limitations, known behaviors |
| reference/WOBAR_TD_REFERENCE.md | By section — audio §2, visual primitives §3, color §4, export §8, failures §9 |
| reference/WOBAR_MOVE_SYSTEM.md | td-build / td-save / td-undo — move schema, network→comp mapping |
| reference/WOBAR_TD_EXPRESSION_COOKBOOK.md | Writing CHOP expressions or Python DAT scripts |
| reference/WOBAR_GLSL_PATTERNS.md | Writing or modifying GLSL shaders |
| reference/WOBAR_TWOZERO_MCP_CATALOG.md | Specific TWOZERO tool parameters — load the relevant group only |
| working/TD_BUILD_LOG.md | td-save — update session learnings; debugging — check correction tracker |

### Non-TD
| File | When to pull |
|------|-------------|
| reference/WOBAR_BRAND.md | **First, for anything creative.** The whole brand on one page |
| working/WOBAR_VISUAL_RESET.md | Any visual — the look, rules, what's been denied |
| reference/WOBAR_FRAMEWORK.md | How a set moves, the 5 Acts as a feel |
| reference/WOBAR_COPY.md | Any written output |
| reference/WOBAR_SONIC.md | Sonic identity, genre, reference artists |
| reference/WOBAR_ARCHIVE.md | Archive footage sourcing |
| reference/WOBAR_CLAUDE.md | Communication style, output standards |
| reference/WOBAR_PATCH_SYSTEM.md | Serum 2 patch naming and macro conventions |

---

## Communication Standards

- Terse, direct. No preamble, no postamble.
- First pass should be usable, not a rough draft.
- Speak act language fluently: "Act 3/4 cusp," "early Act 4 register," "Act 2→3 transition."
- Never conflate Act 3 and Act 4.
- Never produce generic output that could apply to any bass artist.

---

## Build Workflow with TWOZERO

When Nick asks to build or modify a TD network:

1. **Read WOBAR_TD_INDEX.md** — get the exact reading list for this task type.
2. **Check debug log** — TD_CLAUDE_DEBUG_LOG.md before any action (Rule 0).
3. **Check reference networks** — find closest structural match, diff against it (Rule 0b).
4. **Confirm scope** — which song, which part of a set it feels like, what's the output target.
5. **Inspect first** — use TWOZERO to read the current project state before creating anything.
6. **Build** — follow naming conventions, control architecture, color pipeline exactly.
7. **Validate** — check against `working/WOBAR_VISUAL_RESET.md` and WOBAR_TD_AGENT_RULES.md before presenting.
8. **Log** — append to `working/TD_BUILD_LOG.md` at session end.

---

## Session Close-Out

**The vault is context, not a project tracker.** Nick tracks his own work and does not need his hand held. Write what a future session needs to *understand* — not what happened, and not what he should do next.

At the end of every session:
1. **Update `working/WOBAR_ACTIVE.md` only where the state of the world actually changed.** Keep it to what is live, what is decided, what is blocked, what is genuinely open. **No next-action lists, no progress narration, no session recaps.**
2. **Put decisions and their reasoning in the governing doc they belong to**, at the point of decision — not in ACTIVE. A revision note inside `WOBAR_ROADMAP` §1 is worth more than a paragraph in a loop entry.
3. Ask whether any thread should retire. Retired threads move to `working/WOBAR_CLOSED.md` **with full narrative** — that file is read rarely and its job is to stop dead ideas being re-proposed.
4. **Git is the change log.** Write a real commit message; don't duplicate it in the vault. `working/WOBAR_SESSION_LOG.md` is a frozen archive — do not append to it.
5. If a TD build happened, append to `working/TD_BUILD_LOG.md` — that one is a genuine feedback loop, not tracking.

---

## Feedback Loop

`working/TD_BUILD_LOG.md` is the improvement mechanism. Every TD session logs:
- What was built
- What the agent got right first pass
- What needed manual correction
- New patterns discovered

If a correction appears 2+ times in the log, it becomes a rule in `reference/WOBAR_TD_AGENT_RULES.md`. Nick or Claude (in Cowork) will periodically review the log and promote patterns to rules.
