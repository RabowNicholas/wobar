---
title: Wobar Visual System
version: 2.0 (rewritten for brand v3)
last_updated: 2026-12-29
status: live — governing. READ BEFORE ANY VISUALIZER BUILD.
scope: How the look in WOBAR_BRAND gets built. The rules, what's being tested, what's been denied, and build notes that still work.
dependencies: [[reference/WOBAR_BRAND]], [[reference/WOBAR_FRAMEWORK]], [[reference/WOBAR_TD_REFERENCE]] §4
---

# WOBAR VISUAL SYSTEM

**Phosphor green on black. Chips, boards, wires, code. Super clean, super simple. Real or rendered.** TILT is the first piece of the new look: a circuit board that boots, overloads and melts down.

> **Older files that cite this one** by section number (§2.5, §6, §8) mean the old version, `archive/brand_v2/OLD_WOBAR_VISUAL_RESET.md`. The L, T and D numbers below are unchanged where a rule survived.

## 1. From the brand — settled

- **Green is the main color, always**, no matter the act or energy level. Accents come from the song, or from a moment in it.
- **Black ground.**
- **Hardware is the world.** Recognizable chips, boards and wires are wanted, not avoided.
- **Broken and fun.** The machine glitches, overloads and bounces. It isn't grim.
- **One check:** does it pull people in, or pull them out?

**Not settled: the exact green.** Nick hasn't picked a hex. `#33FF33` is a common stand-in for old terminal phosphor. Use it as a starting point and say so.

## 2. Carried over — still house rules

These came from pieces that landed and don't depend on the old brand. They haven't been re-tested on a hardware piece.

- **L5 — No woo symbols.** No third eyes, mandalas or sacred geometry. Plain symmetry is fine.
- **L6 — The finish is never the idea.** Bloom, grade and grain are finishing. **Chromatic aberration is killed** (2026-11-06): don't re-propose it.
- **L8 — Held breath, then lunge.** Motion stops just before a drop, and the downbeat releases it all at once.
- **L9 — Instrument physics.** Kick = push and mass. Snare = light. Hats = small detail. Sub = the section's intensity. This is what makes different pieces feel related.
- **L10 — One light holds attention.** One brightest point in frame, on purpose. Near-white at its core is fine.
- **Restraint.** Start every effect low and let Nick push it up. Green can glow, but heavy bloom reads as a filter.
- **No cheese.** No statues, creatures or things blowing up. No synthwave grids. No floating through space.
- **No stock Matrix rain.** *The Matrix* is a reference for the feeling, not the look.

## 3. Testing

| # | Rule | Tried on | Locks when |
|---|---|---|---|
| T3 | Open and close on the light alone | Everyday | A second piece |
| T4 | At the peak the form breaks apart, then snaps back on the drop | Everyday | A second piece |
| T6 | The music builds the world: hits assemble it at the start and take it away at the end | Everyday | A second piece |

A rule locks after two finished pieces, or when Nick calls it. A locked rule is only dropped by a decision, with the reason written here.

## 4. Denied — don't re-propose

| Was | Why it's out |
|---|---|
| Purple as the lead, and the purple grade as a default finish | Green replaced it (2026-12-29) |
| Wireframe forms in a void as the identity | Replaced by hardware (2026-12-29). Wireframe is still a usable technique |
| A wireframe object in a real landscape as the cover style | HOHLWEG stands as it is. New originals follow the new look |
| "Abstract only, nothing recognizable" (L1) | Hardware is recognizable on purpose. The no-cheese rule covers what this protected |
| Everything muted, no bright color (L2) | Phosphor green is bright. Accents still lean muted: TILT used lavender, copper, blue and gold |
| No pure white · imperfect mirror · never fill the frame · no tunnels | Denied 2026-11-09, when finished pieces broke them and landed |
| Three render layers for three versions of the self | The three versions are gone |

## 5. What stays as it was

**HOHLWEG, Everyday, MAKYO, skid, kekkai, crease** and other pieces already made keep their look. Flip covers keep their own format: the original art with the mark over it.

## 6. Build notes that still work

- **Grade presets** (`assets/brand/gradients/`): Rust and Purple have files, and both are accents now. **"Green (Patina)" is a mossy teal-green, not phosphor green.** Don't use it as the brand color.
- **Gradient Map at Soft Light** pulls a whole frame together. Protect any color that has to stand alone with a mask.
- **TouchDesigner:** `wireframeSOP` can't be instanced directly, so add `convertSOP totype='poly'` after it. `hsvadjustTOP hueoffset` does nothing to pure white, so tint first.
- **Compositing into a photo:** cover the object's base with foreground, add light wrap and a little light spill.
- **Macro material photography** (skid, the HOHLWEG track art): prompts and failures are in the old version, §8.5.

## 7. Open

- The exact green.
- **Nature made of circuitry.** Nick loves it and wants to prove it out first.
- **Online video:** the untested 2026-09-03 idea was a simple dark place lit only by a fixture that reacts to the music. It fits the new look if the light is green. Never built.
- **Live lighting:** everything synced, reading as one instrument. Nick has played under green lights and it worked. No rig designed.
