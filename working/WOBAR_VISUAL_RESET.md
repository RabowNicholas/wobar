---
title: Wobar Visual Design System — the Wireframe-Void World
version: 1.8 (+ §6 restructured into Locked / Testing / Denied, §2 spine revised to match — five rules the finished Blender pieces broke are denied with reasons, the shared instrument physics and the light enter testing, 2026-11-09 — on top of v1.7's §8 third grade preset WOBAR — Rust, first used on the MAKYO cover, 2026-11-03 — on top of v1.6's §8.5 — the per-track macro material set for HOHLWEG's track art, reconciled 2026-09-04 after a cross-machine sync gap left it out of the v1.4/v1.5 line since 2026-08-28 — on top of v1.5's §9/§9.5, the online video presence and live-show lighting ideas, both explicitly experimental/unbuilt, added 2026-09-03 — on top of v1.4's §2.5 public explainer for the composite system, locked 2026-09-01 during the Chris Alba–lens brand audit — see working/WOBAR_BRAND_AUDIT.md — on top of §8's two named Gradient Map presets, GREEN and PURPLE, formalized 2026-08-27 for reuse across pieces)
last_updated: 2026-11-09
last_session: 2026-09-04
status: live — governing. READ BEFORE ANY VISUALIZER BUILD.
scope: The Wobar visualizer design system. v1.0 replaced the corridor spine (v0.2) wholesale. The visualizer is not a rendering of a concept — it is a WORLD with its own physics: low-poly wireframe forms, muted-psychedelic, one contrasting element holding attention. v1.1 opens a second permitted world-state — the same form standing as a physically present object inside a photoreal environment (§2.5). v1.2 records the composite's first build and Nick's confirmation that this is the direction for the brand's visual identity as a whole, not just this piece. v1.3 formalizes the finishing grade as two named, reusable presets and records its first use outside the composite system. §8.5 adds a fourth mode: per-track macro material photography (no object, no wireframe) used for individual track art within an EP. Governs all visualizer work across all five acts. Supersedes the per-act material affinities in TD_REFERENCE §3/§4.
dependencies: [[WOBAR_GRAMMAR]], [[WOBAR_WORLD]], [[WOBAR_EMOTIONAL_REGISTER]], [[WOBAR_OBSCURA]], [[WOBAR_BRAND]], [[WOBAR_FRAMEWORK]]
supersedes: the corridor spine (this file's v0.1/v0.2 — full text in git history, e.g. `git show 1b7afaa:working/WOBAR_VISUAL_RESET.md`)
---

> ### ⚠ WOBAR_BRAND v3 wins — 2026-12-29
> This doc was built on the old brand and has not been rewritten yet. Where it disagrees with [[reference/WOBAR_BRAND]] v3, **v3 wins.** Phosphor green on black is the main color, always, with accents per song. Hardware, wires and code are the look, so rules here against green-forward color or recognizable objects do not hold.

# WOBAR VISUAL DESIGN SYSTEM — THE WIREFRAME-VOID WORLD

> **Derives from `[[WOBAR_GRAMMAR]]`.** The visual is one surface of one world (with
> sound and word). The wireframe-void spine below is the grammar's laws rendered in
> image — Law 0 (muted not vivid; abstract, instructs nothing; meaning emerges), void +
> one element (black + one wireframe form), the element is a mirror, the three-version
> render layers. If this file and the grammar ever disagree, reconcile deliberately.

Nick stepped away from visualizers — output read competent but generic. v0.1/v0.2
diagnosed *why* (below, §1 — still valid), then tried to fix it with the **corridor
spine**: the visual as a *rendering of a concept* (perception failing to render a
higher dimension; non-arrival, drop-as-failure, the stable→collapse loop,
superposition). **That is retired.**

**Why it was retired (Nick, 2026-07-21):**
1. **You cannot render the void — the void is empty.** The corridor tried to depict
   the destination directly. WORLD §2 says the chamber is empty black. There is
   nothing there to render.
2. **Non-resolving impossible geometry doesn't work** — unbuildable, and unwatchable.
3. It was concept-first and heavy, which is exactly what kept producing v0s.

**The replacement is not a new look — it is a new *kind* of thing.** Not a rendering
of a concept. **A world with its own physics.** You don't build the void; you build
the one thing in it, and let the emptiness stay empty.

---

## 1. THE AUDIT — old system vs world v0.6 *(kept verbatim — still the diagnosis; this is where the carried-forward laws K1–K5 live)*

Old system = `WOBAR_TD_REFERENCE §3/§4` + `WOBAR_GLSL_PATTERNS` + `WOBAR_OBSCURA` +
`WOBAR_BRAND` look + shipped pieces (down_bad_3stack, crease_sa, crease_veil).

### Contradictions (old fights world)
- **C1 — The portal-motion spine.** 8 of 10 GLSL shaders are portal/spiral/tunnel/
  radial-burst. World killed "swirly-portal" (web home) and matured toward
  stillness. **Resolved 2026-07-14: retire it.** *(Note: v1.0 permits motion again
  — but as the breathing of a single form, never as a generic portal. See §4.)*
- **C2 — Metallics/gloss first-class vs matte-only.** Internal BRAND contradiction,
  independent of the world. **Largely MOOT under v1.0** — wireframe has no surface
  to be matte or glossy. Line-glow / phosphor is the finish question now, not
  metallic vs matte.
- **C3 — "Desaturated *psychedelic*" framing.** **Kept — and now central:
  muted-psychedelic is the palette law (§6).**

### Gaps (world demands what old system never specified)
- **G1 — No house constant.** Per-act primitives, zero through-line. The
  generic-drift root. **CLOSED by v1.0 — the shared world *is* the constant.**
- **G2 — The mark is absent from the visual system.** World locked **two broken
  circles**. **CLOSED 2026-07-21 — see §7.**
- **G3 — Convergence has no visual grammar.** **CLOSED — the three-layer render
  toolbox, §5.**
- **G4 — Mirror-as-thesis under-built.** **CLOSED — the single element IS the
  Mirror, at any depth including the center (§2, §3).**
- **G5 — The tightrope has no visual guardrail.** **CLOSED — simplicity itself is
  the guardrail (§3).**

### Generic drift (the dissatisfaction root)
- **D1 — Portal/spiral/tunnel/burst = the most generic EDM vocabulary that exists.**
  Strip the palette and the old shaders are stock Milkdrop/Resolume.
- **D2 — House style carried by color alone.** Nothing structural was proprietary.
  **v1.0 fixes this: the proprietary thing is a FORM-WORLD (wireframe-void), not a
  color list.**
- **D3 — CA + bloom + grade + grain** = the universal "make it look pro" stack.

### Still-good (carried into v1.0 as house law — see §6)
*2026-11-09: §6 now sorts these into Locked / Testing / Denied. K1's colour half and K5 are
locked (L2, L1); K1's no-pure-white half and K3 are denied (D1, D2). C1/D1's tunnel ban is
denied as D5.*
- **K1 — Desaturation law** (muted, no pure white, neon ban). Strongest asset.
  Kept, now **muted-psychedelic**.
- **K2 — The palette.** Keep; per-act temperature is the tuning knob (§4).
- **K3 — Imperfect-mirror rule** (85–90%). Elevated to house law.
- **K4 — OBSCURA's whole vocabulary** — still geometry, reflection-geometry,
  symbols that complete only when mirrored, faceless "form without definition,
  presence without identity," negative space as primary form. **This IS the seed of
  the wireframe-void world; the OBSCURA reconciliation (C1) is now CLOSED — §7.**
- **K5 — Abstraction stance** (zero figures). Kept, load-bearing.

---

## 2. THE SPINE — the void world (LOCKED 2026-07-21, revised 2026-11-09)

**The physics of the world** *(revised 2026-11-09 — the rules themselves live in §6;
this is the picture they add up to)*:

- **Forms in black.** Abstract forms — glass, shard, or low-poly wireframe — in a black
  ground. *Was: "low-poly wireframe, edges not surfaces" as the only form; denied as the
  only form 2026-11-09 (§6.3 D3) after both finished Blender pieces landed in glass.
  Wireframe remains permitted, and remains the composite's build rule (§2.5).*
- **Muted-psychedelic** (§6.1 L2). Full palette at an act's peak, muted ceiling always —
  never the bright-line vector-cheese of synthwave/outrun.
- **Density is allowed.** *Was: "naturally empty, you do not fill it"; denied 2026-11-09
  (§6.3 D4).* A dense frame is fine; what keeps it from being a pile is the one element.
- **One element holds attention: the light** (§6.1 L10). One near-white core,
  far down the axis — what you meet in the chamber (WORLD §2), a mirror at any depth
  **up to and including the center itself** (the §8 wide strike, 2026-07-21: the center
  may be *shown*, never *explained*).
- **The music is the physics** (§6.1 L9). Every piece moves under the same
  instrument laws, so pieces with different forms and palettes still read as one world.

**Two permitted world-states (2026-08-13).** The above — form in true black — is the
first. **§2.5 opens the second: the same form standing as a physically present object
inside a photoreal environment.** The frame is no longer necessarily black and empty.
What is invariant across both is the *form* and the restraint, not the ground it sits on.

**Coherence comes from the shared world, not from a repeated mechanic.** Every piece
is recognizably WOBAR because it lives in the same world — the same physics, the same
restraint, the same light — not because it re-runs a formula.

**Simplicity is doctrine, not compromise.** The tightrope (WORLD §0.2) says the
surface stays simple while the cosmology stays submerged. A clean wireframe form
breathing in black *keeps the cosmology submerged by construction.* So the instinct
to simplify and let the music lead is the brand getting **more** correct, not less
ambitious. This is the visual guardrail G5 was missing.

---

## 2.5 THE COMPOSITE — the form as an object in a real world *(added 2026-08-13, Nick's direction)*

The second permitted world-state: the low-poly wireframe form standing as a
**physically present object inside a photoreal environment.** Both registers in one
frame — not a variation on the black void, a different thing the world can do.

**Why it is doctrine and not a look:**

- **It renders the interface.** WORLD §1: *the void is the interface, where the
  lower-dimensional (time-bound) meets the higher-dimensional.* Black-and-empty renders
  one side of that. The composite renders **the meeting.** Photoreal = the collapsed,
  rendered, time-bound world. Low-poly wireframe = the blueprint, uncollapsed (Axis 1 +
  Axis 2, §3). Putting the second inside the first is §1 made visible.
- **It is Law 0 by construction.** The photoreal half is the plain, real *ground*; the
  wireframe half is where the depth emerges. Grounded surface, depth never reached for.
- **Act home: Act 1 RIFT**, and it is the strongest mapping available for that act,
  which was the thinnest in §4. A rift is a tear in the ordinary — and the ordinary has
  to be **intact and continuous** for the tear to read. Act 3 ENCOUNTER is the second
  home.

### The presence law — LOAD-BEARING

**The object obeys the world completely.** Scene lighting, contact shadow, perspective,
depth of field, lens, grain, grade. Total integration. **The contradiction is in its
construction, never in its integration.**

This is the whole mechanic, so the reasoning matters:

- An unlit form floating free of the scene reads as an **overlay** — a sticker, an
  effect. An overlay is dismissible; the viewer files it as compositing and moves on. A
  thing that is genuinely *there*, obeying the light and casting a shadow, and is still
  wrong, is uncanny. **Presence is what makes wrongness land.**
- Breaking the comp to signal otherworldliness is **reaching** (Law 0) — it announces
  the depth instead of letting it emerge.
- **NO ESCAPE (§6.2).** A hovering, unlit, separate thing is the transcendence register.
  An object standing in the room is in the body.

**Where the wrongness lives.** Everything else in the frame lands on its surface. This
one thing you see *through* — WORLD §4's facelessness and §3's "never land on its skin."
The photoreal frame is a field of skins for the one skinless thing to be the exception
to, which reads **harder** than it can in black, where there is nothing to be an
exception to.

### Build rule

**The wireframe must be real geometry, not a shader.** Wireframe modifier → actual
beams → lit by the scene HDRI → real material response. Three consequences, all wanted:

1. It catches the environment's light like anything else does.
2. It has weight and scale relative to the space (scale ambiguity is a second lever).
3. **It casts a real shadow — and a wireframe's shadow is a fractured mess of lines.**
   The shadow is the proof of presence and is likely the strongest single element in the
   frame.

A solid faceted (non-wireframe) version is permitted but weaker: surface returns, and
"you see through it" goes with it.

### What does NOT relax

- **K1 muted ceiling applies to the photoreal half.** Hyperreal never means vivid.
- **K5 abstraction only.** A form — never a craft, creature, or object carrying a
  narrative referent. A recognizable object instructs a reading instead of being
  projected onto (Law 5).
- **No nostalgia read.** "Low-poly like an old video game" is the meaning-wink
  cheese-vector (Law 0). Low-poly is here because it is *the blueprint = the source*
  (§3) — a style reference collapses that argument.

Environment is governed by the register test in §6, **not** by geography.

### The public explainer — locked 2026-09-01

When someone asks "what's with the wireframe thing," this is the line: **the photoreal
half is the real world — nature, real footage. The wireframe half is the code underneath
it, showing through** — the kind of everyday cultural shorthand people already have from
simulation/glitch-in-reality stories, not a doctrine statement. It says exactly what §1
above says technically (photoreal = the collapsed, time-bound world; wireframe = the
blueprint, uncollapsed) in one breath, and it clears WORLD §0/§8's ban on explaining the
cosmology in plain doctrine-register, because it's a cultural reference, not a claim about
what Wobar actually is. Use it. Don't go further than it — the analogy is the whole
answer, not an opening into the private layer underneath.

*(Found while deriving the one-sentence brand story — full reasoning in
`working/WOBAR_BRAND_AUDIT.md`.)*

---

## 3. THE BELIEFS BUILD IN — why the medium IS the brand

Most of these are not metaphors. The medium literally *is* the belief.

**Geography (WORLD §2):**
- **True black = the Void / Chamber.** Empty *is* the content. Where the walls are thin.
  ⚠ **The chamber is metaphysical, not architectural** (2026-08-13) — it is an
  *interface* (WORLD §1), not a room to be built. True black is one way to render it,
  not the only permitted ground. See §2.5 and the §6 register correction.
- **The one wireframe element = what you meet in the chamber.** The encounter. In the
  composite (§2.5) it is a **physically present object** — it obeys the world's physics
  completely and is wrong only in its construction.
- **Wireframe (edges, no surface) = the Portal goes inward.** You see *into* / *through*
  the form, never land on its skin. Looking-in is built into the medium.
- **Wandering = the slow breathing / drift** through the emptiness.

**The Entity (WORLD §4):**
- **Wireframe = all edges at once, front and back = "every moment at once,
  uncollapsed"** (Axis 1). Built into the medium — no superposition trick needed.
- **Low-poly = the blueprint = the source** (Axis 2, "the blueprint of the universe").
  Low-poly is a schematic; you render the source as its own wireframe schematic.
  **Low-poly is load-bearing, not convenience.**
- **No surface, no face, no single form = facelessness over-determined.**

**Doctrine (WORLD §6):**
- **IT'S ALL WITHIN YOU (§6.1):** you see the inside/structure, never the external skin.
- **NO ESCAPE (§6.2):** the void is a chamber you're *in* — heavy, submerged, enclosed —
  not a cosmos you float in. **This is why muted, not vivid, is doctrine:** vivid = the
  trip, the escape; muted = staying in the body.
- **INTENTION (§6.3):** the empty frame *demands* attention — the single element only
  means something because you look. The composition requires the viewer to complete it.
- **NO GURU / empower never instruct (§6.4, §8):** an abstract element instructs nothing.
  You project onto it. The center may be *shown*, never *handed to you as the answer*.
- **THE TIGHTROPE (§0.2, §6.7):** surface simple, cosmology submerged. Simplicity IS
  compliance.

---

## 4. THE ACTS — one world, five behaviors

Whole-brand: the same medium reads as every act. **The act lives in the behavior of
the single element + palette temperature + the layer mix (§5)** — not in a different
primitive per act.

- **Act 1 — RIFT:** element stable, whole, contained. The safe container. Cool/neutral,
  clean wireframe, minimal decay. **Primary home of the composite (§2.5)** — a rift is a
  tear in the ordinary, so the ordinary must be intact and continuous for the tear to
  read. The photoreal environment *is* the intact ordinary.
- **Act 2 — DESCENSION:** element breathes, hypnotic, sinking. It *persists* and pulses
  with the sub — never becomes a different form (EMO Act 2 law: "the form is the same
  form throughout"). Deep dubstep home. (First build: `kekkai_low_poly`.)
- **Act 3 — ENCOUNTER:** element hard to look at — dense, self-intersecting, tension in
  the wireframe, the decay layer rising. Held, organized, not chaotic (EMO Act 3).
- **Act 4 — RELEASE:** the discharge. Max chaos/energy — the one act where the element
  is allowed to break its own form-law. Palette can reach fullest (still muted-ceiling).
- **Act 5 — INTEGRATION:** settles, grounded, the layers balanced. Resolution permitted
  (resolving is no longer banned — 2026-07-21).

**Motion law (all acts):** one form, breathing with the sound. It does not transform
into a *different* shape (EMO Act 2). The one sanctioned loosening is Act 4's discharge.

---

## 5. THE TOOLBOX — techniques (not doctrine; reach for them per-piece)

**The three-version render layers (the convergence grammar, G3).** *Optional per
piece — a strong way to hit WORLD §3's "all three at once," not a required mechanic.*
- **wireframe = Future** (the blueprint, clean structure)
- **sub-displacement = Present** (the body/mass responding now)
- **phosphor-decay + grain = Wounded** (hauntology, the trailing damage)
- convergence = all three composited on the one element at once.

**Confirmed vector-void build recipe (from `kekkai_low_poly`, TD_BUILD_LOG 2026-07-18):**
- Form: `sphereSOP` (poly, low-res) → `noiseSOP` displace (sub-driven) → `wireframeMAT`
  (`wireframemode='tesselated'`). *No native icosphere in sphereSOP — a true geodesic
  low-poly needs a Blender import (still open).*
- Color: white wireframe × single muted color via `hsvadjustTOP hueoffset`; tempo-locked
  hue drift `(me.time.seconds*(Bpm/60)/Huebeats*360)%360`, **timer-only (audio dropped
  from color per Nick)**, muted-psych spectrum, cool-biased.
- Audio: sub → displace, energy → chaos (3-axis tumble + feedback swirl). Transient
  still unmapped.
- Post: HDR (ACES + subtle CA + vignette + 16mm grain + no-pure-white grade).
- Master-driven (`parentshortcut='Ctrl'`).

**Known gotchas:** `wireframeSOP` output can't be instanced directly — insert
`convertSOP totype='poly'` after it. `hsvadjustTOP hueoffset` has no effect on pure
white — tint the wireframe slightly first, then rotate hue.

---

## 6. THE RULES — locked, testing, denied *(restructured 2026-11-09, Nick)*

**Why three lists.** The old §6 was one list of house law, and the finished pieces Nick
approved broke five of them (tunnel_v1, MAKYO, Everyday). A rule a best piece breaks is not
a constraint, it is drift in the doc. The fix is not to drop constraints but to give
experiments a legal place: **constraints hold, and there is always something being tried.**

**How a rule moves**
- **Testing → Locked:** holds across **two finished pieces**, or Nick calls it.
- **Locked → Denied:** only by explicit decision, with the date and the reason written here.
  Breaking a locked rule without that is drift, not a decision.
- **Denied → back:** only through Testing, never straight to Locked.
- Every entry carries where it came from. A rule with no source is not a rule.

### 6.1 LOCKED — holds on every piece

- **L1 — Abstraction only. Zero figures** (K5). A form, never a creature, craft or object
  with a narrative referent. Load-bearing for the anti-cheese stance and for facelessness of
  the entity (WORLD §4).
- **L2 — Muted-psychedelic** (K1, the colour half). Full palette is permitted at the act's
  peak (§4 Act 4), but the ceiling is muted. **No neon. No synthwave / outrun / neon-grid** —
  the sharpest anti-target, the vector-cheese vector.
- **L3 — The ground is black** — or, in the composite (§2.5), a real photographed world the
  form stands in. Never a gradient sky, nebula or decorative backdrop.
- **L4 — Being here, not leaving** (the escape register, NO ESCAPE §6.2 of WORLD). The test is
  register, not geography: does the frame read as *leaving* or as *being here*? Tell =
  implied viewer position — gravity, ground, a place you are in. Banned on that test: the
  cosmos as destination, the untethered camera, ascension, dissolution of the *viewer*,
  anything whose implied position is nowhere. *(Corrected 2026-08-13: the old "black chamber,
  never cosmos, no sky" wording enforced a metaphysical claim as set design. Struck. Watch for
  that category error elsewhere: a WORLD claim hardened into a literal art-direction rule.)*
  Note: a world that comes apart *around* a viewer who stays put (Everyday's outro) passes —
  the viewer is still here.
- **L5 — No woo symbols.** Third eyes, sacred-geometry mandalas, DMT-entity imagery. Banned by
  the tightrope (WORLD §0.2), not by taste. Symmetry itself is allowed (see Denied D2); an
  *iconographic* symbol is not.
- **L6 — The finish is never the identity.** CA + bloom + grade + grain is fine as finish,
  never the substance (D3). **Chromatic aberration is killed** (2026-11-06, HOHLWEG: invisible
  or gimmicky; compression eats it) — do not re-propose.
- **L7 — No overlay read** (composite only, §2.5). An element pasted over a scene instead of
  standing in it breaks the presence law and the whole mechanic.

- **L8 — Held breath → lunge.** Before a drop, motion stops in the near-silence (the form may
  draw back slightly toward the light); the downbeat releases it in one surge and the colour
  floods in at once instead of ramping. *Promoted from Testing (T5) by Nick, 2026-11-09, on
  Everyday drop 1 (bars 15–17; `scripts/blender/everyday/drop1_outro.py`).*

- **L9 — Instrument physics.** Kick = physical (push, mass, shove). Snare = light (the master
  light). Hats = small detail (dust, glints, sparkle). Sub / low end = the section's intensity
  (speed, density, colour depth). Every piece moves under these laws, so pieces with different
  forms and palettes still read as one world. *Promoted from Testing (T1) by Nick, 2026-11-09:
  held across MAKYO and Everyday.* No role for a voice yet: Everyday kept
  the vocal out (Nick, 2026-11-09). Whether a voice ever gets one is open.
- **L10 — The light.** One near-white core at the far end of the axis: the centre, shown, never
  explained. The one near-white thing in frame by intent. *Promoted from Testing (T2) by Nick,
  2026-11-09: held across MAKYO (core) and Everyday (vanishing light).*

### 6.2 TESTING — in trial, with where and what promotes it

| # | Rule | Testing on | Promotes when |
|---|---|---|---|
| T3 | **Open and close on the light alone.** Frame 1 and the last frame are the light in black, so a series reads as visits to one world. | Everyday | A second piece |
| T4 | **Act 4 breaks form, then locks back.** The form may come apart (wander → break → scatter) and snaps back on the drop. Matches §4 Act 4. | Everyday break (bars 49–65) | A second Act 4 piece |
| T6 | **The music builds the world.** Hits assemble the form at the start and take it away at the end. | Everyday intro / outro | A second piece |

### 6.3 DENIED — retired, with the reason, so they are not re-proposed

| # | Was | Denied | Why |
|---|---|---|---|
| D1 | **No pure white** (K1, the white half) | 2026-11-09 | The centre light, the glints and the appear-flash need it, and those are what landed. Near-white is now governed by L10 (the light is the near-white element by intent), not banned. |
| D2 | **Imperfect mirror 85–90%** (K3) | 2026-11-09 | Perfect symmetry is part of what landed in tunnel_v1 and Everyday ("symmetry = order", VISUAL_IDENTITY). The woo risk it guarded against is covered by L5. |
| D3 | **Wireframe / low-poly as *the* form** (§2 spine) | 2026-11-09 | Both finished Blender pieces are glass (MAKYO shards, Everyday pills) and both landed. Wireframe stays a permitted form and is still the composite's build rule (§2.5). §3's reasoning for it stands as history. |
| D4 | **Never fill the frame** (black world-state) | 2026-11-09 | Density landed (tunnel_v1, Everyday drops; "density anytime", VISUAL_IDENTITY). The one-focal-element idea survives in L10. |
| D5 | **No tunnel / portal motion** (§1 C1, D1) | 2026-11-09 | Everyday is a tunnel and landed. The generic-EDM risk D1 named is real; what keeps a tunnel from being stock is L9's physics and the restraint in L2, not a ban on the shape. |

## 7. CLOSED THREADS + LEGACY

**G2 — the mark. CLOSED 2026-07-21.** The two-broken-circles mark has a home in the
wireframe-void world: line-based, it belongs. It can sit **at the center** — the
faceless face as the thing you reach — now that the center may be shown (§8 wide
strike). No longer forced; it fits the medium natively.

**C1 — the OBSCURA reconciliation. CLOSED 2026-07-21.** OBSCURA's still
reflection-geometry ("form without definition, presence without identity," negative
space as primary form, symbols that complete only when mirrored) *is* the
wireframe-void world's cousin — the same vocabulary (audit K4). OBSCURA is no longer a
contradiction to reconcile; it is a dialect of this world. (The prior corridor-era C1
proposal — OBSCURA as "the other side where the artifact dissolved" — died with the
corridor spine.)

**LEGACY — retired, not deleted:**
- The **corridor spine** (v0.1/v0.2): non-arrival, drop-as-failure, stable→collapse
  loop, superposition. Full text in git (`git show 1b7afaa:working/WOBAR_VISUAL_RESET.md`).
- `prototypes/corridor/` (the WebGL collapse sketches), `tunnel_oxidized`,
  `corridor_v1` (POP-3D lit tunnel), the **Corridor Build** loop. All superseded.
  Kept on disk as rig-building history; not part of the identity.

---

## 8. FIRST BUILD OF THE NEW WORLD

`touchdesigner/networks/low_poly_sphere/kekkai_low_poly.toe`, network `/project1/vv_test`.
Act 2 / deep dubstep (kekkai). Full recipe in §5 and `working/TD_BUILD_LOG.md` (2026-07-18).

**Still open at build level:** true geodesic icosphere via Blender (sphereSOP has none);
bias the hue drift to the cool half (full spectrum dilutes the Act-2 ID); map the
transient signal; the sphere is *one example* — the world is bigger than the sphere.

**New ground truth, not yet built to — added 2026-08-20 (`WOBAR_WORLD.md` §1).** Nick's
actual experience of the void is disorientation from the geometry itself not resolving:
infinite corridors in every direction, rooms with no floor/ceiling/walls to orient
against. This is *not* a reopening of the retired corridor spine (§7 — that died trying
to build the impossible geometry literally). The mandate is to produce the same
disorientation by buildable means — reference-removal pushed past the current
one-object-in-black state, corrupted spatial legibility (surfaces that stop reading as
floor/wall/ceiling — datamosh-type corruption is one candidate mechanism), and recursion
(TD Feedback TOP) standing in for true infinity rather than modeling it. No build exists
yet; no act mapping decided.

**The composite (§2.5) has its first build — 2026-08-20, the HOHLWEG EP cover, ERNSTFALL.**
Nick, on seeing it finished: *"this is the first iteration of the brand's visual identity...
move in this direction as a whole."* Not a one-off test — this is now the confirmed direction
for the brand's visual identity, not only this piece. Release artwork has vector-void on it
for the first time (WORLD §7.5's organ that carries the world visually most); Spotify Canvas
still doesn't.

**The pipeline that actually worked departs from the pure-Blender spec above — worth
recording as a validated alternate path, not a violation of the build rule:**
- **Environment plate: Midjourney (v8.2, `--raw`, low-moderate `--s`), not photographed or
  hand-modeled in Blender.** Iterated via Remix/Vary(Subtle) on one candidate rather than
  fresh generations per pass, so composition held steady while only the grade language
  changed between rounds. A clearing described in-prompt as *empty and undisturbed* (never
  as an object) kept Midjourney from pre-filling the spot reserved for the wireframe.
- **Object: Blender, per spec.** Wireframe modifier on real geometry, Principled BSDF with
  built-in Emission (single muted hue, no pure white), rendered on a black ground for a clean
  matte. The bore-hole refinement discussed for the object's specific EP-message payload was
  deliberately skipped (Nick's call) — the form carries the piece as an abstract mirror-object,
  not as the literal "hollow = one way through" pun originally proposed.
- **Compositing: Photoshop, not Blender's own HDRI/shadow-catcher pipeline.** The presence law
  (§2.5) was hit through manual moves instead of a physical render: Screen blend mode to drop
  the render's black background; **partial burial** — a masked, feathered duplicate of the
  ground plate painted back in front of the object's base — standing in for a cast shadow,
  arguably stronger than one would have been since it's true occlusion rather than an inferred
  shape; a hair of Gaussian Blur plus reduced opacity so the object's edges pick up the same
  atmospheric haze as the rest of the frame; **light wrap** — the surrounding foliage's own
  sampled color painted faintly along the object's silhouette in Overlay; **light spill** — the
  object's own color, low-opacity Screen/Linear-Dodge, pooled onto the ground and nearest
  surfaces around it, so the light reads as coming from the object instead of sitting on top of
  the frame.
- **Grade: a Gradient Map built from the documented patina route**
  (`#0E0813 → #1E505A → #4D6149 → #5C7470 → #7A8A6F`), Soft Light blend at moderate opacity,
  plus a Curves pass lifting the black point off pure `#000000` and capping the white point —
  the whole-image unification step that made object and environment read as one photograph
  instead of two separately-toned pieces.

**⚠ Open tension, flagged not resolved.** The brand check (`wobar-brand-check`, 2026-08-20)
scored this piece against ERNSTFALL's actual register (Act 1 → the rift → Act 2 cusp) and
found it reading closer to the **Act 2→3 cusp's anticipation/dread** than Act 1's *"you are
safe here."* Nick accepted that register as this piece's intentional read and has now
generalized the grade as brand direction — which means **the default mood this pipeline
produces skews heavier than Act 1's canonical promise.** A future Act 1 piece built on this
pipeline will need deliberate attention (more light held in, less crush in the walls) to still
land as safety rather than defaulting to the dread register this first build settled into.
Not a contradiction to resolve now — the thing to watch the next time this pipeline is used
for an Act 1 piece specifically.

**Named grade presets — formalized 2026-08-27, saved as Photoshop `.grd` gradient
presets.** The whole-image Gradient Map + Curves finish from the HOHLWEG cover build is
now two reusable house treatments, not a one-off recipe re-derived per piece:

- **`WOBAR — Green (Patina)`** — the original HOHLWEG ramp:
  `#0E0813 → #1E505A → #4D6149 → #5C7470 → #7A8A6F`
  (offblack-purple shadow → oxidized teal → aged moss → patina green → lichen sage.)
- **`WOBAR — Purple`** — new, assembled from the already-locked "Purple spine" +
  mauve family in `WOBAR_GLSL_PATTERNS.md`'s color constants, not invented fresh:
  `#190028 → #2D0546 → #5A0F78 → #6B2E87 → #A085AE`
  (Deep Purple Dark → Deep Purple Mid → Deep Purple Hi → WOBAR Purple → Dusty Lavender.)
  Highlight stop is Dusty Lavender, not white — holds K1's no-pure-white ceiling the
  same way Lichen Sage does on the green ramp.

**Procedure, either preset:** Gradient Map adjustment layer set to the saved gradient,
blend mode Soft Light, opacity 40–70% to taste, plus a Curves pass lifting the black
point off pure `#000000` and capping the white point — the same unification step that
made the HOHLWEG object and environment read as one photograph. Soft Light on a
Gradient Map also retints any pure-white elements in the frame (e.g. line art) toward
the preset's hue for free, without a separate color pass on those elements.

**First use outside the composite system, 2026-08-27:** the green preset applied to a
flat cut/graphic asset (a *SAMPLES I'LL NEVER GET CLEARED* flip cover — LSDREAM ×
Kill The Noise *Stink Mode*, dark/wonky 140 register) rather than a photoreal-composite
piece. Worked without modification — the grade travels across both the composite
world-state (§2.5) and a plain graphic-cut piece, which is the first evidence it's a
house finish and not something specific to the HOHLWEG pipeline.

**Purple's first use, 2026-10-12: the `skid` cover** (`assets/cover-art/skid/`), built in
§8.5's macro-material mode (no object, nothing composited in). The preset now has a file:
`assets/brand/gradients/wobar_purple.grd` (stops evenly spaced at 0/25/50/75/100; the green
preset still has no exported file). **Soft Light landed at 30%, below the 40–70% range
above.** At 50% the plate's teal was gone and the frame read as a nebula: dark field, pale
flecks as stars, the streak as a galaxy arm. The second hue was what said *oil on a road*.
On a plate whose material is identified by its colour interference, the grade's ceiling is
wherever the second hue dies, not the range.

**Third preset, 2026-11-03: `WOBAR — Rust`, first used on the `MAKYO` cover** (a found
photograph of orange spider lightning; see [[working/WOBAR_ACTIVE]]). It was built to
accentuate a warm subject and make a grey-green cloud pop, where Green and Purple would both
have pulled the frame cool. It derives from the vault's **oxidized-rust route**
(`WOBAR_TD_REFERENCE.md`), with every stop taken from its warm-desaturated table:
`#0E0813 → #6F4E3A → #8A5A3D → #A6633D → #C17A4E → #C7BBA6`
(offblack → oxidized copper → dried tobacco → burnt amber → muted orange → bone), stops at
0/20/40/60/80/100. The highlight stop is bone, which holds K1 the way Lavender and Lichen Sage do.
- **The route's `#2D0546` purple stop was dropped (Nick).** A Gradient Map maps the darkest
  tones to the first stops, so the purple cast the dark sky violet. That muddied the orange
  and added a second cool hue competing with the cloud. The shared purple-black shadow end is
  a family tie across presets, not a requirement. Drop it when the piece's one cool element
  has to stand alone.
- **The cool element is protected with a mask, not a separate preset.** Paint it out of the
  Gradient Map's mask, then add a Hue/Saturation layer (Cyans/Greens) clipped to the inverted
  mask so it can be nudged toward patina `#5C7470`. The orange around it does most of the
  popping through complementary contrast, so the saturation push stays low.
- **File:** `assets/brand/gradients/wobar_rust.grd`.

---

## 8.5 THE PER-TRACK MACRO SET — HOHLWEG track art *(added 2026-08-28, reconciled into this line 2026-09-04 — see version note)*

**A second mode alongside §2.5's composite, used for individual track art rather than the
cover.** No wireframe object, no compositing — pure macro material photography, same
grade language as §8's pipeline, one material per track. The cover keeps the wide corridor +
wireframe composite from §8 unchanged; this is what sits under it per-track.

**Shared prompt architecture, for reuse:** `Extreme macro close-up of [material], cropped so
tight it fills the entire frame edge to edge with no background visible, [material-specific
detail], natural surface irregularity, [matte / damp-sheen line], no water droplets,
documentary nature photography, medium format film, desaturated cool color grade, muted
[color family] tones, petrol and oxidized-teal undertones in the shadow, overcast diffuse
light, no warm tones, heavy and quiet, vertical frame --ar 9:16`. Explicit `--ar 9:16` —
the words "vertical frame" alone did not hold the aspect ratio.

**Assignment against [[working/HOHLWEG_EP]]'s act mapping:**
- **ERNSTFALL** (Act 1 → the rift) — beech leaf surface, translucent cuticle over visible
  cell structure, veins converging on a diagonal that reads as a fault line under an intact
  skin. The pre-tear frame, not the tear itself.
- **ABGRUND** (Act 3 ENCOUNTER, purely) — tangled root, sinewed and knotted, descending into
  black at the frame's edge. Strongest match of the set — reads as held, still, confrontational
  without any staging.
- **GRUND** (Act 3→4 cusp, the floor) — packed earthen ground, compacted dirt and stone.
  **⚠ Flagged, not resolved:** this reads as continuous with ABGRUND's register (tight,
  airless, still falling) rather than landing the crushing-to-grounding turn the track
  itself is doing. Right material (*Grund* = ground, literally), register not yet solved.
  Candidate fix if revisited: something that signals arrival/opening rather than another
  claustrophobic macro — not yet attempted.

**ATEM has no image yet, and the first concept was rejected.** A knot-hole/cavity in root
wood (hollow = *hohl*, breath = *Atem*, air moving through the hollow) generated as a
symmetric dark void with a soft internal glow — and reliably pareidolia'd into an eye
(centered circular hole + blurred highlight = pupil), which read as staged rather than
documentary regardless of prompt tuning (`--no eye, pupil, face, symmetry, perfect circle`
did not fully kill it). **Concept pivoted to the interlude's own text** (*"rock bottom...
strips you down to your core"*) rather than the *hohl/Atem* wordplay: a broken root, bark
split and pulled away, pale inner core exposed against dark weathered bark, irregular
fracture edges (no clean cut, no symmetry to read as a face), breath as low mist in the cold
air around the break, no internal light source. Prompted, **not yet generated/reviewed.**

**Moss on stone — a fifth world material, not yet assigned to a track.** Pulled directly
from the corridor prompt's own environment description ("moss and lichen covering the
banks"), so it belongs to the set without argument on subject matter. First generation came
back too saturated/lush-green against the rest of the family's desaturated grade — reads as
a healthier, more vivid green than "muted moss-green," needs the same desaturation pass
pushed harder before it sits next to the other three without looking like a different shoot.
Of the four variants generated, the ones with a rock face cutting the frame on a clean
diagonal (echoing the vein-line composition in the ERNSTFALL leaf shot) read stronger than
the ones with uniform moss coverage and no exposed stone to anchor the eye.

**First use outside HOHLWEG, 2026-10-12: the `skid` cover.** The mode used as a
standalone single's square cover, where §8.5 was written for per-track art under an EP
cover. Material: a thin motor-oil film on wet black asphalt (Act 4 RELEASE). Composition:
the film covers most of the frame, a wedge of bare wet tarmac on one edge, a pale diagonal
streak as the focal shape, and a dark empty corner reserved for the mark. Grade and its
ceiling are in §8.

The prompt **departs from the shared architecture above**, and the departures were forced:
- **"Extreme macro" plus *thick / viscous / dragged* turned the film into sludge.** The
  working prompt is *top-down close-up* with *thin iridescent film*, plus negatives for
  *thick, sludge, paste, paint, mud*.
- **"One single ribbon" gave almost all asphalt.** Ask for a wide slick covering most of
  the frame, and get the shape by describing direction (*streaked in one diagonal
  direction as if pulled fast*).
- **"rainbow" in `--no` killed the colour.** Leave it out; *no neon, saturated* is enough.
- **Flat matte light read as dry, and as a fold.** Wet highlights and *overcast sky
  reflecting in the water* are what keep it oil and stop it reading like `crease`.
- **`--ar 1:1`, not 9:16**, since it is a cover. *Lower right corner dark and empty* held.

**The one realism tell:** the bare stones on the edge melt into each other with a webbed
gloss at full resolution. Invisible at cover size.

**Open:** GRUND's dirt shot needs a register fix (see above) · ATEM's revised prompt is
untested · moss needs a regrade toward the muted family palette before use · what job the
moss piece is for (an EP piece, Spotify Canvas, general world-texture bank) is undecided.

---

## 9. THE VIDEO PRESENCE — audio-reactive fixture as source *(experimental, added 2026-09-03 — idea only, not yet built)*

**⚠ Experimental. Not doctrine — nothing below is locked until something is actually
built on it.** This records an idea reached in conversation, to test, not a rule to
build to.

The open question was what WOBAR's **online video presence** actually looks like —
distinct from a single cover-art piece (§2.5/§8) and distinct from live-show lighting
(§9.5). Proposed direction:

- **Simple, low-detail environments** — forest, canyon, similar — kept dark/
  underexposed. The scene's job is to be a plain, mostly-dark ground, not a rendered
  set piece. Detail stays low on purpose, so it doesn't compete with the light for
  attention.
- **The light source is the visual event.** An audio-reactive fixture (form open —
  could be the existing wireframe form per §2.5, could be something else) provides the
  only meaningful light in the frame and is what moves/responds to the track. Same
  "source, not receiver" logic as HOHLWEG's wireframe (§8) — it should look like the
  fixture is lighting the space, not sitting in someone else's light.
- **Reference, not a style mandate: Klangkuenstler's stage-lighting work** (concentric
  rings, tiered tower structures at Monegros/Outworld). What's being borrowed is the
  *intentionality* — synced, restrained, reads as one coherent instrument rather than a
  scattershot rig — never the palette (monochrome was Nick's example only, explicitly
  not a rule) or the specific rig geometry. Palette and fixture form stay open per-piece.
- **Distinct from live-show lighting (§9.5).** No shared literal mechanic is required
  between the two — per §2.5's own principle, coherence comes from the shared world,
  not a repeated mechanic (line 108).

## 9.5 LIVE-SHOW LIGHTING *(experimental, added 2026-09-03 — idea only, not yet built)*

**⚠ Experimental, unbuilt.** Physical lighting design for live performance — wash
lights, simple lasers, tube lights — audio-synced, built to create a seamless
audio/visual experience. No prior doctrine covers this; `working/WOBAR_ACTIVE.md`
flags live as "the strongest expression of the world anywhere," but nothing before
this was written on lighting specifically.

- Everything fires because the audio calls for it — intentional and synced, never
  unsynced ambient or spectacle-for-its-own-sake lighting.
- Multiple fixtures are fine as long as they read as one instrument responding, not a
  pile of independent effects each running its own pattern — the physical-rig version
  of "one focal form, never a pile" (§6, line 335).
- Palette, rig shape, hardware: open. Klangkuenstler is a reference for the
  intentionality/restraint, not a spec.
