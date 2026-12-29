---
title: Wobar Closed Loops
version: 1.3
last_updated: 2026-12-29
status: live
scope: Completed project loops archived from WOBAR_ACTIVE. Reference only — no action required.
dependencies: [[WOBAR_CONTEXT]]
---

# WOBAR CLOSED LOOPS

Loops moved here from [[working/WOBAR_ACTIVE]] at session close-out. Most recent first.

---

## The old brand (v2 and before) — RETIRED 2026-12-29

**What it was:** bass music as a portal inward with a mirror at the center. Shadow work, three versions of the self, nine beliefs, the Magician and Creator archetypes, desaturated purple, a wireframe void, and a vocabulary to match (the Mirror, Wanderers, the Ether, the Passage, glimpses).

**Why it was dropped.** Nick rebuilt the brand from what they actually make and like. The old one kept adding layers of explanation, and that was the tension: "I think my outward facing brand should just [be] the visualizers and music and focusing on getting lost in it. That is the tension I keep feeling whenever we do this kinds of exercises." Portal: "the word portal can just disappear. I don't like it." No escape and no gurus: "Kill no escape. Kill no gurus."

**Don't re-propose:** portals or mirrors as concepts, shadow work or anything spiritual as a message, purple as the lead, a wireframe void as the identity, a coined name for fans, a meaning for the mark, or monotony as the enemy (it's complacency).

**What survived:** the mark, the daemon, localhost, root access, the terminal, OCR A, the 5 Acts as a loose feel, avoiding rushed tension and release, and the build rules in [[working/WOBAR_VISUAL_RESET]] §2.

**World Doc thread, closed with it.** WORLD never left draft. Its open questions (where the ground truth sits, the first void poem, the first Passage) are moot.

**Where it is:** `archive/brand_v2/`. History only.

---

## Everyday — A$AP Rocky flip visualizer (Blender) — SHIPPED

**Closed:** 2026-11-11. Nick approved the final 4K ("perfect") and read the bar-97 peak glints at full quality as good. Full case: [[reference/blender_cases/EVERYDAY]]. Reusable part: `KIT_Everyday` in kit v0.2 ([[reference/blender_kit/README]]).

**What it was.** The first full-song Blender piece built with Claude over MCP (2026-11-07 → 11-09). It's Act 4 pure, 3:39 / 128 bars at 140, and audio-locked to Nick's kick, snare, hat and low-end stems. tunnel_v1's three nested glass tunnels had the clock taken out: every phase (travel, spin, colour, pulse) became a driver off `WOBAR_CTRL`, so the tunnel moves with the song instead of with scene time. It uses a 4-way kaleidoscope comp and a white vanishing light. The build restructured [[working/WOBAR_VISUAL_RESET]] §6 into Locked / Testing / Denied. L8 (held breath → lunge), L9 (instrument physics) and L10 (the light) were locked, and five rules the finished pieces broke were denied with reasons.

**How it finished.** It rendered at 2160×3840, 64 samples, with motion blur and 16-bit PNG: 6,583 frames in ~37 h on the M1 Max (~20–23 s/frame). The deliverables set the standard for every release: a **ProRes master in the orientation it was made, a 4K horizontal for YouTube and a 1080 vertical for socials, nothing else.** The horizontal is the master rotated 90° clockwise, because Nick designs pieces to work rotated. No second render, no crop. The final audio is the 2026-11-11 re-export, swapped in without a re-encode. An earlier export that day came out 33 ms late against the stems, which is why any new mixdown has to be checked against the kick stem before it goes into the videos.

**Where it lives.** Release packet: `/Volumes/music/releases/1_in_progress/flips/everyday/`. The track itself is unreleased; the packet still needs the cover PSD and cut-downs. Working file `/Volumes/music/blender/everyday_tunnel_v1.blend`. The PNG frames (~235 GB, `renders/everyday_final_4k/`) are redundant now that the ProRes master exists and are held for Nick's drive cleanup.

---

## Master Chain v1 — mix quiet, master hard — RETIRED, REPLACED BY CLIP-TO-ZERO

**Closed:** 2026-11-03. Nick's call, after rebuilding his project structure on Bafmetrics' clip-to-zero method. Current state: [[working/WOBAR_ACTIVE]] §Clip-to-Zero. Rewritten posture: [[reference/WOBAR_SONIC]] §Mastering.

**What it was: the other school.** Mix with headroom, then master as its own stage. Production sets carried a permanent Utility so every render landed at **~−16 LUFS-S, peaks around −6 dBFS**. That fed a fixed in-house chain: trim → **God Particle** (100%) → **Pro-MB** (one sub band, insurance) → **Ozone** (Imager mono <120 → EQ → Exciter → Maximizer IRC 5, −1 dBTP). Two decisions per track: EQ and Maximizer gain. It was built 2026-08-01 from heavy research and designed for *bounded error under compromised monitoring*. Every value was chosen so a wrong guess stayed survivable. Full record kept on disk: [[working/WOBAR_MASTER_CHAIN_V1]] (reasoning + change log), [[working/WOBAR_MASTER_CHECKLIST]] (procedure), both marked retired.

**Why it lost.** The level and the final character were decided *last*, by pushing a quiet mix into a complex chain that nobody could fully see into. God Particle was never measured. You produced and mixed blind to the final sound, then hoped the chain would make it loud and good. Clip-to-zero moves that decision to the start. You work into the clipper the whole time, so every move is heard at its final level. Nick's words: much louder mixes, much more surgical, no hoping at the end. **The win is systemic.** Production itself got better, not just the master.

**Which old rules died with it:** *master follows the mix* (there is no separate master now) · *loudness is not a goal* (loudness is now built deliberately, in the mix) · *fixed template, bounded error* (the chain was the template). **Survives:** a mastering engineer is still a later hire · sub mono <120 Hz carried straight over onto the new bus · Ozone's Maximizer stays as the final stage.

**Don't re-propose:** going back to a −16 LUFS mix bus feeding God Particle/Pro-MB, or a master chain that has to *fix* the mix. **Amended 2026-11-09 (Nick), after reading Baphometrix's CTZ doc §7.a/§9/§10:** final processing on the master (EQ, imaging, Ozone) is allowed, but only if the mix was built clip-to-zero first and the mastering limiter still triggers *only* on the framework hits (kick/snare), at about 1–2 dB of gain reduction and never more than 3–4. If anything else triggers it, fix the bus feeding it (drive that bus's clipper up a little and pull its fader down by the same amount), not the master. Baphometrix's split is clipper + one limiter, so two limiters in series aren't part of it. The old open items (Soft Clip untested, the GP measurement protocol, IRC IV vs 5) went down with the chain. They aren't live questions now.

**Caveat at retirement:** the replacement **hasn't been heard in the wild yet**: no big system, no phone, no level-matched references. If it fails there, the fix is in the clip-to-zero mix, not a revived chain.

---

## Obscura — RETIRED, EVOLVED INTO WOBAR.LITE

**Closed:** 2026-09-01 — Nick's call, mid-session while building out the Chris Alba–lens brand audit. His own words at retirement: *"it was all abstract with no real action."* Full session record: [[working/WOBAR_BRAND_AUDIT.md]], WOBAR.lite section.

**What it was.** A fully-designed, Act-5-only immersive installation, locked as `reference/WOBAR_OBSCURA.md` since 2026-04-05: four internal stages (Aperture/Chamber/Projection/Exposure), each with its own solfeggio frequencies, isochronic pulse targets, and minimum durations, built on Yoga Nidra and Holotropic States theory. Staging included a haze wall keeping Nick invisible until the deepest stage, and engraved personal objects meant to become "identity totems." Its defining musical instruction, at the deepest stage: *"maximum hypnotic repetition."* Never built or performed — a complete concept that stayed a concept.

**Why it's retired, not just archived.** When Nick described what he actually wanted next — a bookable, separately-marked identity for the softer, more emotional 80–120 BPM side of his sets (Acts 1 and 5, without the confrontational middle) — he named Obscura directly: *"This is what Obscura was and is becoming."* But checked against the actual document, the two didn't match on the axis that mattered most: Obscura's core musical language is explicitly hypnotic; what Nick described wanting is explicitly **organic, "rather than hypnotic and structured."** Rather than quietly merge two things that pull in different directions, the discrepancy got surfaced and Nick chose retirement over a rename — WOBAR.lite is a new, practical identity that evolved out of Obscura's territory (Act 5, "the void made physical," the same-world-different-era mechanic) without inheriting its specific hypnotic/installation design.

**What survives, and where.** The Eras mechanic itself — flagged and parked in `WORLD.md` §7.5 since before Obscura existed — is now formalized, with WOBAR.lite as its first real instance. `reference/WOBAR_OBSCURA.md` is kept on disk, marked retired rather than deleted, specifically because Nick wants the option to pull elements forward (the haze wall, the totems, the four-stage structure) into a future, more built-out version of WOBAR.lite once it's further along. Nothing here is a dead end — it's the "idea" stage of the audit's own Superpower pattern (idea → action → results decide), and WOBAR.lite is where that cycle finally reaches "action."

---

## Brand Psychology as an educational series — SUPERSEDED BY ITS OWN RESEARCH

**Closed:** 2026-08-04 — Nick's call, on the evidence the branch itself commissioned. It was not abandoned and it did not fail in the field: **it was killed before launch by the round designed to feed it.** Nick: *"i want only the context that we ended on being marked as active in the vault. i want no chance of old context sneaking in."* The **subject** survives and is now belief 2 of [[working/WOBAR_GIVEBACK_NICHE]]; the **frame** — teaching brand theory to small artists — is dead and must not be rebuilt.

**What it was.** The second branch of give-back, conceived as a sibling to the tension-and-release branch: brand psychology *taught*, as analysis rather than testimony, to the same DJ-producer audience. Nick's spine for it: *"Brand is what ties together every release, every show, every set — a way to have intention behind every action. It's really easy to get lost on the marketing side of music."* **Planned series: brand archetypes · brand voice · visual identity — online, live and physical.** Three decisions were locked up front — **curator not judge · no teardowns yet · analysis not testimony** — and six research briefs were written to be pasted into subagents. Four ran on 2026-08-04 (131 of 200 searches). The plan doc `RESEARCH_PLAN_BRAND.md` was **deleted** at close-out; its method lessons survive below and in [[working/RESEARCH_BRAND_PSYCHOLOGY]] §8.

**What killed it — three findings, each independently sufficient.**

**1. The null result, and it is the single most decisive datapoint the vault has ever produced about a format.** `effi summers creative` — 2.51K subscribers, 122 videos, verified directly off the channel page. Her catalogue is the proposed product almost exactly: *"music artist branding case study | Måneskin / Sia / Lizzo / The White Stripes,"* plus *"5 branding pillars for music artists,"* *"defining your tone of voice,"* *"building your authentic visual world (brand) as a musician."* Analysis-and-curation posture, aimed at small artists, no *look-what-I-did*. **Typical video: 150–700 views** (Måneskin 664, Sia 701, Lizzo 575, White Stripes 260). Last upload three years ago. **The format was run, at length, in the right posture, at the right audience, and it did not travel.**

**2. The space is occupied, and by better-credentialed people.** The scarcity hypothesis was not merely wrong, it was an artifact of vocabulary — `brand psychology` returns nothing; `artist branding` returns the entire field. **Chris Alba / Neighborhood Art Supply**: 71.7K subs, a named *"Art Direction Playbook"* teardown series on EDM artists (Dom Dolla 103,004 views), a new episode published the day the sweep ran, and the agency behind James Hype, SIDEPIECE and Valentino Khan. Below that a full paid floor — a £499 *"Brand World Document,"* a $149 visual-identity course, and a saturated archetype-quiz layer. The same content clears 100K+ only when it carries a client list or targets **spectators** rather than practitioners (zoeunlimited, 3.41M subs).

**3. The audience punishes exactly this.** r/musicmarketing, *"Stop charging broke indie artists for you 'strategy'"* — 103 points, top comment 21: ***"if you were so great at developing strategy… you'd have a job at a mgmt company or label."*** At 22 monthly listeners that objection is unanswerable inside an education frame. Adjacent, on importing marketing theory into music at all: *"I don't think this can be applied to music bro, unless you wanna be a commercial puppet to the masses. Art has different rules."*

**And the archetype lane specifically was folklore — recorded so it is never rebuilt.** The twelve archetypes are not Jung. Jung never enumerated twelve and held archetypes to be effectively unbounded. The chain is Jung (open-ended) → Campbell (narrative, not taxonomy) → **Pearson 1986, *The Hero Within*, six** → **Pearson 1991, *Awakening the Heroes Within*, twelve — a personal-development book** → Mark & Pearson 2001, twelve *renamed* (Orphan→Everyman, Warrior→Hero, Seeker→Explorer, Destroyer→Outlaw, Fool→Jester). The founding book's entire empirical claim — *"MVA… rose by 97% more"* — rests on **one unreplicated proprietary Young & Rubicam analysis of ~50 brands, 1993–99**, on a 10% threshold that Spangenberg's data makes look like an artefact. **No peer-reviewed validation of the framework exists.** The one real empirical test (Spangenberg 2021, UW dissertation) found the twelve *are* perceptually distinct but **the four-motivation structure fails** and 18 of 30 real brands read as multiple archetypes. The defensible weaker version — archetypes as a generative tool with no predictive claim — **is stated by practitioners only to be rejected by them** (Liddell states it best, then: *"I'd avoid it if you possibly can"*; Meyerson grants a licence, not a defence: *"just don't claim it's 'backed by science'"*). It was never available to borrow.

**What survives, and it is most of the value.**

- **"Analysis, not testimony."** Untouched and now load-bearing — criticism *is* analysis, and it is what makes the posture work without a credential.
- **The audience.** DJ-producers who do both. Unchanged across both beliefs.
- **The subject.** Reorganised, not discarded: it is now belief 2 of [[working/WOBAR_GIVEBACK_NICHE]] — ***"Nobody comes back to your project to meet you — they come back for somewhere to go"*** — with the failure modes of a place as its territory.
- **The evidence.** [[working/RESEARCH_BRAND_PSYCHOLOGY]] stands in full, including the 2026 *Tiny brands* admission, Sharp's stationarity boundary conditions, and the folklore table.
- **Brief 4 (visual identity / distinctive assets) is still worth running**, reframed. Distinctive assets are the only empirically supported mechanism for *"this compounds,"* which is the backbone of belief 2's repetition argument. **Brief 3 (brand voice) is not** — the plan itself suspected it was mostly vibes, and under a criticism frame "teaching brand voice" is precisely the dead thing.

**What died with it, explicitly, so it is not re-proposed.**

- **"Curator, not judge."** Superseded. It is right about *camps* — *"I'm an Ehrenberg-Bass guy"* recruits enemies and dates badly — and wrong about *claims*. The plan named its own failure mode as **mush**, and Nick's requirement was the opposite: *"good content ideas are ones that take a solid stance."* The operating rule is now **maximum opinion on specific claims, zero allegiance to any camp.**
- **"No teardowns yet."** Fully inverted. Readings of other people's work are now the entire format, because they are the only thing that satisfies show-don't-explain *and* never-claim-results at once.
- **The three-part series structure** (archetypes / voice / visual identity). Varying the *concept* is teaching; the surviving format varies the *subject* under a fixed lens.
- **"Digestible on social media"** as the organising constraint, and with it the unresolved design problem of whether *"digestible"* and *"the evidence is contested"* could survive in the same piece. The question dissolved rather than being answered — criticism is digestible and contested by nature.

**Two method lessons the round paid for, and they generalise.**

1. **A pre-loaded absence in a brief is as dangerous as a scraped zero in the data.** Brief 5 was written as *"Is anyone teaching brand theory with rigour…? **Almost certainly not — confirm with evidence.**"* That is the same failure class as the false *"endings are under-discussed"* finding ([[working/RESEARCH_STORYTELLING]] §9), moved up a layer into the prompt. It was inverted before running and the first target query returned seven operators. **The prompt itself can manufacture the false finding. Never write an expected conclusion into a brief.**
2. **Vocabulary mismatch manufactures false absences.** The practitioners in a field rarely use the analyst's word for it. Vary the vocabulary aggressively before reporting scarcity.

**⚠ Never done.** Briefs 3 and 4 unrun. **Short-form was never measured at all** — TikTok and Instagram were unreachable, so the entire landscape read is YouTube-only, and it remains the one gap that could overturn the null result. No scripts were written under this frame, and none should be.

---

## Growth Plan — get people listening (SoundCloud-first, labels, DJ promo) — SUPERSEDED BY A GOAL CHANGE

**Closed:** 2026-07-30 — Nick's call. Not abandoned and not completed: the goal it was built on was re-specified underneath it. The plan optimised *"people listening — online, not local,"* and Nick's own reframe the same day was **the fan is the real goal** — *"the room already exists with flow state and will continue to exist. the fan that is local comes to shows, the fan that is not streams."* Under a fan goal, "online not local" is a proxy and a local regular scores zero. The loop is retired; its unfinished execution carries forward into the **Goal Re-Specification** loop in [[working/WOBAR_ACTIVE]]. **The governing documents remain live and correct** — this closes a loop, not a plan.

**What it was:** The primary loop from 2026-07-26. A 12-month push to move Spotify monthly listeners (22) and SoundCloud followers (55) via self-release as the engine, labels and VA compilations as the amplifier, flips as the traffic, and DJ promo as the slow lever. Produced [[working/WOBAR_GROWTH_PLAN]] v1.1, [[working/RESEARCH_LABEL_LANDSCAPE]] v4.0, [[working/WOBAR_ROADMAP]] v1.0 and [[working/WOBAR_SURFACES]] v2.0 — all still governing.

**What it established that outlives it.** **The lane correction** — centre of mass is dark/wonky 140 + rap flips (~45% of Nick's 93-minute set, STVSH most-played ×4); the psy-bass comps in `WOBAR_SONIC` describe only the final 22 minutes. **The platform inversion** — the lane lives on SoundCloud (Tape B 162K · Phrva 51.9K · flozone 33.7K · STVSH 26K), most comps run SC ≥ IG, and Wobar is backwards at 400 IG / 55 SC. **Uncleared flips cannot reach DSPs** (both master and composition permission required; the compulsory licence covers covers only) and are permanently non-monetisable on SoundCloud — **flips are marketing, originals are the only listener source.** **Numbered flip series belong on the main account**, not a split one — Tape B runs *Vibe Check* and *Driptapes* with uncleared major-label flips; inside *Vibe Check Vol.3* the Mariah Carey flip pulled **867K against Tape B's own original at 216K**. **Audience is not a label gate** — Jadū Dala released Vulora at ≤2,324 IG followers and 119 monthly listeners, and Vanda at ≤1,724. **Two doors verified open and free** — Deadbeats' four-field Google Form and Jadū Dala's email, both confirmed by direct browser load. **The VA compilation economy** — ten live recurring series, most 20–29 artists per volume; a 29-slot compilation is a materially different proposition from a one-slot signing. **Two screens that did real work** — founder share of Top 10 (kills release vehicles: 7 of 11 small labels are one artist self-releasing) and set overlap (six tracks from Nick's own set are Beatport top-10 performers on target labels).

**The negative result, which is the loop's most useful output.** Searched for a top of funnel and established there is not one. With Instagram demoted and Reddit closed, **no broadcast discovery channel remains.** What exists is **pull** — flips riding source-track search demand · Beatport, where Wobar is absent entirely · YouTube search · the free and never-used Spotify editorial pitch — and **borrowed** — VA comps · reposts · DJ plays. **Every remaining route is gated by a human saying yes**, which is the taste bar nothing has tested. **Reposts are SoundCloud's real distribution mechanic and they are human, not algorithmic:** COIDO's two most recent profile items are a **Wormhole repost (3,654 plays)** and a **Rinse FM repost (1,788)** — *reposts arrive with labels*, making the label lever the access key to three of the four routes rather than a parallel option.

**The reframe that ended it.** Removing the Flow State collab from the Instagram data left no format that has ever produced a measurable result, which made the honest position sayable: **Wobar has a local presence and a skill set, not an audience.** 22 monthly listeners is the arithmetic of 11 tracks, 0 label releases, 0 demos and no Beatport presence — **a cold start, not a conversion problem.** No discovery channel converts at zero, because discovery was never the binding constraint.

**⚠ Carried forward, unfinished — the number never moved.** **0 demos sent**, across four days and five research sweeps. Phase 1 is two doors and under ten minutes: **Deadbeats** (`bit.ly/Demos4Deadbeats`, four fields) and **Jadū Dala** (`jadudala@gmail.com`, private links). Also unstarted: the ten VA submission routes (**zero checked**, Subsidia and MONTA first) · **Beatport distribution** (absent entirely — a distribution setting, not copy) · the **Spotify editorial pitch** (free, one per release, unused) · the **repost-outreach lever** (released tracks and flips only — a repost publishes, and published kills the unreleased-*and-unpublished* label door) · the **demo submission text**, which has no owner and blocks Phase 1 · the EPK, which is written in COPY but exists as no document · naming the imprint · the first-party SoundCloud pass.

**The failure mode it documented about itself:** *"research feels like progress and is not."* Five sweeps, three vault rewrites and one browser pass while the only number that mattered stayed at zero. Six of the landscape doc's own calls needed correcting within two days, and it was never adversarially reviewed — two attempts died on an exhausted web-search quota.

---

## Peer Layer — Instagram/TikTok as a producer-and-DJ surface — LOCKED, THEN RETIRED AS A LOOP

**Closed:** 2026-07-30 — same day it opened. Nick's call: the strategy is settled and the doc is the deliverable, so the loop has nothing left to hold. [[working/WOBAR_SOCIAL_PLAN]] v1.0 remains **governing for Instagram and TikTok** — closing the loop retires the tracking, not the policy.

**What it was:** A one-session loop that ran from *"we have established that ig and tiktok arent good for streams — lets discuss what they could be good for"* to a locked position, through several rounds of adversarial pressure Nick asked for directly.

**The decision:** **Instagram and TikTok are a peer-facing surface. The audience is producers and DJs, not fans. The output is credibility and conversations — never followers, reach or streams.** Target tier is **one rung up (2K–20K)**: they still answer DMs, their audience is 10–50× Wobar's, and **Flow State only has value to people at or slightly above this stage**, which is the decisive argument. Three buckets — **music** (proof; capture-gated, and a legibility problem not a brand problem), **memes for producers** (the only plausible reach mechanism), **give-back** (split: broadcast deferred, **1:1 starts now**). The funnel runs memes → engagement → **triage** → proof → **outbound warm DM** → **SoundCloud, not a smart link**, and its first leak is *nobody reads who engaged.*

**The correction that reset the session.** The vault's only evidence that *"distribution is not the constraint"* — a post at **11,463 views / 316 sends, 2.8% sends-per-reach** — **was a collaboration with Flow State, whose account always does those numbers.** The reach was borrowed and Wobar's account never demonstrated distribution. [[working/RESEARCH_IG_MECHANICS]] §1 and §3.3 are void; organic median is **~205 views** (visualizers 133–314). Same error class as the six failed-lookups-treated-as-findings logged 2026-07-27: **a borrowed number read as a first-party result.** The reframe that survives: **the only time Wobar content ever reached anyone, another account carried it** — the same shape as reposts, VA comps and DJ plays.

**Rejected along the way, with reasons.** *Growing Instagram as social proof* — peers run SC ≥ IG at 1.3–2.4× and Wobar is inverted at 400/55, so an IG-heavy profile reads *content account* to the exact people being targeted. *Focusing on full visualizers* — not the bottleneck; artwork + Spotify Canvas is the better visual spend and a release must never wait on a TouchDesigner build. *DMing all 400 followers for feedback* — *"ask artists their opinion"* recruits producers, the named IG failure mode; 400 link-DMs risks a spam restriction on the one function Instagram is for; and followers are polite, so the feedback would be manufactured noise.

**Four holes left unresolved** (preserved in SOCIAL_PLAN §7): the accepted chain is **six links where the just-rejected one was three**; **Vulora was signed at 16 posts**, so the peer layer may be decoration on a taste-gate; "cheap exhaust" is probably false once content is good enough to earn respect; and TouchDesigner-as-topic recruits visual artists who don't play tracks — mitigated by framing TD as *the music's output*, never as a subject. Held **on cost with a fat tail, not on proof.** The bounded test that would settle it: **5 producer-facing posts, 3 hours total, scored only on unprompted replies from lane accounts** — run alongside the demos, never instead.

**External input:** Joe Rath / CUTDWN, *The Independent Artist Playbook* — source of the three-bucket model (performance / music / feedback-give-back). **Its most useful page is the cautionary one:** the 20M-view breakout was non-music, and *"my music posts after it pretty much flopped… they saw me as a content creator."* Transferable: release on a clock not a feeling (≤6 weeks), *"a small scene where you're known beats a big scene where you're a stranger,"* support given months before it's needed, and the EPK checklist. Not transferable: 450 posts/year (Of The Trees runs **25 posts / 160K at 37–66% views-per-follower** against Shlump's **1,658 / 6–13%**) and face-forward "who am I" vlogs. *(⚠ Amended 2026-08-04: that last exclusion was originally justified by the facelessness, which is now lifted — [[reference/WOBAR_WORLD]] §4. **It stands anyway, on the other reason:** a "who am I" vlog is a credential-based give-back and Wobar has no result to teach from. Do not re-propose it citing the lifted rule.)*

**Best idea generated, and unbuilt:** **make a visualizer for a rung-up artist's track and send it free** — competence proof, rolodex and borrowed reach in one object, in a skill nobody in dark-140 has. Build one reusable rig and swap the audio, which is what makes the TouchDesigner work compound. **It also supplies wobar.music the acquisition path it has never had** — a stranger arrives for the .tox and is standing at depth 3.

**Unstarted at close:** the 5-post test · three pinned proof posts · the weekly triage habit · the first 1:1 give-back · the ~240 names in [[working/IG_COMP_SAMPLE_FRAME]], built as a research sample and never used as the targeting list it is · set capture, which gates bucket 1 entirely · the peer-tier comp set (1K–20K), which has never been built.

---

## Reddit — community channel into SoundCloud — RETIRED, JUDGED LOW-YIELD

**Closed:** 2026-07-28 — Nick's call, same day it opened: *"you can close the reddit loop. i dont think it will amount to much."* Retired on expected yield, not on evidence of failure — nothing was ever posted, so the channel was never tested. The research that produced it is preserved and the 16 joined subs cost nothing to keep.

**What it was:** Opened during a funnel review in which Nick moved off Instagram/TikTok — *"I am done taking a gamble on socials being the main driver of this funnel"* — toward SoundCloud, direct artist outreach, and Reddit. The Reddit thesis was **community involvement over algorithms: win one fan at a time in rooms where listeners already look for music.** Locked inputs: Wobar-branded account, currency = music feedback + production/sound-design help, win metric = **SoundCloud followers (baseline 55)**, Nick's own voice rather than the world-doc register, starting cold, time not a constraint.

**The finding that survives it — the rule regimes are inverted.** Reddit music subs split into two opposite regimes, and the split defeats the obvious strategy. **Feedback subs ban SoundCloud links outright:** r/edmproduction's daily thread reads verbatim *"no links to Spotify, Bandcamp, SoundCloud profiles, or any other streaming/distribution platforms"*, WIP-only and unlisted-only, with automod deleting any comment that doesn't link the feedback you gave; r/trapproduction Rule 1 names SoundCloud specifically; r/WeAreTheMusicMakers (3.8M) headlines with *NO POSTING MUSIC — NO PROMOTION OR FEEDBACK*. **The subs that allow links don't run on feedback at all:** r/dubstep Rule 5 permits self-promo at ~1/day for complete tracks, r/riddim has no self-promo rule whatsoever, r/futuregarage allows one per seven days. → *"give great feedback, get link clicks"* cannot run as a single loop. Any future attempt at this channel has to treat the link lane and the name lane as two separate jobs.

**The second finding — where the listeners actually are.** Genre and music-posting subs run **0–2 median comments** (r/EDM **0** at >100 posts/week, r/riddim **0** at 80/week, r/trap **0**), while festival and artist-fan subs run **6–16** (r/RiotFest 16 · r/ElectricForest 15 · r/LostLandsMusicFest 14 · r/hulaween 14 · r/BassCoast 14). Music subs are drop boxes; festival subs are conversations. Nick's reframe — *"the fans live in the artist and festival subreddits more than the other ones"* — was the correct read and had been treated as a curiosity rather than a finding. **Caveat preserved:** the median was measured on each sub's newest 25 posts, which penalises high-volume subs whose recent posts haven't accrued comments; the gap is real but partly an artifact, and the age-controlled re-sample was never run.

**Preserved artifacts:** [[working/WOBAR_REDDIT_PLAN]] v1.0 — strategy, verbatim rule text for 8 subs, cadence, phases, week-14 kill criteria. [[working/RESEARCH_REDDIT_SUBS]] v2.0 — 179 subs from three independent sweeps (genre vocabulary · **empirical artist-location**, i.e. post-searching 24 lane artists and tallying which subs their posts live in · artist+festival), 150 activity-measured for posts/week, median comments and days-since-last-post. Both remain accurate as of 2026-07-28 and would need only an activity refresh to reuse.

**Notable data that outlives the loop:** **r/SpaceBass** — 36,414 members, hit by **16 of 24** lane artists (second only to r/dubstep's 19), self-described *"Genre Defying Bass. Share weird bass music, production techniques"* — the closest description of Wobar's centre of mass found anywhere, and missed by every prior research pass. **57 subs verified dead** at zero posts/week, including r/bassmusicproduction (3,207 members, last post **1,073 days** prior) and r/futuregarage (17 days), both of which had looked healthy on member count alone. **Reddit blocks the JSON API at network level** (403 to curl, 429 in-browser after ~60 calls) — all data came from rendered page loads and in-page fetches; budget for it on any re-run.

**Method lesson transferred:** the session's own shortlist was cut from 179 subs to 4 using **artist-hit count — a size-biased metric that structurally cannot score small on-lane subs**, since the underlying search was relevance-sorted and capped at 100 results. Nick caught it (*"what disqualified everything else?"*); nothing had, and four unstated judgment filters were doing the work. Recorded in the `feedback-research-drift` memory as a third instance of the same shape.

**What was never done:** nothing was posted, the Reddit profile was never set up, no rules were pulled for the fan subs, and the top-post content-pattern analysis across the 16 joined subs was **blocked by a Chrome extension disconnect** and never ran. **u/WobarMusic remains 0 days old with 1 karma** — the plan's original "aged account" premise was wrong and was corrected before close.

**Joined and kept, at zero cost:** r/dubstep · r/SpaceBass · r/realdubstep · r/EDM · r/bassmusic · r/edmproduction · r/DubstepProduction · r/DubstepFeedback · r/aves · r/kandi · r/Shambhala · r/electricdaisycarnival · r/DenverEDM · r/ZedsDeadFam · r/Subtronics · r/ofthetrees.

---

## Denver Scene Entry — PAUSED

**Closed:** 2026-07-27 — Nick's call: park it. The loop was opened to serve a local/room goal; the 12-month goal is **people listening, online**. Two of its three founding pillars also failed verification this session, so it is being parked on both grounds — strategy and evidence. Not dead: resume if the goal changes back toward the room.

**What it was:** Opened 2026-06-18 off [[working/WOBAR_PLACEMENT_PLAN]], on the back of deep research (run `wf_2808965e`) that identified Denver as the global bass epicentre and **sub.mission as the scene heart**. The thesis was a convergence: **Memory Palace** (Of The Trees) and **Local Void** (INZO) are Denver labels run by two of Wobar's three core sonic comps, so the promoter/scene lever *was* the label lever — scene presence, not demo emails, was the real A&R path in. It was rated the highest-leverage lever in the whole Placement Plan and the one part that could not be shortcut with more tracks. Wobar is SLC-based; the open question was how an out-of-town artist enters the Denver corridor.

**Why the premise failed (2026-07-27, browser-verified):**
1. **`SubCarbon` is not Denver — it is Belgian**, founded by **Ganja White Night**, submissions at `submissions@subcarbon.be`. The "sub.mission = scene heart → SubCarbon = its label → doubly strategic" chain was a naming collision. The `.be` TLD had been sitting in the vault, unexamined, the whole time.
2. **Memory Palace's door is closed** — their contact page reads *"(we are not currently accepting demos at this time)."* It is also **psy-lane**, i.e. Wobar's outro register (24% of the set), not his centre of mass.
3. **Local Void survives as a genuine Denver label** but is likewise psy-lane (INZO's, founded March 2025). Its one real lane connection is **OkayJake** on the roster.

**What was undermined vs what still stands:** The lane correction of 2026-07-26 had already moved Wobar's centre of mass to **dark/wonky 140 + rap flips (~45% of runtime)**, which meant the two Denver labels this loop was built around were aimed at the wrong register before any of the above was discovered. What still stands, unrefuted: Denver is a real bass epicentre, and **scene presence remains the only route into relationship-gated labels** — that mechanism is intact, it just no longer points at these targets.

**What survives it:** The relationship-gated-label insight transfers directly to **Wormhole Music Group** — Oakland, not Denver, submissions closed, but its **entire Beatport Top 10 is artists Nick already plays** (Daggz ×3, dêtre, Chmura, Comisar) and its contact page publishes two named principals (`secretrecipe@`, `kim@wormholemusicgroup.com`). That is the same relationship-shaped door this loop existed to work, pointed at a label that actually matches the lane. Carried into the Growth Plan loop's NEXT list, item 6. The SubCarbon and Memory Palace corrections are recorded in [[working/RESEARCH_LABEL_LANDSCAPE]] §3 and amended into [[working/WOBAR_PLACEMENT_PLAN]] v1.3.

---

## WOBAR Visual Identity — corridor spine RETIRED → vector-void ADOPTED (whole-brand)

**Closed:** 2026-07-21 — Nick's call: the visual-identity *decision* is done; the wireframe-void world is locked as THE identity (`WOBAR_VISUAL_RESET.md` v1.0). Future builds are tracked as their own build loops, not under an identity loop. This entry absorbs three former ACTIVE loops — the corridor-spine "Visual Design System Reset," the "Corridor Build" POP-3D execution track, and the "Vector-Void" adoption loop.

**What it was:** A months-long arc to replace a visual system that read "competent but generic." The diagnosis (v0.2, 2026-07-14): the gap was never craft or palette — the vault held a world in words with zero pixels it committed to. The first replacement was **the corridor spine**: the visualizer as a *rendering of a concept* — the corridor is the *artifact* of 3D perception failing to render a higher dimension (Nick: *"my limited understanding of higher dimensions trying to resolve it"*), from which **non-arrival is structural**, **the drop is maximum failure not arrival**, **stable→collapse→snap-back**, and the **superposition mechanic** (N copies of one corridor, no SDF booleans, weights equalizing — proven in `prototypes/corridor/corridor_v5_superposition.html`) all followed. Execution then forked from raymarched-glslTOP to **POP-native lit 3D** (the "Corridor Build" loop): Phase 0 verified the full M1-Metal feature matrix (soft2d shadows, phongMAT/pbrMAT, Depth TOP, IBL, Bloom — promoted to `TD_APPLE_SILICON.md §11`), Phase 1 built a `tubePOP` corridor skeleton in `NewProject_v1.toe` that read but landed **SOFT**.

**Why the corridor was retired (2026-07-21, Nick):** you can't render the void — the void is empty (WORLD §2); non-resolving impossible geometry is unbuildable and unwatchable; concept-first was heavy and kept producing v0s. **Rulings:** drop the corridor mechanism entirely (non-arrival, drop-as-failure, collapse loop, superposition, never-resolve law, tesseract ban — all retired); resolving/arrival now permitted.

**What replaced it — vector-void, the wireframe-void world:** not a rendering of a concept but *a world with its own physics* — **low-poly wireframe forms in true black, muted-psychedelic, naturally empty, one contrasting focal element** = the mirror-object, at any depth up to and including the center. The medium literally *is* the belief: wireframe (edges/no surface) = facelessness + Axis-1 "uncollapsed"; low-poly = blueprint = the source (Axis 2); black = the Chamber; muted-not-vivid = NO ESCAPE; simplicity = the tightrope. Whole-brand, all five acts (act = element behavior + palette temp + layer mix). First build shipped: `kekkai_low_poly.toe` (Act 2).

**Load-bearing side-decision — WORLD §8 amended:** struck "never reveal the Mirror as a literal object"; the center **may be SHOWN, never EXPLAINED** — wide (any surface), register-gated (abstract/figurative only, never plain doctrine, never instruction). This is what let the focal element *be* the center.

**What survives it:** `WOBAR_VISUAL_RESET.md` v1.0 (governing) + `WOBAR_GRAMMAR.md` (the shared root it derives from). **G2 (the mark)** CLOSED — line-based, sits at the center. **C1 (OBSCURA)** CLOSED — its reflection-geometry is vector-void's cousin. The retired corridor doctrine lives in git (`git show 1b7afaa:working/WOBAR_VISUAL_RESET.md`); the corridor sketches, `tunnel_oxidized`, and `corridor_v1` stay on disk as rig-building history. The verified M1-Metal matrix (`TD_APPLE_SILICON.md §11`) is valid TD technique regardless of the art direction that spawned it.

---

## Copy + Cross-Modal Grammar Reset — doctrine SHIPPED

**Closed:** 2026-07-21 — Nick's call: the doctrine is done. The cross-modal grammar + COPY v2.0 are written and the voice stack is locked. Remaining work is *transmission* (first Passage, first glimpses, bio swap, growing the daemon/wander banks) and proceeds untracked or under existing build/release loops — no dedicated loop opened.

**What it was:** The copy review that became a whole-world unification. Diagnosis: COPY (v1.1) and SONIC (v1.1) both predated the cosmology (dated 2026-06-10, parented to BRAND/FRAMEWORK not WORLD) — same stale-parent problem the visual system had. The deeper issue Nick named: *"all the pieces should work together — that's the big disjoint,"* i.e. visual/copy/sound each derived from WORLD independently, never from each other.

**What was built:** **`WOBAR_GRAMMAR.md` v1.0** — the shared root: **Law 0 (ground it, let depth emerge, NEVER reach** — every cheese-vector is a form of reaching: clever/vivid/woo/maximalist/mystique/meaning-wink; clarified *never reach ≠ never peak*, earned Act-4 catharsis allowed) + the **six-law × three-surface table** (Law 6 three-versions engine runs audio+visual only, forcing it on copy was rejected) + the **mirror principle** (dual-valid, "mirrors all the way in," the tightrope is the *engine* of dual-validity not a restriction) + the **utility-floor exemption** + the **§8 register-gate**. **`WOBAR_COPY.md` → v2.0:** two axes — **register** (the 4-voice stack) × **act** (emotional weather, per EMOTIONAL_REGISTER). The stack, all calibrated with real signal: **LIGHT** (seen-world; temps A scene-casual + B sensory chosen, C eerie & D meaning-wink rejected as "reaching"; plain-not-clever, depth emerges), **DAEMON** (a *process*; lowercase/terse/terminal-native + Socratic deflection + dry deadpan; deflect-grounded-in-process-metaphor-deadpan; the anti-guru guardrail as a character; authored deflection bank, AI routes never free-writes — lowercase + wit level approved by Nick), **JOURNAL/glimpses** (Nick honest, mirror-not-spotlight), **SOURCE** — split into **two modes**: *Passage* (narrative void poems, inhabit-a-natural-form, first-person, calibrated off Nick's 3 real tree poems — **Nick-authored, never generated for him**) and *Wander* (philosophical belief-mirrors / calling cards, second-person, model = poem 1 "blind" — generatable brand copy). Plus register-scoped anti-vocab (source register has figurative license — Nick's poem uses "past life"), the 4th **Mirror Test**, EPK-vs-world-facing bio split. **SONIC re-parented** v1.2. **VISUAL_RESET** given the grammar pointer.

**Deliverables produced:** a starter **daemon deflection bank** (in COPY) and a **30-fragment wander pool** (belief-mirrors covering the whole belief system, handed to the terminal build). A separate Claude Code session builds the daemon — pointed at `WEB_HOME_SPEC §daemon`, `COPY §daemon + §wander`, `GRAMMAR Law 0`, `WORLD §8/§6.4/§9`.

**Key learnings / kills:** the **"reach vs emerge"** keystone (Law 0) emerged from Nick's A/B-vs-C/D caption choices and unifies every modality. The **three-version engine does NOT run in copy** (tested, rejected). The **Passage/Wander confusion is a named trap** — wander fragments were first written in Passage voice and came out as narrative nature poems (wrong); the fix is documented in COPY's DEEP register. **Six holes Nick surfaced were all fixed into the docs** before writing: act-axis, utility-floor, bio-split, anti-vocab register-scoping, Law-0-vs-catharsis, daemon-lines-are-authored-copy.

**What survives it:** `WOBAR_GRAMMAR.md`, `WOBAR_COPY.md` v2.0, `WOBAR_SONIC.md` v1.2 (all live/governing). Memories: `project_wobar_grammar_voicestack`, `reference_wobar_center_may_be_shown`. The transmission ship-debt (first Passage, glimpses, bio swap) is real and unclosed — flagged in the brand take, now owned by whoever picks up the release/terminal work.

---

## Walls Are Thin Review — QUIET RETIREMENT

**Closed:** 2026-06-10 — Nick's call: option (c), quiet retirement.

**What it was:** The "process visible" content bucket (talking to camera, voice memo, journal, quote carousel formats). Decoupled from the release packet 5/6 when the v2 packet went Mirror-only — the bucket was a 4-asset-per-release tax that wasn't earning its place; Phase 1 capture was inconsistent and the locked formats didn't ring true. Removed from WOBAR_CONTENT.md in the v2.0 rewrite, leaving it homeless: not in brand docs, not in release production.

**Decision basis:** Decision waited on Transmission test data + BTS triggers firing on Mirror clips. As of 6/10: Mirror posts going out, no trigger has cleared 1.5× baseline, no Transmission signal worth keeping the loop open for. Rather than wait indefinitely, retired.

**What survives it:** The BTS-trigger pattern (Mirror clip clears 1.5× baseline → 1 BTS clip from TD network with song playing, 24–48h after, cap 3/release) stays as the Mirror companion in the release packet — it handles "process visible" without forcing performance. It is a release-packet mechanism, not a Walls bucket. If a Walls-like impulse returns, it starts as a new format test in working docs, not a revival of this bucket.

---

## Glass Orb (magnetize) — Act 2 / DESCENSION visualizer, SHIPPED

**Closed:** 2026-06-09 — finished, brand-checked Act 2, recorded (`mjpa` .mov master → HandBrake), checkpointed `magnetize_v006.tox`.

**What it is:** Three nested translucent-glass shells of magnetized facets, camera at center. Each shell tumbles on a Lissajous integral of its own audio band (bass→outer / mid→middle / high→inner), with a drop-gated feedback "melt" and a cool-band hue-cycling environment — the nested depth reads as a frequency tunnel. Network `magnetize` (`/example`). Full node chain + taste decisions in `reference_networks/README` (Glass Orb entry); v001–v006 in the network CHANGE_LOG.

**Arc:** murmuration rabbit-hole → strip to legible base → reflective mirror-orb → translucent frosted glass → 3 nested shells → audio-reactive tumble → drop-melt → cool-color rework. A beat-driven downbeat layer was added then killed (made it worse — stop signal); DOF was attempted then abandoned (transparent glass writes no clean depth).

**Key learnings (logged to TD brain):** audio-reactive ROTATION must be integrated (`speedCHOP`), not multiplied; animated env IBL needs prefilter `off` + downsample (142 ms→~0); `math.sin()` not bare `sin` (recurred 2026-05-04 → **promoted rule**); non-commercial TD has no h264 (`mjpa` .mov + `pcm16`). Brand: audio-reactivity is the Act-2 "breathe with sound" element; **depth = spectrum** mapping; cool-hue + desaturation as an on-brand *starting point* (not a hard rule).

---

## mercury_womb v001 — Act 4 Phase 1 visualizer for Down Bad remix (PAUSED, not shipped)

**Closed:** 2026-05-23 — paused / abandoned mid-build. Nick pivoted to a different direction for the Down Bad remix visual (the music-video stacked-cell composite `down_bad_3stack`). The mercury_womb concept is preserved for potential resumption later.

**Context:**
Planned as an "inside a mercury womb" world-building visualizer — single sustained slow forward camera through a long Z-aligned mercury cylindrical chamber, walls breathing with the 808s. Inside-POV camera architecture borrowed from `magnet_chamber v002`; PBR reflective MAT + HDRI environment from `attractor_chamber v002`; HDR bloom + cinematic level grade from `iris_2`.

**Build progress:**
Reached 12 moves before pause. Built: `tube_sop` (poly tube, orient=z, height 30, rad 1.5, 240×120 tessellation), `noise_walls` (Noise SOP, sparse type, low-amp organic displacement), `geo_walls` (Geometry COMP wrapping the SOP chain with `mat_mercury` PBR — black mauve-tinted metallic, low roughness, iridescent mauve rim light), `cam_inside` (positioned inside the tube at tz=12, fov 60), `light_key` (point), `light_fill` (distant directional fill from far end), `render_main` (720×1280 portrait, AA8), `env_light` (environmentlightCOMP) + `ramp_env` (vertical mauve gradient as HDR equirect env texture) + `comp_env` (additive layer of `noise_env` for visible surface variation), liquid BREATH (LFO on tube rad) + FLOW (animated noise_walls Z-translate). Mercury character was reading deep mauve gradient with visible surface curvature.

**Why paused (last session 2026-05-21 → close 2026-05-23):**
Session ended in a hung TD — after pushing `mat_mercury.metallic=0.9` + cranking `rimlight0strength=2.5` + widening rim, TD's PBR shader recompile + env_light IBL regen + render TOP load choked the main thread. TD became unreachable for MCP calls. Nick reset (restarted TD) and chose to switch direction entirely to a music-video composite approach for the Down Bad remix.

**Preserved artifacts (for potential resumption):**
- `~/.claude/plans/i-made-a-remix-wondrous-pearl.md` — full plan file with creative direction, architecture, audio reactivity mapping, brand check, open decisions
- `touchdesigner/networks/mercury_womb/` — workspace folder with CHANGE_LOG.md and 12 move JSONs in moves/
- Network state was never .tox/.toe checkpointed — would need to be rebuilt from moves if resumed, OR rebuilt from scratch using the plan as a guide. The plan is the higher-value artifact.

**Notable learnings transferred:**
- 12 TD gotchas added to `TD_CLAUDE_DEBUG_LOG.md` during this build (envlightCOMP doesn't exist in TD 2025 — use `environmentlightCOMP`; renderTOP isOP pars use sibling-bare-name not `./name`; SOP render flags can reset mysteriously across moves inside a geo COMP; env_light auto-prefilter recomputes IBL each frame for animated noise = killer FPS load; etc.)
- The `chamber` naming + inside-POV camera pattern is now well-validated (3 chambers shipped: attractor_chamber, magnet_chamber, mycelium_chamber — mercury_womb would have been the 4th)
- Mercury rendering specifically: full-metallic + low-roughness surface needs env map WITH VISIBLE FEATURES for surface curvature to read in reflection (uniform gradient env = uniform mauve regardless of bumps)

---

## Act 2 Visual — tunnel export

**Closed:** 2026-05-06 — closed.

**Context:**
Act 2 DESCENSION tunnel network (`touchdesigner/networks/act2_tunnel/`). Visual signed off on 2026-04-14 after long audio-reactivity tuning session — Intensity parameter on ctrl_master is the manual energy ceiling; breakdown goes near-still, drop comes alive. base_audio built from scratch (4-band audiofilterCHOP pipeline, energy envelope, kick branch). Kick mapping (zoom snap, shockwave, contrast flash) explored and removed — energy-driven Intensity was the keeper.

**Render workflow (for when this network is selected for a release):**
1. Convert `mur v1.mp3` → WAV (or use the WAV directly if available)
2. Set `audio_in.par.file` to the WAV; `playmode='locked'`
3. Set timeline end frame to match WAV duration (track length × 60fps)
4. `record_out` (moviefileoutTOP) — h264 yuv420 mp4, audiochop = audio_in (44100Hz)
5. Render with Realtime OFF (TD non-realtime export mode)

**Resolution:**
Loop closed. Render is per-release, not per-build — the network is shipping-ready and will be exported on the song timeline when needed for the release schedule. Same workflow now applies to all signed-off visualizers (`iris_2`, `eyes_cut_deeper`, `act2_tunnel`, etc.) — the render is a per-release operation, not a per-build close-out.

---

## Brand docs catch-up — chromatic aberration and nostalgic register

**Closed:** 2026-05-06 — done.

**Context:**
`WOBAR_TD_AGENT_RULES.md` Materials section listed "holographic-foil rainbow shifts" as off-brand without distinguishing rave-bright RGB rainbow from subtle nostalgic / VHS / analog CA. The latter is very on-brand for "70s psychedelic art aged 50 years" and was already in heavy use in the Eyes Cut Deeper grid (TR cell static CA) and magnet_chamber v002 (manual CA via 3 levelTOPs + 2 transformTOPs).

**Resolution:**
- `WOBAR_TD_AGENT_RULES.md` Materials section: added CA to the Permitted list with explicit framing as "nostalgic / VHS / analog signal distortion — not as rainbow effect." Added a sub-section "Chromatic aberration — nostalgic register, not act-locked" explaining the on-brand vs off-brand difference (muted + small offset = analog/nostalgic; saturated + large offset = rainbow/rave), the 7-op recipe, and tuning guidelines for staying in the nostalgic register. Cross-referenced eyes_cut_deeper TR cell as the canonical example.
- `WOBAR_TD_REFERENCE.md §3` (Visual Primitives Vocabulary): added new CHROMATIC ABERRATION primitive with the full chain (Source → 3 levelTOPs → 2 transformTOPs → 2 add composites), parameter ranges that keep it muted (1–3 px / 0.005–0.015 fraction), audio binding suggestion (transient/kick), and canonical example pointer.

CA is now formally part of the WOBAR vocabulary as a non-act-specific primitive.

---

## Brand docs catch-up — palette section in WOBAR_BRAND.md

**Closed:** 2026-05-06 — done.

**Context:**
The 2026-04-30 visual identity refresh expanded the palette to the full desaturated psychedelic range (mauves, magentas, slates, oxidized organics, warm desaturateds, mirror metallics, bone/ash highlights — all first-class) and updated `WOBAR_TD_AGENT_RULES.md`, `WOBAR_TD_REFERENCE.md`, `WOBAR_GLSL_PATTERNS.md`. Nick deferred updating `WOBAR_BRAND.md` at the time, leaving the LOCKED old framework in place: "Black 80% backgrounds, Deep Purple 60%, secondary 30%, accent 10% rare, full palette only at Act 4 peaks." That conflicted with the refreshed identity and created ambiguity when benchmarking visuals against the brand doc.

**Resolution:**
Rewrote the `WOBAR_BRAND.md` Color Palette section to align with the desaturated-psychedelic system in `WOBAR_TD_REFERENCE.md §4`:
- Foundation called out (Black, Off-black with purple bias #0E0813, Charcoal mauve)
- Purple spine identified (deep purple range + Wobar purple #6B2E87)
- "Everything else — first-class, no tier hierarchy" with full vocabulary listed (mauves, magentas, cools, oxidized organics, warm desaturateds, mirror metallics, pale/bone highlights)
- Usage principles: "muted = 30–40% desat from neon, never pure neon/glowstick/candy/safety colors, psychedelic ceremony not rave"
- "No required-or-forbidden constraints per act" — affinities suggest direction, don't gate
- Render-in-palette via Lookup TOP + Ramp documented as canonical TD pipeline (cross-reference to `WOBAR_TD_REFERENCE.md §4`)
- Percentage-tier framework (80/60/30/10) explicitly marked as deprecated as of 2026-04-30 refresh

Brand doc + TD docs are now consistent with each other.

---

## iris_2 — single-eye visualizer for Eyes Cut Deeper (cusp 4→5)

**Closed:** 2026-05-06 — shipped. Full-song video rendered.

**Context:**
Third visual approach for the Subtronics "Eyes Cut Deeper" remix (cusp 4→5 — "heavy and beautiful, hard-won softness, heart-space opening"). The first attempt (iris portal, twisted-torus geometry, 2026-05-04) closed unfinished — chromakey blink masking failed. The second (4-cell grid, 2026-05-05) shipped as a separate-and-distinct take. This third pass started from a Midjourney-generated photoreal iris source (1024×1024 square) and built a complete WOBAR-palette psychedelic eye in TouchDesigner — single rotating eye composition, audio-reactive, HDR cinematic post-processing. Network at `touchdesigner/networks/iris_2/iris.toe`.

**Composition arc (4 iterations):**
Vertical mirror with hardcut → asymmetric mirror → independent counter-rotating halves with 15° tilted cut → **single rotating eye with circular vignette + black pupil overlay anchor (kept).** Mirror experiments rejected as "too many fragmentation signals competing — broken, not intentionally fractured." Single-eye composition reads cleanly as one coherent gaze; the drawn black pupil overlay AT canvas center provides the gravity anchor that makes it read as an eye regardless of what the palette cycle does.

**Final architecture (left-to-right):**
```
[1024×1024 iris source]
  → xform_iris_center (Sourcex/Sourcey re-centers natural pupil to canvas center)
  → disp_breath ← noise_breath (audio-driven simplex3d displacement, fibers wave at drops)
  → xform_top_rot (rotation around center, scale 1.42x for full-canvas coverage at any angle, clockwise via integrator negation)
  → lookup_color ← xform_palette_phase ← chop_color_phase (speedCHOP integrator)
  → xform_aspect (1024² → 720×1280 portrait via outputaspect='resolution' + sx=1.78 to preserve circular pupil)
  → hsv_mute (saturationmult=0.78 — WOBAR muted register)
  → comp_feedback (over blend, swaporder=True for translucent ghost trails) ← feedback_decay (RGB+alpha decay)
  → comp_vignette ← vignette_ramp (circular, fitaspect='fitvert' for true circle on portrait)
  → comp_pupil_overlay ← disp_pupil_edge ← circle_pupil + noise_pupil_edge
  → level_post (crushed blacks inlow=0.06, roll highlights inhigh=0.95, contrast=1.18, gamma=0.92 cinematic S-curve)
  → bloom_post (HDR — output='inputplusbloom', threshold=0.4, intensity=1.1, maxbloomradius=0.22)
  → null_mirror_out → record_out (h264 yuv420 mp4, audio = audio_master/audio_in @ 44100Hz)
```

**Audio reactivity (after recording-driven analysis):**
Recorded full song through `audio_master`, computed per-channel statistics from rec_audio's 16500 samples × 8 channels (min/p10/p25/p50/p75/p90/p95/p99/max/mean). Built per-channel CHOP normalization layer (floors subtract + scales multiply + clamp 0-1) so every channel uses 0-1 fully based on observed p99 — critical because raw bands have wildly different ranges (sub_bass overshoots 1.5, mid/high are squished to 0-0.3). Final mappings:
- **Rotation** ← `bass^Rotcurve` (sustained body) + `transient^Rotcurve` (per-kick snap)
- **Color cycle** ← `energy^Colorcurve` (~20× dynamic range — slow on breaks at 1 cycle/14s, fast on drops at 1 cycle/0.5s, with energy's 5-second slow-release lag matching cusp 4→5's emotional decay)
- **Breath amp** ← `bass^Breathcurve` (iris fibers wave harder during drops)
- **Pupil edge displacement** ← `energy^3` (organic perturbed amoeba-edge during drops, clean circle during breaks via cubic gating)

**Pupil keyframed not audio-reactive** per Nick's call: table-driven keyframe system (`anim_pupil_keys` tableDAT with time/radius/curve columns + `pupil_kfm` textDAT module with linear/smooth/ease-in/ease-out interpolation). Sine-wave pupil breath stays through all transitions. **Pin-point pupil at drops** chosen over dilation — counter-intuitive vs typical EDM but reveals MORE iris during peak chaos; pre-drop dilation amplifies the snap.

**Resolution:**
Full-song MP4 rendered. Brand check landed at 8/10 cusp 4→5 — strong on heavy (black pupil, crushed darks, deep palette) + beautiful (HDR bloom, luminous fibers); minor drift on color cycle weighting (passes through all WOBAR colors equally, could re-weight to dwell in heavy register), peak rotation borderline Act 4 manic.

**Durable learnings (16 new TD gotchas to correction tracker, 5 promoted):**
- `mathCHOP.chopop` (inter-CHOP) vs `chanop` (intra-CHOP) silent failure (PROMOTED)
- Cross-COMP CHOP wiring fails silently / use selectCHOP bridge (PROMOTED)
- `null_audio` 60Hz timeslice analysis blocks `moviefileoutTOP` audio export (PROMOTED — must use raw `audio_master/audio_in` at 44100Hz)
- `td_execute_python` exec-environment scoping fails for list comps + gen exprs + nested function defs equally (PROMOTED)
- TD non-realtime export mode auto-engages during recording, audio playback clicks are normal (PROMOTED)
- TableDAT cell backticks don't auto-evaluate — use parameterexecuteDAT to update cells when params change
- `circleTOP.par.bgalpha` (not `bgcolora`) for surround transparency
- `audiofileinCHOP.par.indexunit` defaults to `'seconds'` — `par.index.eval()` returns seconds directly
- `rampTOP.par.fitaspect='fitvert'` for true-circular vignette on portrait canvas

**6 new reusable patterns documented in TD_BUILD_LOG (Visual Primitives Vocabulary candidates):**
- HDR cinematic eye chain (crushed-blacks levelTOP → bloomTOP `inputplusbloom`)
- Phase-animated palette cycle (palette_ramp → xform_palette_phase tx=integrator%1.0 → lookupTOP)
- Per-channel CHOP normalization layer (floors + scales constants + chopop sub/mul + limitCHOP)
- Table-driven keyframe choreography (tableDAT + textDAT module with curve interpolation, no animationCOMP needed)
- Single-eye-with-pupil-overlay composition (drawn pupil at canvas center as gravity anchor, locks eye reading regardless of palette phase)
- Curve-gated displacement (`disp.weight = base + gain × signal^N` for "off in breaks, on in drops")

---

## Eyes Cut Deeper — 4-cell grid music video + album cover

**Closed:** 2026-05-05 — shipped. Full-song video rendered, album snapshot saved.

**Context:**
4-cell macro-eye grid composite for the Subtronics "Eyes Cut Deeper" remix (Act 4/5 cusp register). Built after the iris-portal approach for the same song was abandoned (couldn't solve blink masking). The grid sidesteps that problem entirely — each of 4 macro-eye source videos gets a distinct effect treatment + WOBAR palette grade, composited into a 2×2 layout. Network: `touchdesigner/networks/eyes_cut_deeper/eyes_cut_deeper.8.toe`.

**Per-cell architecture:**
- **TL — Kaleidoscope mandala** (4-fold radial: bilateral × rotations 0/90/180/270, max-blended). Driven by broadband `energy`. Fold-in scales with energy via `outhigh` on each mirror layer (RGB-fade for max-blend chains, not alpha). Wobble displacement INVERSE to energy — moves at breaks, locks into perfect mirror at drops.
- **TR — Chromatic aberration + animated TV static**. Static CA (R-shift left, B-shift right, fixed amplitude). TV static via `randomgpu` noise (recentered ±range via offset for ADD blend). Driven by `transient` — punches on drops only.
- **BL — Zoom-tunnel feedback** (recursive eye-into-eye). Bronze/amber palette via `bl_keys` lookup. Driven by `sub_pressure`.
- **BR — Calm/oily ripple** displacement. Sage/moss/patina palette via `br_keys` lookup. Driven by `growl`.

**Audio pipeline:** Mid-session swap from custom rebuilt base_audio to canonical `base_audio_v001.tox` (8 channels with band_max normalization). Per-band gains exposed on `ctrl_master.Audio` for cell-specific tuning.

**Final polish:** simplex2d film grain (24 fps scintillation) + radial vignette unifying disparate cell palettes.

**Resolution:**
Music video full-song render shipped to `touchdesigner/renders/eyes_cut_deeper_grid.mov`. Album snapshot TIFF saved to `touchdesigner/album_snapshots/album_snapshot_20260504_231620.tif`. Album cover at NC-license-capped 720×720 will need external upscale (Topaz Gigapixel / Photoshop Preserve Details) for industry-standard 3000×3000 final.

**Metaphor framing (Three Versions + Meeting Point):**
- TL mandala = The Future Version (already knows the structure)
- TR CA/static = The Wounded Version (signal through interference)
- BL zoom-tunnel = The Present Version / The Portal itself (going inward)
- BR sage ripple = The Shadow / Dissolution (bass-as-mirror, somatic dissolution)

**Durable learnings (logged to TD_BUILD_LOG correction tracker):**
6 new TD gotchas — randomgpu output centered at 0.5 (not 0); mathCHOP chanop vs chopop semantics; levelTOP outhigh vs opacity for max-blend fades; feedbackTOP cook-loop warning is real (wire upstream content to input[0]); transformTOP needs two-stage pre-crop for aspect-fill into square output; selectCHOP par.channames takes name patterns not index syntax. The per-band reactivity pattern (TL=energy, TR=transient, BL=sub_pressure, BR=growl) became the canonical "polyrhythmic grid" approach — different cells breathing on different beats rather than single broadband Energy driving everything.

---

## Iris portal — Subtronics "Eyes Cut Deeper" remix (Act 4/5 cusp)

**Closed:** 2026-05-05 — closed unfinished. Approach didn't land.

**Context:**
Built from a "TD Drop #05 Eyes" YouTube tutorial base. Twisted-torus geometry where the inner cylinder doubles as the tunnel-through-pupil — clever single-geo "iris becomes tunnel" mechanic. 13 moves on the stack. Network at `touchdesigner/networks/iris/`.

Composition arc landed: monochrome-purple stylized iris with limbal/stroma/ruff/amber-fleck/slate/bone-ash palette, dominant scale, cool-violet light tint, dilated black pupil mask (`Puprad` exposed), halo pulse breath, feedback boundary mask containing trails inside iris circle, `ctrl_master` baseCOMP with `Puprad` / `Irisx` / `Irisy` / `Irisscale` exposed.

Built a parallel iris-over-video branch attempting to replace the natural iris in a macro-eye blinking video with the WOBAR iris (`xform_iris_replace` + `mask_iris_video` + `comp_video_replace` → `null_video_replace_out`).

**Failed experiments (reverted in-place):** warm halo color tint (added defined ring artifact competing with iris), catchlight in pupil (premultrgbbyalpha gotcha hid it; once visible, position kept overlapping inner-cylinder glint), wet PBR (light dimmer at 5.5 blew any glossy surface to plastic-mirror — would need full lighting rebalance), limbal ring overlay (merged with natural alpha falloff, barely visible).

**Critical blocker — chromakey blink masking failed.** Tried to use the natural iris's blue/teal hue as a key to drive iris-vs-lid detection. HSV analysis showed the iris's hue overlaps with sclera AND lid skin in this footage (sclera at hue 0.53 sat 0.48 val 0.36; iris at hue 0.52 sat 0.42-0.74; lid skin at hue 0.40). Color alone can't separate iris from "lid covering iris." Tried wider hue range, value-based fallback, and `invert` toggle — none cleanly handled the blink case. Reverted.

**Resolution:**
Closed unfinished. The original goal — natural-eye video with WOBAR iris properly masking-out during blinks — was not achieved. Recommended-but-not-attempted next paths were manual keyframing of a blink-alpha param across the 121 frames OR external rotoscope import. Nick chose neither — pivoted to a different visual approach for the same song (the 4-cell macro-eye grid composition at `touchdesigner/networks/eyes_cut_deeper/`).

**What this loop produced (still useful):**
- Standalone iris network is visually strong as a stylized purple iris with dramatic dilated pupil and breathing halo. Could be reused in a different context.
- 7 substantial TD gotchas surfaced (compositeTOP swaporder convention, circleTOP centerunit-as-offset, circleTOP radiusunit anisotropy, circleTOP premultrgbbyalpha invisibility, math.sin in expressions, backface culling on twisted geo, wet-PBR-needs-light-rebalance) — all logged to `TD_BUILD_LOG.md` correction tracker. The session's biggest deliverable was the gotcha catalog.
- Established that for video iris replacement, color-based keying is fragile for human eyes. Future iris-replacement attempts should reach for rotoscope tools (external) or per-frame manual keyframing rather than chromatic detection.

**Why it didn't work how Nick wanted:**
The "alien iris in a real eye" register required clean blink masking that color keying couldn't deliver on this footage. Without it, the WOBAR iris always appeared painted over the closed eyelid — which broke the realism the concept depended on. The 4-cell grid approach (Eyes Cut Deeper loop) sidestepped this entirely by using the original eye videos as-is and treating each cell with a distinct effect, achieving the multiplicity-of-mirror reading without needing iris replacement.

---

## First POPX-on-WOBAR Build

**Closed:** 2026-05-01

**Built under the new (post-2026-04-30) visual identity** — full desaturated psychedelic palette, mirrors-over-portals lens, metallic surfaces permitted, no per-act constraint table.

**Context:**
First polished POPX-on-WOBAR proof. POPX SA-Aizawa point cloud → black pearl PBR sphere instances → mirror-symmetric composite → atmospheric post → recorder. Network at `/project1` (not wrapped in a baseCOMP — Nick rebuilt directly into project1 after v001 abandoned). 22-parameter `ctrl_master` baseCOMP exposes high-leverage knobs across 6 pages (Audio, Material, Lighting, Camera, Composition, Form). Audio reactivity intentionally limited to a single binding: `sa1.Timescale = floor + ceil*max(0,energy)^exp` — every other potential binding (sub-flash, mid-morph, energy-bloom) deferred per Nick's directive.

**Resolution:**
Two register tunings landed during session — hard chaotic mushroom trip (toxic palette / fast breath / sharp curves) and dark hypnotic crimson (red-only palette / slow breath / contemplative camera). Final state: dark hypnotic crimson with pink killed. The control panel makes track-by-track retuning fast — change `ctrl_master` knobs, the look follows. **Validated the POPX guide produces real value** — strange-attractors-from-the-guide pattern landed clean once correct gotchas were navigated (Pointsupdatepop feedback loop, custom attribute stripping through advect, geometryCOMP instance-scale-bare-attribute-only, etc.). Move file `touchdesigner/networks/attractor_chamber/moves/move_002.json` is the full operational record. `CHANGE_LOG.md` summarizes the architecture. Six new TD gotchas logged to `TD_BUILD_LOG.md` correction tracker. Network ready for live use across multiple tracks via the dashboard.

---

## Act 1 Visual — Glass Orb + Motes

**Closed:** 2026-04-30
**Built under the old visual identity (pre-2026-04-30 palette/rules).** Closed at session-end to clear the slate post-identity-refresh. Resume only if re-prioritized against the new palette/lens.

**Context:**
Major build session inside `/project1/base_glass_orb/base_motes`. 3-body N-body gravitational mote system rendered through the existing glass orb refraction shader. Physics: Velocity Verlet integration with hard cage at escape_r=0.25, spread thermostat (cluster bounding radius ≥ 0.10), periodic kicks every 6s, Fibonacci-sphere seeding with body-varying reference axis. Visuals: 3 distinct warm-Act-1 colors (gold/magenta/purple), per-body breath pulse, screen-blended 3-stage Gaussian bloom for "ball of light" feel, depth dimming for volumetric front/back distinction, perspective camera with parallax + ty offset to align with orb center. Audio reactivity: sub_bass → core brightness, energy² → gravity. Specular removed from orb shader, film grain layer added.

**Resolution:**
Visual was working but still being dialed for calm-vs-collapse balance when POPX exploration pulled focus. Spread thermostat was the latest anti-collapse fix; not verified across multiple-minute runs. **Many new TD patterns logged to `working/TD_BUILD_LOG.md` (2026-04-27 entry) and the correction tracker** — including the geometryCOMP auto-torus footgun, compositeTOP 2-input limit, `me.storage` scope inside scriptCHOP onCook callbacks, scriptCHOP per-frame cook requires time-dependent input, `pow()` with negative-noise floats → complex TypeError, Fibonacci pole zero-velocity bug, and velocity-vs-spread thermostat distinction. Move files 005-013 in `touchdesigner/networks/glass_orb/moves/`. Network preserved — re-openable if revisited.

---

## Act 1 Visual — base_act1_underwater

**Closed:** 2026-04-30
**Built under the old visual identity.** Closed at session-end without final sign-off + render. Re-evaluate against new palette before render commit.

**Context:**
Built from scratch at `/project1/base_act1_underwater`. 1800-particle cloud (Script CHOP static positions, AUTOMATIC cook), 3-light ambient rig, GLSL caustic shader (6-wave interference + surface light shafts), shallow-reef teal color ramp, bloom, chromatic aberration, soft circle crop. Camera drifts forward via `me.time.seconds * -0.07`. Settled on radius 0.008 for fine-sediment scale.

**Resolution:**
Visual built and pending Nick sign-off. Render workflow defined (12,660 frames at 60fps = 211s, audio_in + movie_out wired) but not executed. Key technical learnings preserved in TD_BUILD_LOG.md (2026-04-21 entry): Script CHOP callback edit path (text.replace, never overwrite full DAT), `me.time.seconds` for camera drift instead of `absTime.seconds`, poptoCHOP not viable at 1800pts/60fps, camera-through-cloud creates the apparent drift effect.

---

## Ferrofluid Sphere Visual

**Closed:** 2026-04-30
**Built under the old visual identity.** Visual was signed off — closed without final render commit.

**Context:**
GPU POP ferrofluid sphere (translatealongnormal radial spikes), black PBR oil surface (metallic=0.95, roughness=0.02), 3-light iridescent rig (120° hue offset sin waves), HDRI-lit gray backdrop plane (geo_bg at tz=-5), centered bioluminescent glow ring (light3 at tz=-2, pulsing ~0.8Hz). Feedback trail + bloom.

**Resolution:**
Visual signed off. movie_out wired at `/Users/nicholasrabow/Desktop/td_exports/mur_ferrofluid.mov` (MJPEG video-only — AAC blocked on NC license). Render workflow defined (12,660 frames at 60fps, Realtime OFF, hit Record on movie_out, MP3 mux post-render) but not executed. Closed at session-end as a clean-slate decision; can be re-rendered any time using the existing wiring.

---

## Act 2 Visual — Tunnel Export

**Closed:** 2026-04-30
**Built under the old visual identity.** Visual was signed off — closed without final full-song export.

**Context:**
Concentric square tunnel from `/project1/tunnel` (the original main tunnel build, signed off back in April). Loop was kept open specifically to convert mur v1.mp3 to WAV, set audio_in playmode=locked, and render the full-song movie out. Never executed.

**Resolution:**
Closed at session-end. Render workflow remains valid if Nick chooses to re-open: WAV conversion → audio_in → timeline end frame matching WAV duration → Movie File Out with Realtime OFF.

---

## Act 3 Visual — base_pop_sphere

**Closed:** 2026-04-30
**Built under the old visual identity.** Visual was signed off — closed without final render commit.

**Context:**
Particle sphere with per-sphere green/amber/red color cycling (energy-driven speed — imperceptible at breakdown, chaotic at drop), radial audio waveform ring (abs displacement, amplitude-colored), ghost aura ring, feedback spiral trail, camera presets + auto-cycling. movie_out wired and ready. Multiple versions saved during session.

**Resolution:**
Visual signed off. Render workflow defined (12,670 frames for mur.wav at 60fps, audio_in playmode=locked, Realtime OFF, watch for MJPEG codec block on free license — fallback to OBS if needed) but not executed. Closed at session-end. Re-evaluate against new palette before render commit.

---

## Format Testing — The Cut (Found Footage Hook)

**Closed:** 2026-04-30
**Closed at session-end as part of clean-slate cleanup. Re-open later if format testing becomes priority again.**

**Context:**
Format defined and written to `working/FORMAT_TESTING.md`. Three hook categories confirmed: skateboarding (street), nature "what is going on" (disasters, extreme weather, bizarre phenomena), extreme commitment sports (cliff jumping, skydiving, snowboarding). Satisfying process content and flow arts killed (process pulls away from the music; flow arts too on the nose). Optical illusions killed (insufficient contrast with visualizer).

**Resolution:**
Format spec preserved in `working/FORMAT_TESTING.md`. No footage sourced or tested. Re-open if/when format-testing returns to the active queue.

---

## Format Testing — Stacked Horizontal ("You Are Here")

**Closed:** 2026-04-30
**Closed at session-end as part of clean-slate cleanup.**

**Context:**
Format defined. Three horizontal strips stacked vertically for TikTok/Reels — three perspectives of the same moment. Especially strong for outdoor sets (drone/wide angle + close angles). Pure proof-of-experience format.

**Resolution:**
Format spec preserved in `working/FORMAT_TESTING.md`. No template built or footage tested. Re-open if needed.

---

## Format Testing — The Transmission (Journaling)

**Closed:** 2026-04-30
**Closed at session-end as part of clean-slate cleanup. Posting cadence becomes the validator.**

**Context:**
Journal timelapse visual + talking-to-camera VO. Defined in `working/FORMAT_TESTING.md`. Validation strategy was "keep posting, evaluate after 5+ posts against baseline."

**Resolution:**
Format spec preserved. Treat as live posting practice rather than an active loop — re-open only if a deliberate evaluation pass is scheduled.

---

## Carousel Format Definition

**Closed:** 2026-04-30
**Closed at session-end as part of clean-slate cleanup. Was a research loop with no advancement.**

**Context:**
Opened as research loop. Pipeline noted: SVG from Claude → Canva for post-processing. Goal was to research carousel formats currently driving saves and define a brand-aligned format spec. Framework-as-trojan-horse principle (felt not taught) was the brand fit criterion.

**Resolution:**
No research executed, no format spec defined. Closed without progress. Re-open if carousels become a deliberate content priority.

---

## base_act2_particles — POP Tunnel Build (Learning Session)

**Closed:** 2026-04-17
**Network deleted.** Learning session only — not a keeper.

**What was built:** Act 2 torus-of-spheres tunnel. 720-point torus, dual concentric ring sets scrolling opposite directions, camera inside tunnel, feedback spiral, purple brand palette restored after drift. Multiple creative directions tried and reverted (chrome abrasion, rainbow, psychedelic batch).

**Why closed:** Execution quality was high but undirected creative output was generic. Nick's call: not worth keeping, learnings captured in TD_BUILD_LOG.md and memory.

**Key technical learnings promoted to build log:**
- Script CHOP bridge is the only working instancing path — `instancepop`/`instanceop` broken for position-based instancing in TD 2025
- feedbackTOP: seed input + par.top only, no direct wire to target
- MAT expressions inside child COMPs need absolute `op()` paths
- `math.sin()` not `sin()` in TD parameter expressions
- Phase-distributed ring scrolling (0..1 per ring) eliminates modulo jerk

---

## Act 1/5 Visual — base_act2_underwater Portal Web

**Closed:** 2026-04-16

**Context:**
Multi-session build on `/project1/base_act2_underwater`. Started as an underwater-looking-up refraction scene (sky + caustics + surface normal map). Evolved through: Snell's window sky (rejected), shimmer-only portal web (kept), sky and caustics removed, portals pushed as primary element. Final visual: 3-portal vortex web with ice-fire palette, dual-rate breath (7s/13s), global spin, kick-driven blur smear + glow burst composite layer. Audio tuned for Act 1/5 gentle sub content via rec_audio waveform analysis.

**Resolution:**
Visual complete. `movie_out` wired and ready to record. Output: `/Users/nicholasrabow/Desktop/wobar/renders/output.mov`. Tuning levers documented in WOBAR_ACTIVE (lvc_kick brightness1, blur_kick size). 43 moves logged in `touchdesigner/networks/act2_underwater_surface/moves/`.

---

## Act 2 Visual — act2_fractal Kaleidoscope Tunnel

**Closed:** 2026-04-15

**Context:**
Two-session build on `/project1/base_act2_fractal`. Started as a Mandelbulb raymarcher, pivoted to a 2D polar kaleidoscope tunnel. Explored domain warp, global rotation, color cycling, breathing scale, audio-reactive chaos, psychedelic color experiments.

**Resolution:**
Network deleted. Experiments and learnings fully preserved in TD_BUILD_LOG.md (2026-04-15 entry). Key takeaways promoted: power curves on audio inputs suppress breakdown noise better than Lag CHOP alone; HSV desat kills warm low-luminance palettes; three independent color oscillators at different rates create non-repeating variation within a constrained palette.

---

## Research — Posting Quality (Compression + TD Export)

**Closed:** 2026-04-15

**Context:**
Four-phase research into mitigating quality loss on visualizer posts to IG Reels and TikTok. Identified two load-bearing constraints: platform-enforced 4:2:0 chroma subsampling and Free-license TD export ceiling. Phase 1 mapped 2026 platform re-encode behavior for both platforms. Phase 2 compared three export pipelines (Free+HandBrake, Commercial h264nvgpu, image sequence+FFmpeg). Phase 3 locked the recipe into WOBAR_TD_REFERENCE.md Section 8. Phase 4 benchmark protocol designed but not yet executed — battle-testing deferred to live posting.

**Resolution:**
Section 8 of WOBAR_TD_REFERENCE.md replaced with per-platform tables (IG 15–25 Mbps / TikTok 10–12 Mbps), cross-platform safe zone (center 980×1230), three-pipeline decision matrix (Pipeline A retired, Pipeline C image-sequence→FFmpeg as new default on Free license), ready-to-run FFmpeg command with Rec.709 tagging and `-tune grain`, upload protocol (desktop web on both platforms), and five-item quality mitigations list. Research artifacts saved in working/: RESEARCH_POSTING_QUALITY, RESEARCH_PHASE1_PLATFORM_SPECS, RESEARCH_PHASE2_TD_EXPORT, RESEARCH_PHASE4_BENCHMARK. Grain-as-banding-protection hypothesis flagged for empirical validation during real posting cycles.

---

## Act 2 Visual — Tunnel (/project1/tunnel)

**Closed:** 2026-04-14

**Context:**
Concentric square tunnel built in `/project1/tunnel`. L-infinity distance GLSL shader (20 rings, exponential perspective spacing, brightness/linewidth gradient). Full feedback loop with fb_displace, noise_warp counter-rotation. Color pipeline: lvc → displace → lkp/ramp_purple → color_mult (thresh_mask) → glow_comp → chrom_ab → null_final. Muted psychedelic palette: blue/purple/teal dominant, orange accents, ramp cycles via absTime.

Full audio reactivity via `ctrl_audio_live` CHOP (pre-computed band×energy channels). `ctrl_master` Base COMP exposes all parameters including `Intensity` (manual energy ceiling). `base_audio` pipeline built as standalone component: mono_mix → 4 audiofilterCHOP branches → RMS → lag → merge, plus energy envelope (0.55 sub + 0.35 bass weighted sum, 2.5s release lag, normalized 0→1), plus kick branch.

**Resolution:** Visual dialed in and signed off. Energy-driven Intensity scales all motion parameters — breakdown goes near-still, drop comes alive. Kick mapped but not used (no target felt right). File saved by user. Needs WAV conversion + full export before final archive.

---

## Common Enemy (Buffalo Farm) Remix

**Closed:** 2026-04-10

**Context:**
Heavy track. Vocals only from original — building everything else around them. Guitar riff motif kernel: G-F#-A-Bb (translated from C major original). Key: G harmonic minor. F#→G chromatic pull is the spine of the motif. Emotional texture: grief that became anger.

**Resolution:** Closed during full loop review. Riff translation mapped, DAW test was next step.

---

## ASAP Rocky "Everyday" Remix

**Closed:** 2026-04-10

**Context:**
140 BPM, C# minor. Act 3/4 cusp. Structural container phase — map the full arc before touching the peak section.

**Resolution:** Closed during full loop review. No session work beyond initial open.

---

## Flow State Monthly Residency

**Closed:** 2026-04-10

**Context:**
Monthly residency at Flow State, SLC. Primary live Wobar set context. Recurring performance footage and community touchpoint.

**Resolution:** Closed during full loop review. Residency holding as of March 2026.

---

## Thursday Event Concept

**Closed:** 2026-04-10

**Context:**
Event concept tied to Thursday. Three clarifying questions were identified but never logged or answered.

**Resolution:** Closed during full loop review. Concept unresolved — never advanced past initial flag.

---

## Origin Story Content Series

**Closed:** 2026-04-10

**Context:**
5-chapter origin story arc for When The Walls Are Thin bucket. Final sequence: Container Problem → The Culture → Awareness Without Tools → The Alignment → The Search. All videos filmed raw. All TikTok and IG captions written. Format: video Reels on both platforms. Deployment window: Mar 11–23.

**Resolution:** Closed during full loop review. All content was written, reviewed, and approved. Deployment window passed.

---

## FREQUENCY — Lake Effect

**Closed:** 2026-04-10

**Context:**
FREQUENCY hosted by Wobar at Lake Effect, SLC. One guest artist (1 hr opener), Wobar closes (2 hrs, full 5-act arc). Community-first, free, no cover. Business card design locked: Moo Luxe, black stock, soft-touch matte, raised spot gloss on act names + hidden WOBAR wordmark. Landing page was the blocker for print.

**Resolution:** Closed during full loop review. Card design locked, landing page and remaining checklist items incomplete.

---

## Platform Bio Rewrite

**Closed:** 2026-04-10

**Context:**
Brand 6.0 bios across TikTok (80 chars), Instagram (150 chars), YouTube (1,000 chars), SoundCloud (1,000 chars). Limits confirmed, no copy written.

**Resolution:** Closed during full loop review. No copy produced.

---

## Organic Distortion Visual System

**Closed:** 2026-04-10

**Context:**
Transparent distortion layer built from organic structures (Voronoi, mycelium, reaction-diffusion) over real footage. Audio reactive, act-mapped. TouchDesigner pipeline.

**Resolution:** Closed during full loop review. Concept locked, no TD build started.

---

## Logo Animation

**Closed:** 2026-03-10

**Context:**
Counter-rotation animation. Pipeline: SVGator → DaVinci Resolve. SVGator handles animation export, DaVinci handles compositing and final output.

**Resolution:** Loop closed by Nick. Pipeline documented for future reference.

---
