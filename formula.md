# The Scene-Locked Milo Animation Formula

## The promise

For animators and AI-video makers who watch a character drift from shot to shot — the cat is orange in scene one, ginger in scene three, and a different animal by the finale. Follow this formula and you will produce a 60-second animated short, *Milo the Orange Cat and the Rain Lantern*, in which the same cat, the same sound bed, and the same look hold steady from the first rainy frame to the last warm one, in about 45 minutes of active work. It works when you generate scene by scene with a text-to-video model and assemble in ffmpeg; it does not cover live-action footage, multi-character ensembles, or dialogue-heavy scripts.

## Principles

1. **One lock sheet, pasted verbatim, never paraphrased.** A model drifts when the description changes; the same words, character for character, in every prompt is what keeps the cat the same cat. Paraphrase is the leak.
2. **Check the lock before you grade the beauty.** A beautifully lit shot of the wrong cat is wasted work, so the character check always runs before any colour or camera judgement.
3. **Sound is a lock, not a garnish.** The rain and the lantern's hum run at fixed levels in every scene, so the audience hears one continuous world even when the picture cuts.
4. **Fix the shot, not the story.** When a take fails, regenerate that shot or tighten its style tokens; never rewrite the scene, because a rewritten scene breaks the chain for every scene after it.

## Stages and steps

Total budget: 45 minutes. Every step names its action, how, done-when, and timebox.

### Stage 1 — Lock (10 minutes): freeze the cat, the sound, and the look

**Step 1 — Write the character lock sheet.** Action: write one fixed block describing Milo. How: five traits, no more, no fewer — species and size, coat and belly, eyes, distinguishing mark, clothing; plus the render style and body ratio. Done when the block is under 200 characters and contains all five traits. Timebox: 3 minutes. If you cannot describe a trait in five words, drop it; a trait you cannot name is a trait you cannot lock.

**Step 2 — Write the sound lock sheet.** Action: fix the whole sound bed in numbers. How: rain loop at −18 dB, lantern hum as a 110 Hz sine at −24 dB, piano motif in A minor at 60 bpm, and a rule: no dialogue after scene 1, narrator whisper only in scene 1. Done when every layer has a level in dB and the hum has a frequency. Timebox: 2 minutes.

**Step 3 — Write the look lock sheet.** Action: fix lighting, colour, and camera language. How: warm lantern gold against cool blue rain, cel-shaded with a 2 px soft outline, 24 fps, 1920×1080, H.264 CRF 18. Done when the palette is two named colours and the render settings are four numbers. Timebox: 2 minutes.

**Step 4 — Write the five-scene shot list.** Action: break the story into five scenes with a duration each. How: S1 rainy street 12 s, S2 alley 10 s, S3 the lantern found 12 s, S4 the lantern lit 14 s, S5 dawn home 12 s — 60 seconds total. Done when the durations add to 60 and every scene has one camera move. Timebox: 3 minutes. If a scene needs two camera moves, split it; one move per scene is the rule.

### Stage 2 — Prompt (10 minutes): build the prompt template

**Step 5 — Assemble the prompt template.** Action: write one template every scene prompt is built from. How: `[LOCK] + [SCENE: action, camera, light] + [STYLE: palette, fps, resolution] + [SOUND: bed levels]`. Done when the template has exactly four slots and the lock slot is first. Timebox: 5 minutes.

**Step 6 — Fill one scene prompt per scene.** Action: write five prompts from the template, changing only the scene slot. How: keep the lock, style, and sound slots byte-identical across all five; only the action, camera, and light in the scene slot change. Done when a diff of the five prompts shows changes only inside the scene slot. Timebox: 5 minutes. If you are tempted to reword the lock for a scene, stop: that is the drift you are locking against.

### Stage 3 — Generate (15 minutes): three takes per scene, check as you go

**Step 7 — Generate three takes per scene.** Action: run each scene prompt three times. How: same seed family per scene (seed = 1000 + scene number), same settings, no prompt edits between takes. Done when every scene has three takes on disk. Timebox: 10 minutes of waiting and logging; generation time is the machine's, not yours.

**Step 8 — Lock-check every take.** Action: score each take against the five lock traits. How: check cat proportions, scarf, torn left ear, eye colour, outline — one point per trait, 5 points per take. Keep the highest-scoring take per scene. Done when every scene has one keeper at 5/5. Timebox: 5 minutes. If no take in a scene reaches 5/5, regenerate that scene only (see decision logic).

### Stage 4 — Assemble and export (10 minutes): sound, grade, ship

**Step 9 — Assemble, mix, and export.** Action: cut the five keepers in order, lay the fixed sound bed under all of them, and export. How: ffmpeg, libx264, yuv420p, CRF 18, preset medium, GOP 48, AAC 128k at 48 kHz stereo, `+faststart`; rain −18 dB and hum −24 dB under every scene, hum rising 3 dB in scene 4 only. Done when the file plays end to end, is 60 seconds ±1 frame, and the five-point final checklist (below) is all ticked. Timebox: 10 minutes. If the export fails the duration check, re-cut before re-encoding; never stretch audio to fit video.

## Decision logic

| If… | Then… |
|---|---|
| A take fails the lock check on any of the 5 traits | Regenerate that shot only, same prompt, next seed (+1). Never regenerate the whole sequence. |
| 2 of 3 takes of one shot fail the same check | Tighten the style tokens: repeat the failing trait twice in the prompt and drop one adjective. Do not change the shot. |
| ≥2 scenes fail the sound check (rain level or hum missing) | Re-mix the sound bed first, then re-check video. Sound failure is a mix problem, not a video problem. |
| A keeper scores 5/5 on lock but looks flat | Grade it (lighting/colour pass) and keep it. A locked cat outranks a pretty one. |
| The lantern glow and the rain palette fight in a scene | Warm gold wins on the lantern, cool blue wins on the rain; never average the two into grey. |

Priority sequence: check the character lock **before** the visual grade, because a graded shot of a drifting cat is wasted work. Threshold trigger: when a scene's best take scores below 4/5 after three regenerations, simplify the scene — drop the camera move, keep the action — and regenerate once more.

## Worked example — Milo, scene by scene

One complete 60-second short, carried through every stage, with the actual prompt text.

**Lock sheet (pasted verbatim into every prompt):** "Milo, small orange tabby, cream belly, green eyes, torn left ear, red scarf; cel-shaded, 2px soft outline, 3:4 body ratio."

**Sound bed (all scenes):** rain loop −18 dB; lantern hum 110 Hz sine −24 dB; piano motif, A minor, 60 bpm; narrator whisper only in S1; no dialogue after S1.

**Scene prompts (only the scene slot changes):**

- S1 (12 s): "Rainy street at night, wide shot 24mm, Milo shelters under a shop awning, rain streaking the neon; cool blue light, lantern unlit in his paw." Seed 1001. Keeper: 5/5.
- S2 (10 s): "Narrow alley, close-up, Milo's ears down, scarf dripping, puddle reflections; cool blue light, hum faint." Seed 1002. Keeper: 5/5.
- S3 (12 s): "Milo finds the brass lantern in a doorway, macro shot, first glow on his whiskers; gold light begins against blue rain." Seed 1003. Keeper: 5/5, second take (first take lost the torn ear; regenerated once, same prompt, seed +1).
- S4 (14 s): "Milo lights the lantern, golden key light, hum rises 3 dB, rain turns to gold rim light; slow push-in." Seed 1004. Keeper: 5/5.
- S5 (12 s): "Dawn, wide shot, Milo walks home carrying the lit lantern, warm gold street, rain gone; piano motif resolves." Seed 1005. Keeper: 5/5.

**Assembly:** five keepers in order, sound bed under all, hum +3 dB in S4 only, export 1920×1080, 24 fps, H.264 CRF 18, GOP 48, AAC 128k 48 kHz, `+faststart`. Result: 60 seconds, 1440 frames, all five checklist points ticked.

## Templates

**Prompt template (copy-paste):**

```
[LOCK] Milo, small orange tabby, cream belly, green eyes, torn left ear, red scarf; cel-shaded, 2px soft outline, 3:4 body ratio.
[SCENE] <one action>, <one camera + lens>, <one light change>
[STYLE] warm lantern gold vs cool blue rain, 24fps, 1920x1080, H.264 CRF18
[SOUND] rain -18dB + lantern hum 110Hz -24dB + piano Am 60bpm; no dialogue
```

**Lock-check card (one per take):**

```
Scene ___ Take ___ Seed ___
[ ] proportions 3:4  [ ] red scarf  [ ] torn left ear  [ ] green eyes  [ ] 2px outline
Score ___/5  Keeper? Y/N
```

## Common mistakes

- **Rewording the lock per scene → drift.** Why: each paraphrase is a new cat to the model. Fix: paste the lock block; never retype it.
- **Generating all scenes before checking any → five wrong cats.** Why: the error compounds silently. Fix: lock-check scene 1 before generating scene 2.
- **Adding dialogue to fix a weak scene → sound lock breaks.** Why: a voice the audience cannot place breaks the bed. Fix: strengthen the action or the light, never the words.
- **Grading before the lock check → wasted polish.** Why: a beautiful shot of the wrong cat still fails. Fix: lock first, grade second, always.
- **Averaging gold and blue into grey → the story's contrast dies.** Why: the lantern's warmth is the story's turn. Fix: gold wins on the lantern, blue wins on the rain, in every frame.
- **Trusting one take → no keeper.** Why: a single generation is a coin flip. Fix: three takes per scene, keep the 5/5, regenerate the scene if none qualifies.

## Final checklist

- [ ] Lock sheet has all 5 traits and is pasted verbatim in every prompt
- [ ] Sound bed has a dB level for every layer and a hum frequency
- [ ] Five scenes, durations add to 60 s, one camera move each
- [ ] Prompt diffs show changes only inside the scene slot
- [ ] Every scene has 3 takes; every keeper scores 5/5 on the lock
- [ ] No scene regenerated more than 3 times before simplifying
- [ ] Hum rises 3 dB in scene 4 only
- [ ] Export is 1920×1080, 24 fps, 60 s ±1 frame
- [ ] Gold-vs-blue contrast visible in every scene
- [ ] No dialogue after scene 1

## The condensed formula (entry.txt)

The program `main.py` writes exactly this text to `/output/entry.txt`. It is the dense condensation of this formula — same locks, same scenes, same workflow, same fix rules — and the program's output matches it byte for byte.

```
MILO SCENE-LOCK FORMULA. LOCK (paste verbatim in every prompt): Milo, small orange tabby, cream belly, green eyes, torn left ear, red scarf; cel-shaded, 2px soft outline, 3:4 body ratio. SOUND (same bed, all scenes): rain loop -18dB + lantern hum 110Hz -24dB + piano motif Am 60bpm; narrator whisper S1 only, no dialogue after. TEMPLATE: [LOCK]+[SCENE: action, camera, light]+[STYLE: gold vs blue, 24fps, 1920x1080, H.264 CRF18]+[SOUND]. SCENES (60s): S1 rainy street 12s, wide 24mm, Milo shelters under awning; S2 alley 10s, close-up, ears down; S3 finds lantern 12s, macro, first glow; S4 lights it 14s, golden key light, hum +3dB; S5 dawn 12s, wide, lantern leads home. WORKFLOW: 1 lock sheets 2 fill 5 prompts 3 gen 3 takes/scene, seed 1000+S 4 lock-check 5/5 5 ffmpeg mix, AAC 128k 48kHz, +faststart. FIX: if 2/3 takes fail the same check, tighten style tokens, never the story; if any lock trait drifts, regen that shot only. CHECK: cat, scarf, ear, eyes, outline, rain, hum, gold-vs-blue.
```
