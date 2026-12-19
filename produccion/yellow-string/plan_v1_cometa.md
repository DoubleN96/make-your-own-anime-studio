# YELLOW STRING — Runtime Sakuga entry (Higgsfield)

Deadline 19/12 23:00 UTC · internal target: **posted by 22:00 UTC**. Plan written 10:48 UTC.

> **Check these in the UI before you start.** The model names below are the ones in the brief. I couldn't confirm their exact limits (clip length, reference-image support, whether there's audio or an editor), so check them in Higgsfield first.
> - Generate **everything inside the Cinema Studio contest project**.
> - Check whether Higgsfield has a **music/SFX/voice tool and a timeline editor** in-app. The rule says "made entirely on Higgsfield". If there's no in-app editor or audio tool, re-read the contest rules on whether an external cut or audio is allowed **before 13:00**. If the rules are strict, use only in-app audio and in-app stitching.

---

## 1. Title + logline

**YELLOW STRING**
*A paper fox spirit wins the great rooftop kite race, then finds the trophy weighs nothing. It lets the yellow kite pull it somewhere new.*

The theme («Ahora que gané, no sé hacia dónde seguir») in 3 acts, told without dialogue:
- **WIN** (0–29 s): sakuga race. The yellow kite carries Ori to victory.
- **EMPTY** (29–44 s): night, the rooftop is empty, there's no wind, the kite lies limp and Ori holds a silent trophy.
- **NEW DIRECTION** (44–70 s): a breath of wind and the kite tugs toward dawn. Ori leaves the trophy, sprints and jumps, and the kite lifts it into the sunrise.

The **yellow kite is the only yellow thing in the film**. It's the story's "will", so every frame where the story turns has it in it.

The character is original and non-human (a paper spirit), so there are no real people. No brands, no text except the title card, no violence. Safe for 18+.

---

## 2. Style bible

**Look:** hand-drawn 2D anime feature (TV-sakuga energy). Thick, variable-weight ink linework, 2-tone cel shading, painterly watercolor backgrounds, visible paper grain. Action shots use smear frames, speed lines and impact frames. Motion should feel like 24fps animated on twos.

**Palette (strict):**
| Role | Color |
|---|---|
| Sky / shadows | dusk indigo #2B2D5C, slate #5C6B8A |
| Paper / Ori | warm off-white #F2EAD8, ink black #141414 |
| City | cool greys, muted teal #3E6B6B |
| **Story color** | **kite yellow #FFD400**, used ONLY on the kite and its string |
| Dawn (act 3 only) | peach #F6B48F, pale gold sky (kept less saturated than the kite) |

**Lighting arc:** act 1 is warm dusk with strong rim light. Act 2 is cold blue night with a single soft moon fill. Act 3 is dawn backlight with long shadows.

**World:** a vertical city of tiled rooftops, chimneys and small windmills. Spectators and rival racers are paper birds/cranes with **grey** kites. There are no humans.

### Paste blocks (copy verbatim into every prompt)

**[STYLE]**
```
2D hand-drawn anime film still, sakuga key animation, thick variable-weight ink linework, two-tone cel shading, painterly watercolor background, subtle paper grain texture, cinematic composition, muted indigo and slate palette with off-white paper tones, the ONLY saturated color is a vivid lemon-yellow kite (#FFD400), no text, no logos, no humans
```

**[ORI]** (character sheet)
```
Ori, a small fox-like spirit made of folded off-white washi paper, visible origami crease lines across its body, two sharp triangular folded ears, long folded-paper tail ending in a torn edge, round solid black ink-dot eyes, no mouth, slender paper legs, about the size of a cat, holds a thin yellow kite string in its front paw
```

**[KITE]**
```
a diamond-shaped vivid lemon-yellow paper kite with a long yellow ribbon tail and thin yellow string
```

**Negative (if the field exists):** `photorealistic, 3D render, human, person, face, text, letters, watermark, logo, extra limbs, yellow anywhere except the kite`

**Consistency workflow:**
1. Generate the **Ori character sheet** with Nano Banana 3: `[STYLE] character turnaround sheet, front, side, back and 3/4 views of [ORI], plain warm paper background`. Pick the best one as `ref_ori.png`.
2. Generate `ref_kite.png` and `ref_city.png` (Seedream 5.5).
3. Attach `ref_ori.png` (plus kite/city where relevant) as the **reference image on every keyframe**. Don't regenerate the character from text alone.

---

## 3. Shot list (13 shots, ~70 s)

The model choice follows one rule:
- **Kling 4.5 480p** for big motion (sakuga). It handles fast bodies best. 480p is acceptable because motion blur hides the resolution.
- **Seedance 2.5 Draft** for camera moves and crowds. It's cheap and fast.
- **Wan 720p** for the quiet act-2 shots, where stillness and resolution matter.
- **Muse 2.0** for small character-acting beats.
- For images: **Nano Banana 3** for anything containing Ori, because it follows reference images. **Seedream 5.5** for environment-led wides, because of the painterly backgrounds. **Soul 2.0** isn't used, since it's photoreal/fashion-biased and fights the 2D look.

Generate each clip at the model's default (~5 s) and trim in the edit.

| # | Time | Dur | Camera | Action |
|---|---|---|---|---|
| 1 | 0:00 | 5 | high wide, slow push-in | dusk rooftop city, hundreds of grey kites, one yellow kite rising |
| 2 | 0:05 | 5 | low side tracking | race start: Ori sprints over tiles, string taut |
| 3 | 0:10 | 5 | kite POV dive | yellow kite slaloms between chimneys, grey kites tangle |
| 4 | 0:15 | 4 | wide, whip-pan | Ori leaps a rooftop gap, the kite yanks it up (hero sakuga) |
| 5 | 0:19 | 5 | low angle | yellow kite crosses ring of white lanterns, paper-bird crowd bursts |
| 6 | 0:24 | 5 | slow orbit | Ori lifts a white-stone trophy, white confetti |
| 7 | 0:29 | 5 | locked wide | NIGHT: empty roof, confetti on tiles, kite limp, Ori alone |
| 8 | 0:34 | 5 | slow push to CU | Ori's ink eyes; it sets the trophy down |
| 9 | 0:39 | 5 | insert CU | string twitches, kite lifts by itself toward the horizon glow |
| 10 | 0:44 | 5 | medium, rack focus | Ori looks trophy → kite; picks up the string, leaves the trophy |
| 11 | 0:49 | 6 | side tracking, accelerating | sakuga sprint along the ridge, tiles flying, jumps off the edge |
| 12 | 0:55 | 6 | crane up + pull back | the kite catches the wind and lifts Ori into the dawn over a sea of clouds |
| 13 | 1:01 | 5 | locked extreme wide | tiny silhouette, yellow dot in the sunrise, trophy small on the roof in the foreground |
| T | 1:06 | 4 | — | title card "YELLOW STRING" |

### Prompts per shot

**1 · Establishing.** Image: Seedream 5.5 · Video: Seedance 2.5 Draft
- T2I: `[STYLE] extreme wide shot at dusk over a vertical city of tiled rooftops, chimneys and small windmills, hundreds of grey paper kites in the sky, one vivid [KITE] rising above them, strong warm rim light, sense of a great race about to begin`
- I2V: `slow cinematic push-in toward the yellow kite, kites sway in the wind, drifting clouds, gentle parallax between rooftop layers`

**2 · Race start.** Image: Nano Banana 3 (ref_ori) · Video: Kling 4.5
- T2I: `[STYLE] low side angle, [ORI] sprinting across sloped roof tiles at dusk, body stretched forward, yellow string taut to a [KITE] above, grey paper-crane racers behind, speed lines`
- I2V: `fast tracking shot following Ori running left to right, sakuga animation, exaggerated stretch and squash, smear frames on the legs, string vibrating, tiles clattering, camera keeps pace`

**3 · Kite dive.** Image: Seedream 5.5 (ref_kite) · Video: Kling 4.5
- T2I: `[STYLE] first-person view from the [KITE] diving between brick chimneys and spinning windmills, grey kites tangling around, deep perspective, motion lines`
- I2V: `aggressive diving camera, rapid slalom left and right between chimneys, grey kites tangle and fall away, dynamic sakuga motion, wind streaks`

**4 · The leap (hero).** Image: Nano Banana 3 (ref_ori) · Video: Kling 4.5
- T2I: `[STYLE] dramatic wide shot, [ORI] mid-leap over a deep gap between two rooftops, body in a full arc, [KITE] pulling it upward, city lights far below, impact-frame composition`
- I2V: `explosive jump, Ori launches and the yellow kite yanks it higher, whip-pan following the arc, smear frames, speed lines, brief hang-time at the apex, lands rolling on the far roof`

**5 · Finish.** Image: Seedream 5.5 · Video: Seedance 2.5 Draft
- T2I: `[STYLE] low angle, [KITE] flying through a giant ring of white paper lanterns, crowd of paper birds on rooftops erupting, white confetti, golden dusk light`
- I2V: `kite bursts through the lantern ring, paper birds take off flapping, confetti explodes outward, camera tilts up with the kite`

**6 · Victory.** Image: Nano Banana 3 (ref_ori) · Video: Seedance 2.5 Draft
- T2I: `[STYLE] medium shot, [ORI] standing on a chimney top raising a small white-stone trophy, [KITE] floating behind, white confetti falling, crowd of paper birds around`
- I2V: `slow 180-degree orbit around Ori, confetti drifting, crowd cheering motion, warm rim light flickering`

**7 · Empty.** Image: Nano Banana 3 (ref_ori) · Video: Wan 720p
- T2I: `[STYLE] cold blue night, locked wide shot of the same rooftop now empty, scattered white confetti on tiles, [ORI] sitting small and alone holding the white trophy, the [KITE] lying limp on the tiles, single soft moonlight, vast negative space`
- I2V: `almost still, a few confetti pieces slide in a faint draft, Ori's tail lowers slowly, distant windmill stops turning`

**8 · Weightless.** Image: Nano Banana 3 (ref_ori) · Video: Wan 720p
- T2I: `[STYLE] close-up of [ORI]'s face at night, round black ink eyes, blank expression, the white trophy in its paws catching cold moonlight`
- I2V: `slow push-in, Ori blinks once, lowers the trophy and sets it on the tiles, ears fold back slightly, very subtle movement`

**9 · The tug.** Image: Seedream 5.5 (ref_kite) · Video: Wan 720p
- T2I: `[STYLE] insert close-up of the limp [KITE] on dark roof tiles, its yellow string trailing toward the horizon where a faint pale dawn glow begins`
- I2V: `the string twitches, a single breath of wind, the yellow kite slowly lifts off the tiles by itself and tugs toward the glowing horizon, ribbon tail rippling`

**10 · Choice.** Image: Nano Banana 3 (ref_ori) · Video: Muse 2.0 (fallback: Kling 4.5)
- T2I: `[STYLE] medium shot at blue hour, [ORI] between the white trophy on the left and the rising [KITE] on the right, first dawn light touching its ears`
- I2V: `Ori looks at the trophy, then turns its head to the kite, picks up the yellow string in its paw and steps away from the trophy, rack focus from trophy to kite`

**11 · Run (sakuga).** Image: Nano Banana 3 (ref_ori) · Video: Kling 4.5
- T2I: `[STYLE] side view, [ORI] sprinting along a roof ridge toward the edge at dawn, [KITE] pulling ahead, roof tiles kicking up behind, long dawn shadows, speed lines`
- I2V: `accelerating side tracking shot, Ori runs faster and faster, sakuga smear frames, tiles fly off, at the edge it leaps into open air without hesitation, camera whips with it`

**12 · Lift.** Image: Seedream 5.5 (ref_ori + ref_kite) · Video: Seedance 2.5 Draft
- T2I: `[STYLE] epic wide, [ORI] hanging from the string of the [KITE] soaring over a sea of peach and pale-gold dawn clouds, city falling away below`
- I2V: `camera cranes up and pulls back fast, kite catches a strong updraft and climbs, Ori swings up beneath it, clouds rush past, sun flare`

**13 · Horizon.** Image: Seedream 5.5 · Video: Seedance 2.5 Draft
- T2I: `[STYLE] locked extreme wide, sunrise over endless clouds, a tiny yellow kite dot with a small paper silhouette far away, in the foreground the empty rooftop with the small white trophy left behind`
- I2V: `nearly static, the yellow dot drifts toward the sun, clouds move slowly, light blooms`

**T · Title card.** Image: Nano Banana 3 (it handles text best)
- T2I: `[STYLE] minimal title card, warm off-white washi paper texture, hand-inked brush lettering "YELLOW STRING" in black ink, a single thin yellow string crossing the card diagonally, generous empty space`
- Optional I2V (Seedance Draft): `the yellow string slowly trembles as if pulled by wind`

**Credit budget:** 13 clips plus ~1 retake each. Reroll shots 4 and 11 up to 3× because they carry the sakuga score. Draft/480p tiers keep it within trial credits. **Do not upgrade to a paid tier** without the producer's OK.

---

## 4. Sound

**Music prompt** (AI, 70 s):
```
Cinematic anime orchestral score, 70 seconds. 0-29s: energetic taiko drums, driving strings and shakuhachi flute, 140 BPM, building to a triumphant brass hit at 0:19 and a big victory swell at 0:24. 0:29: sudden cut to silence then a lone soft piano with wind ambience, 70 BPM, sparse and empty. 0:39: a single plucked koto note repeats like a heartbeat. 0:44: strings slowly return, rising. 0:49: full build, drums return at 140 BPM, soaring strings and choir pad. 0:55: climax swell. 1:01: resolve to a warm sustained major chord, fade out by 1:10. No vocals with lyrics.
```

**SFX:** wind gusts (constant in act 1, gone in act 2, single breath at 0:39), paper rustle/fold on every Ori move, kite flap/snap, roof tiles clatter (2, 11), whoosh on whip-pans (3, 4, 11), crowd of fluttering wings + chirps (5–6), soft confetti, one distant wind chime (7), string twang (9), big updraft roar (12).

**Optional single voice line** (AI voice, whispered, over shot 13): *"…that way."* Skip it if it sounds cheap. The film works silent.

---

## 5. Edit plan

- **Aspect: 16:9.** Judges score artwork, directing and complexity, and views don't count, so reach is irrelevant. Wide frames sell the rooftop scale and the sideways sakuga runs (shots 2, 4, 11). Cinema Studio is built for 16:9.
- **Cuts on beats** (140 BPM ≈ 0.43 s/beat). Act 1 cuts on downbeats: 0:05, 0:10, 0:15 (cut mid-leap at the apex), 0:19 (brass hit = lantern ring), 0:24.
- **0:29 hard cut** to night and to silence. This is the emotional pivot. Don't dissolve.
- Act 2 uses slow straight cuts. The koto note at 0:39 lands on the kite twitch.
- 0:44 to 0:49: J-cut. Strings rise before the picture changes.
- 0:49: drums return exactly on the first footfall of the run. 0:55: the climax swell on the kite catching wind.
- 1:01 to 1:06: long hold, then a 12-frame dip to paper-white into the title card. Fade out by 1:10.
- **Transitions:** hard cuts everywhere except the dip to white at the end. Add 2–3 impact flash frames (white/inverted) inside shots 4 and 11 if the editor allows. They're classic sakuga.
- **Title card** at the end only. The opening is cold (no text) to hook.
- **Watermark:** leave the Higgsfield watermark untouched where the platform puts it (usually bottom-right). Keep key action and the title lettering away from the bottom-right third.
- Export 1080p if the editor upscales, otherwise native. Final length 68–72 s, inside the 45–90 s window.

---

## 6. Post copy

**X**
```
YELLOW STRING — a paper fox wins the race… and then has nowhere to go.
70s of sakuga, made entirely in @higgsfield Cinema Studio.
Models: Nano Banana 3 · Seedream 5.5 · Kling 4.5 · Seedance 2.5 · Wan · Muse 2.0
#RuntimeSakuga #MadeInHiggsfield
ES: Ahora que gané, no sé hacia dónde seguir… hasta que el viento tira del hilo.
```

**Instagram**
```
YELLOW STRING
A paper fox spirit wins the great rooftop kite race. Then the wind stops.
When the yellow kite tugs again, it leaves the trophy behind.

Made in @higgsfield.ai Cinema Studio — images: Nano Banana 3, Seedream 5.5 · video: Kling 4.5, Seedance 2.5, Wan, Muse 2.0 · AI music & sound.

ES: Ahora que gané, no sé hacia dónde seguir… hasta que el viento tira del hilo.

#RuntimeSakuga #MadeInHiggsfield #sakuga #anime #aianimation
```
(Check the exact handles and contest hashtag on the contest page before posting.)

---

## 7. Timeline (UTC, today 19/12)

| Time | Task |
|---|---|
| 11:00–11:30 | Open the contest Cinema Studio project. Confirm model limits, audio/editor tools, watermark and the "entirely on Higgsfield" rule |
| 11:30–12:30 | Generate ref_ori, ref_kite, ref_city. Lock the character (don't move on until Ori looks right) |
| 12:30–14:30 | Generate 14 keyframes (13 + title), 2–4 variants each, and pick the best |
| 14:30–17:30 | Generate video clips. Do shots 4 and 11 first (hero sakuga, most rerolls), then 2, 3, 12, and the rest |
| 17:30–18:30 | Music + SFX (+ optional voice) |
| 18:30–20:00 | Edit: beat sync, title card, export |
| 20:00–20:30 | QA: yellow clearly visible, no text artifacts or stray humans/logos, length 45–90 s, audio levels |
| 20:30–21:00 | Submit to the contest. Post on X + IG |
| 21:00–23:00 | **Buffer** (2 h) for failed renders or submission issues |

**Cut list if behind at 17:30:** drop shot 6, then shot 3 (the film still reads at ~60 s). Never drop 4, 7, 9, 11 or 12, because they carry the story.
