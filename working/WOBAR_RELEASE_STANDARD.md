---
title: WOBAR Release Standard
version: 0.2 (Gate 2 rewritten for brand v3)
last_updated: 2026-12-29
status: live — accretes per session; promote to reference/ when stable
scope: Release-readiness gates for WOBAR visualizers. Every build runs these gates before it ships. Every miss caught in a session becomes a new line here.
dependencies: [[reference/WOBAR_BRAND]], [[working/WOBAR_VISUAL_RESET]], [[reference/WOBAR_TD_AGENT_RULES]], [[reference/WOBAR_TD_REFERENCE]]
---

# WOBAR RELEASE STANDARD

A visualizer is release-ready when it passes all three gates. This doc grows: when a session catches a quality miss not covered below, add the line. Origin: heave stress test, 2026-06-10.

---

## Gate 1 — Technical

- [ ] 60 fps sustained through full song playback (perf check, not eyeball)
- [ ] Zero new errors (`td_get_errors` on network root; pre-existing third-party internals documented, not silently ignored)
- [ ] Master export NC-safe: `mjpa` .mov (or PNG sequence) + `pcm16` audio, `audiochop` → locked-to-timeline 44100 source, `fps = me.time.rate`
- [ ] Full-song render completes start to finish, audio synced (spot-check first 10s / a drop / last 10s)
- [ ] 720×1280 master minimum (NC cap 1280); platform transcode happens outside TD

## Gate 2 — Brand

- [ ] It pulls people in and never pulls them out (`WOBAR_BRAND.md`)
- [ ] Phosphor green leads, on black. Accents come from the song. *(Pieces from before TILT and flip covers are exempt.)*
- [ ] Hardware, wires, chips or code are the world, real or rendered
- [ ] It moves the way its part of a set should feel (`WOBAR_FRAMEWORK.md`), with no dead stretches
- [ ] It isn't stock green code or a generic bass visual. Name what makes it Wobar
- [ ] Nothing in it explains a concept

## Gate 3 — Craft

- [ ] No dead frames: something is always moving (motion floor — camera drift, churn, breath), independent of audio
- [ ] Post chain ON and graded for the piece's register (grade / bloom / grain, all kept low; no chromatic aberration)
- [ ] Grain present — banding protection through platform 4:2:0 re-encode
- [ ] Composition deliberate at 3 checkpoints: intro frame, biggest drop, outro frame — screenshot each and look
- [ ] Audio reactivity normalized record-first (p10/p90, p95 sparse bands) — no raw-channel bindings
- [ ] All performance values on ctrl_master custom pars — nothing hand-buried in op fields

---

## Session log — standard additions

| Date | Added | Source miss |
|------|-------|-------------|
| 2026-06-10 | Seed version — all three gates | heave stress test: still-water + cool-monochrome gaps caught at brand check |
