---
name: wobar-brand-check
description: "Brand check for WOBAR pieces against brand v3 (music and visuals you get lost in, phosphor green on black, hardware and code). Use whenever Nick asks 'is this on brand', 'brand check', 'on-brand check', 'does this fit', 'brand review', or wants a judgment on a WOBAR visual, track artwork, or copy, mid-build or before a release. Reads reference/WOBAR_BRAND.md first."
---

# WOBAR Brand Check

Judge a piece against the current brand. Advisory only: report and stop. Never fix anything unasked.

**Never use `archive/brand_v2/`.** If a rule mentions portals, mirrors, shadow work, the three versions or a purple lead, it's dead.

## Step 1 — Load the brand

Read `reference/WOBAR_BRAND.md`. Then, for visuals, `working/WOBAR_VISUAL_RESET.md`; for writing, `reference/WOBAR_COPY.md`; for how it should move, `reference/WOBAR_FRAMEWORK.md`. Don't check from memory.

**Wobar only.** Nick also runs Vilos, a different brand. If the piece could be for Vilos, ask first.

**What's exempt from the look:** HOHLWEG, Everyday and anything made before TILT, and flip covers (original art with the mark over it). They still get the one check.

## Step 2 — Look at the piece

- **TouchDesigner running:** capture with TWOZERO (`td_get_screenshot`).
- **Render or image:** open the file. For video, look at the intro, the biggest drop and the end at least.
- **Copy:** read the text.

If you only have a still, say what you can't judge from it, like motion and audio reactivity.

## Step 3 — Check

1. **Does it pull people in, or pull them out?** This one matters most. A piece that fails here fails.
2. **Is phosphor green the lead, on black?** Accents should come from the song.
3. **Is it hardware, wires, chips or code?** Real or rendered.
4. **Is it clean and simple?** One thing holds attention.
5. **Is it a bit weird, bouncy or broken?** It's dubstep, so it should be fun.
6. **Does it move with the music?** Visualizers only. Kick, snare, hats and sub each do their own job.
7. **Is it more than stock?** Plain green code on black is a common look. Name what makes this one Wobar.
8. **Does it explain itself?** No lore, no spiritual language, nothing from BRAND's Private section.
9. **Is it cheesy?** Statues, creatures, literal explosions, Matrix rain, synthwave grids.

## Step 4 — Report

1. **Verdict** in one line: on brand, nearly, or not.
2. **What lands**, specifically.
3. **What misses**, most important first, each with one concrete change. "Drop the bloom by half", not "make it subtler".

Say which findings are judgment and which come from a written rule. Nick decides what to act on.

For a release, also point to `working/WOBAR_RELEASE_STANDARD.md`.

---

The vault copy is the real one. After editing, copy it to `~/.claude/skills/wobar-brand-check/SKILL.md` on each machine.
