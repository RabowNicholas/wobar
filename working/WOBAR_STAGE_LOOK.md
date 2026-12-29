---
title: Wobar Stage Look — the costume test and the chest piece
version: 0.2 (green chest light proposed for brand v3, not confirmed)
last_updated: 2026-12-29
status: live
scope: How Nick reads on stage, in footage and in press — the personal signature the brand audit never built. Owns the stage-look decisions and the chest-piece design rules. Not the visualizer (WOBAR_VISUAL_RESET) and not the mark itself (WOBAR_BRAND).
dependencies: [[reference/WOBAR_BRAND]] · [[working/WOBAR_SOCIAL_PLAN]] §3.6
---

# WOBAR STAGE LOOK

## 1. Why this file exists

The test is Chris Alba's: **could a stranger costume as you and be recognised.** The old brand audit skipped it because the old brand called Wobar faceless. Nick had already lifted that for himself.

**The rail (WOBAR_BRAND):** a face in frame is fine, a personality being sold is not. The signature carries **the mark**, never a character or a persona prop.

> **Proposed 2026-12-29, not confirmed by Nick: phosphor green light instead of amber.** Brand v3 says green is the main color, always, so this file is written that way. Amber was there to avoid the ice-blue Iron Man look, and green avoids it too. **Check with Nick before anything gets made.**

---

## 2. The base — what Nick already wears

Long curly hair · very baggy cargos · combat boots · oversized tee, long-sleeve, or a tight tank.

**Verdict: authentic, not iconic.** It is the default uniform of a large share of any bass crowd — a fan dressed this way reads as *a guy at a bass show*. It is the base, not the signature. Its value is that it is true (nothing manufactured).

**Decided:**
- **Hair down on stage, always.** The ponytail is for studio and daytime. Rooms are dark with the screen behind, so the crowd reads silhouette, not face — a backlit curly mane is a silhouette; a ponytail is not.
- **The uniform stops varying.** Same cut, same boots, same top type. Recognition is built by repetition.
- **A light top, not black.** Black on a black visualizer disappears — the same failure as SOCIAL_PLAN §3.6's dark-on-black legibility constraint. Bone, ash or lichen sage (the sage mesh top in the 2026-10-05 test photo already proves it).
- Fabric: matte, washed, earthy, never neon. The light is the only bright thing.

## 3. The signature — the chest piece

**One object, and it is the mark.** The hair and clothes say *Nick*; the mark says *Wobar*. The combination is unownable by anyone else and survives a press photo.

**Private shorthand: "Tarzan meets Iron Man."** A piece of hardware, worn. **Never in public copy, bio or press** — it turns the look into a reference to other people's characters.

### Design rules

| Rule | Why |
|---|---|
| **Metal plate with the mark cut *through* it as slots; light behind.** The glowing shape *is* the mark | A fully lit disc is the arc reactor. The light forms the broken rings |
| **LED, not polished metal** | Reflection depends on venue front-light (often none) and returns random glints, not a shape. Self-lit is the only consistent version — and the fan version needs it |
| Matte aged metal overall, **only cut edges and high points brushed bright** | Edges outline the mark under camera flash; LEDs carry the stage |
| **Phosphor green light (proposed; was amber/bone). Never cyan or ice-blue** | It's the brand color, and at crowd distance color is the only thing separating this from Iron Man |
| Slow attack/release, swells with the low end, never strobes | Reads as breathing with the music instead of flashing |
| **~10cm diameter** | See §4 |
| Short thick leather cord + back strap, worn high at the sternum. **No chain, no beads** | A chain swings and flips over the decks. Beads read kandi |
| **Mark geometry exactly as locked** — gaps not widened | See §5 |

### The read at two distances (the Rezz-goggles model)
- **In the room:** *the light on his chest.* Position and glow are the signature; the logo does not need to resolve. Brightness and diffusion matter more than size.
- **Up close — phone video, press, thumbnails, a costume:** the mark resolves. This is where the costume test is actually judged.

At distance a glowing chest will always rhyme with an arc reactor. **Accepted** — context (hair, booth, bass show) disambiguates, the costume is judged up close where it is unmistakable, and green holds the distance read.

### Material direction (round 1 renders, 2026-10-05)
- **B — The Forge: out.** Rivets, bail and centre disc are the most arc-reactor of the three.
- **A — The Relic:** best material — verdigris copper reads *excavated artifact*, unlike anything in the scene. Textured centre too busy.
- **C — The Void:** best legibility — clean face, the mark is the only thing. Violet reads LED/tech.
- **Leading: A's material + C's clean face**, now with green light. Not locked, and not rendered in green.

### Signature show moment
Everything goes dark except the mark, breathing with the sub. Placement in the arc is Nick's call, unmade.

## 4. Scale — 10cm, not 13

Initially specced at 13cm for crowd legibility of the logo. **Revised:** the crowd only needs one light at the chest; the mark has to resolve in front-row video, press and thumbnails. ~10cm does that, stays a wearable fashion piece rather than armour, and is lighter on the cord. Confirm with the cardboard test (§6).

## 5. The mark at 10cm — from `assets/brand/SVG/logo-black1080.svg`

- Outer ring ~82mm across, **4mm slot** (stroke 40/1000)
- Inner ring ~66mm across, **2mm slot** (stroke 20/1000) — glows dimmer, by design of the mark
- Both breaks ~6° of arc → **~4mm of solid metal bridge.** The breaks are what make it stencil-cuttable: a closed ring would drop its centre
- **The SVG is strokes.** Cutting services need closed outlines → Illustrator, Outline Stroke, export DXF

*Correction on record:* widening the gaps for distance legibility was proposed and withdrawn the same session — the mark is locked and never varies.

## 6. Prototype path

0. **Cardboard at 10cm**, phone light behind, filmed in the dark from 15–20m.
1. **v0 — commission.** Light-up logo pendants already exist as fan merch (a 3D-printed A State of Trance piece was the reference, 2026-10-05: square box, logo cutout, LED behind, bead cord). Architecture is identical. Brief a maker: round, ~10cm, one color only (green proposed, was amber), outlined SVG, leather cord, as thin as the battery allows.
2. **v1 — build.** Copper/brass faceplate 1–1.5mm via SendCutSend or Ponoko · 3D-printed back housing 15–20mm · opal acrylic diffuser · WS2812 mini/COB strip at ~66 and ~82mm · Seeed XIAO ESP32-C3 · INMP441 mic, low-end follower · 500–1000mAh LiPo · patina by liver of sulfur (dark) / ammonia-salt fume (verdigris). Order spare plates.
3. **Final — metalsmith or armour maker**, briefed from a working prototype, not a render.

## 7. The fan pendant — later, not now

**Mic-reactive, not stage-synced.** Each pendant listens to the room and reacts to the same bass Nick is playing. No transmitters, no venue dependency, works at home with the record. Same principle as the audio-reactive visualizers.

**Why it fits:** fans already make and wear glowing logos of artists unprompted (the ASOT piece).

**Two tiers:** fans get a printed version; Nick's is the aged-metal original.

**Gated on audience.** Merch sells to people who already recognise the mark on him. Before that it is a gadget.

## 8. Open
- Material: A+C combination unconfirmed; copper vs brass ageing.
- **Green or amber: Nick's call.** If green, which one, and how it looks against verdigris copper, which is also greenish. Darker metal may separate better.
- Where the blackout moment sits in the arc.
- The outfit round (light top variants) has not been run.
- Whether the lit mark becomes the one repeated image for the whole brand. Raised 2026-12-29, not decided.
