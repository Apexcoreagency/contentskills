---
name: apexcore-cinematic-edit
description: Use when editing Peter's (Apex Core Builds) talking-head clips into a full "Cinematic Story" video — all of his lines in story order, kinetic italic key-word captions, black/white type cards, monochrome metaphor B-roll, realistic phone/laptop mockups, a generated music score fitted to the cut, and a post caption plus cover prompt. Approved by Peter on 2026-12-12 as the way to edit his content.
---

# ApexCore cinematic edit (approved pattern)

Peter approved this pattern on 2026-12-12 with the "Don't automate yet" v4 edit: *"this is exactly how I want you
to be making my content edit, and with time be improving."* Use it for every talking-head edit of his, and improve it
each time. Write down what you changed and why in the delivery notes.
The brand rules (palette, logo, safe zones, honesty rules) are in the `apexcore-video-editor` skill and in
`brand/apexcore/`. This file is the *edit pattern* and the tools that build it.

Reference: a "Cinematic Story" motivational edit Peter sent. It has one huge italic word over the speaker with tiny words
around it, black and white single-word cards, monochrome metaphor B-roll, a ransom-note name tag, a moody score
that builds and drops. Re-create the techniques in ApexCore's own colours and assets, and never copy the creator.

## 1. The edit, in order

1. **Probe and transcribe.** Copy clips to `$WORK/src/clip_<id>.mp4`. Run `py/transcribe.py` (faster-whisper
   small.en, word timestamps). Fix his recurring mishearings in the EDL `FIX` map: "Ajakai Pita" → Ajakaye
   Peter, "d2" → the tool, "stuff" → staff (when he means people), "stops" → stuff.
2. **Use everything he said.** Peter improvises around his script. The script is only a direction guide. Build the
   EDL (`py/edl.py`) from *all distinct lines across all clips*, in story order: hook → the question → "don't open
   n8n yet / save this" → name intro → the problem → the turn → the method → the takeaway → CTA. Drop only repeated
   takes, false starts and lines whisper can't make out. Never put an unclear line on screen.
3. **Tighten without making it robotic.** `edl.py` splits pieces on word gaps over 0.38 s (pad 0.10 s before,
   0.16 s after). `py/snap_cuts.py` then moves every in and out point to the nearest quiet spot (−18 dB under the
   piece's speech level), so no cut lands mid-word. It also rounds each piece to whole frames. **Do this
   before rendering:** un-rounded pieces drift captions about 1 s over 50 cuts.
4. **A-roll** (`py/aroll.py`): static crop zoom 1.22 with the face high (crop from the bottom), ×1.12 punch-in
   on alternate jump cuts and on punchline tags, the hook at 1.1, 12/20 ms audio fades per piece. Every piece
   is trimmed to its exact frame count.
5. **Visual beat sheet.** Plan the windows before building anything (see section 2). Aim for a visual change
   every 3–8 s. A-roll stretches longer than about 10 s need a mockup or B-roll.
6. **Captions:** run `py/groups.py`, then `templates/overlay.html` (section 3).
7. **B-roll stills** (section 4), **mockups** (section 5), **music and SFX** (section 6).
8. **Composite** with `py/compose.py` (section 7), then QC (section 8), then deliver (section 9).

## 2. Beat-sheet rhythm (what worked in v4)

| Moment | Treatment |
|---|---|
| Hook (first 6–7 s) | Talking head, small gold tag at the top (e.g. DON'T AUTOMATE YET), kinetic words |
| The big question ("Do you understand the business?") | **Black card**, key word gold, low boom. Repeat it later as a **white card** |
| "Don't open n8n yet" | Laptop mockup of the real n8n canvas; the screen dims on "yet." |
| Name intro | Ransom-note collage tag of his name, in place of the key word |
| Abstract claims (everybody, running, boring, tool) | One monochrome metaphor still each: crowd, corridor runner, clock, wrench |
| The business problem (customers, complaints) | **Phone mockup** of a sample customer inbox; the complaint waits with a live timer and "no reply" |
| "leaking" / "staff" / "messy" | Dripping tap, empty office, tangled cables |
| Punchline ("a faster mess.") | Black card. Music in its breakdown or near silence |
| The method (take paper, map the flow) | Notebook still → hand-drawn flow animation. **Music drop lands here** |
| Tools (n8n / Make / Zapier) | Laptop mockup running the real workflow, zooming in to the key node |
| Takeaway ("tools change, the habit doesn't") | White card, then footprints still. Music outro starts |
| CTA | "Follow for Part 2 →" pill at the top, then the logo end card (3 s), as supplied |

## 3. Kinetic captions (`templates/overlay.html` + `py/groups.py`)

- Group words into phrases: at most 4 words, break on punctuation, on gaps over 0.3 s and at piece boundaries.
  Join stray tokens like ".com".
- Each phrase has **one key word**. Pick the longest content word, boost a priority list (business,
  automate, understand, leaking, mess, habit, problems…) and skip stopwords (want, going, actually, that…).
- Words before the key go in a small line above it, words after go in a small line below. Small words are Inter
  italic 400, 42 px, 90% white, and each appears at its own timestamp (fade plus 8 px rise, 0.12 s). The key
  word is Inter italic 500, up to 150 px (auto-fit to 960 px wide), tracking −0.045 em, landing with
  blur 10→0 and scale 1.1→1.0 over 0.2 s.
- Colour: white by default. **Gold `#F8B314` for at most about 10 hero words per video** (business?, leaking, mess.,
  habit, problems., easiest…). Light blue `#4DA3FF` for "n8n". On white cards use navy `#00081C` (deep gold
  `#CB7A03` for gold words).
- **Position: phrase centre at y = 1400** (on the chest, clear of the face and above the platform UI).
  Use y = 1465 for a wide hook shot, and y = 960 on cards. Check this on real frames from every framing.
  y = 1190 sat on his mouth.
- Cards: black (radial #0d0f14→#000) or white (radial #fff→#e9e9ea), a hard cut in and out, with the caption
  centred. Two to four per video, on the biggest lines.
- Collage name tag: letter tiles in white, navy, gold, blue and paper colours, mixed fonts (Montserrat 900, DejaVu
  Serif, JetBrains Mono, Caveat), rotated ±6°, popping in 50 ms apart with paper-rustle SFX.

## 3b. Bold colourful captions (v5, `templates/overlay_bold.html` + `py/groups_bold.py`)

Peter asked for "bold and colorful" captions on v5 ("Stop collecting AI tools", 2026-12-12). Use this style whenever
he asks for bold or colourful captions, and offer it as the alternative to the italic style in section 3.
- Phrases of at most 3 words (a dangling stopword merges into its neighbour). Uppercase Montserrat 900, 84 px, white with
  a 12 px navy stroke (`paint-order: stroke fill`) and a hard 8 px drop shadow.
- Every word pops in on its own timestamp: scale 0.4→1 with a back-ease overshoot, a 26 px rise, 0.2 s. The word being
  spoken turns gold (karaoke). Blue on white cards.
- The key word sits in a coloured box, Montserrat 900 italic 100 px, rotated −2°, the box wiping in left to right:
  **gold box + navy text** for hero words (boring, Skill, Master, AUTOMATE, one), **blue box + white text** for
  the idea words (Claude, copy, paste, week, task), **red box + white text** for the problem words (bookmarking,
  collecting, hundreds, 20, 100). A key word with no colour is gold text, no box. Phrases with no real key word have no box.
- Phrase centre y = 1400, y = 960 on cards (104 px, key 126 px). When a card cuts in, hide any phrase that started
  before it.
- Extra layers in the same overlay: a red hook tag at the top for the first 4 s (the on-screen hook from his script),
  giant outlined background words over B-roll (TIME, HUNDREDS, 1 MONTH), a "Stay to the end → the result" progress bar
  when he says it, and for the CTA a "Comment 'AUTOMATE'" pill plus a comment box that types the keyword.

## 4. Metaphor B-roll stills (`templates/still.html`)

- Generate them yourself (Peter wants the visuals generated, not stock he has to find). Prompt pattern: *"Cinematic
  black and white photograph, [one literal object or scene for the word], dramatic side/top light, deep shadows,
  film grain, minimal, no text, no logos"*. For people and places, use *"Cinematic photograph, [West African
  setting], muted desaturated colour grade, documentary feel, no readable text, no logos"*.
- Tools: Figma `generate_image` (vertical 864×1536, uses Peter's Figma AI credits, downloaded from www.figma.com)
  or ElevenLabs `creative_generate_image` (about 190 credits each, 16:9 only, so it renders as a letterboxed band; the
  free plan caps images per day). Tell Peter which credits you used.
- Reusable library: `library/apexcore/broll/` (crowd, clock, runner, shop, tap, chairs, cables, key, notebook,
  wrench, footprints). Reuse them before generating new ones.
- Render each still with `par.sh "templates/still.html#img=<path>&dur=<s>&mode=full|band&dir=in|out|left|right|up&sat=0..1" out/<name> <frames> jpg`.
  The plate adds a slow eased push or drift, grayscale (`sat` keeps some colour for the people shots), contrast 1.08
  and a vignette. Film grain is added once, at the composite.

## 5. Realistic mockups (`templates/phone.html`, `templates/laptop.html`)

- **Phone:** a graphite frame with a dynamic island and status bar, a dark chat UI, a slight 3D turn (rotateY −14°→−4°)
  and push-in, floating over a blurred, darkened B-roll still with a soft blue glow. Messages pop in; an unanswered
  complaint gets a red "Waiting 46:50 · no reply" chip with a live timer, plus "Seen · no one assigned". Always label it
  **"Sample chat · illustration"** on screen, and use generic app styling (no WhatsApp trade dress).
- **Laptop:** a 1000 px laptop with a browser bar, playing frames from a real screen recording
  (`frames=<dir>` of `d0001.jpg…` at 30 fps, `src=<start s>`, optional zoom `z/zx/zy`, `dim=<s>` to dim the
  screen). It sits over a blurred desk still. Label it **"Real n8n workflow · sample data"**. Only real recordings go
  in here.
- Captions over mockups stay at y = 1400. Keep the device above y ≈ 1130.

## 6. Music and sound

- **Music: generate a custom score with ElevenLabs Music** (about 900 credits for 150 s). Prompt pattern: *"Instrumental
  cinematic motivational score for a talking-head business video, N seconds. Opens moody and minimal: soft felt piano
  over a low warm drone… builds with pulsing synth arpeggio, deep sub and restrained hip-hop drums around 0:40… brief
  breakdown with near silence… rises again to a confident peak, ending on a calm resolved piano note. Dark, premium,
  intelligent, hopeful. No vocals, no lyrics, leaves space for a spoken voice."* Check it has no vocals by
  transcribing it with whisper (no segments = clean).
- **Fit it to the cut** with `py/extend_music.py`: measure the bar length (the v4 track was exactly 75 BPM, 3.2 s a
  bar), map the envelope, then repeat whole bars in steady sections so **the drop lands just before the method
  line** and **the outro starts on the takeaway**. Never time-stretch.
- Mix (`compose.py`): voice gets volume 0.7 → high-pass 80 Hz → compressor (3:1). Music gets a gain curve (louder in
  the soft intro and outro, 0.13 in the body) and sidechain ducking (threshold 0.02, ratio 6, attack 15, release 400).
  Then loudnorm −14 LUFS, TP −1.5, **then aresample=48000** (loudnorm outputs 192 kHz). **Target: music 13–17 dB under
  the voice in the busy sections.** Measure it: v4's first mix was only 4–7 dB under.
- SFX (`py/sfx.py`, synthesized, no licences needed): a soft whoosh peaking on every B-roll cut (alternate the pan),
  a low boom on cards, clock ticks on the clock, drips on the tap, notification pings when phone messages appear, an
  alert on the waiting chip, paper rustle on the collage letters, a riser and boom into the end card. Edit the cue
  times for each video.

## 7. Composite (`py/compose.py`)

- Render **audio and video separately**, then mux with `-c:v copy`. In one graph with the heavy overlays, the
  audio timestamps broke (325 s audio on a 169 s video).
- Video: A-roll with a light grade (saturation 0.84, contrast 1.04, slight cool shadows, vignette) → B-roll and
  mockup overlays with `enable=between(t,a,b)` → the alpha caption overlay → grain `noise=alls=5:allf=t` →
  `trim=duration`. Encode the end card separately (exactly 96 frames) and join it with the concat demuxer. A
  filter-graph concat left a 15-frame freeze before the end card.
- Delivery encode: the grain eats bitrate (CRF 18 came out at 866 MB for 2:49). Re-encode with `-preset slow -crf 21
  -maxrate 8M -bufsize 16M -tune grain` (about 170 MB), which is still above what Reels and TikTok re-encode to.

## 8. QC (every time)

- Frame counts: main = pieces × frames, end card = 96, and video and audio durations match.
- Luma check that each card starts on its exact frame (e.g. a card at 6.63 s starts on frame 199).
- A contact sheet every 3.5 s, plus key frames over the real backgrounds: captions clear of the face, mockup labels
  readable, logo as supplied.
- Voice-to-music gap per section (aim for 13–17 dB), integrated loudness about −14 to −15.5 LUFS, peak ≤ −1 dB.
- Say plainly that you can't listen, and ask Peter to play it with sound.

## 9. Deliver

Send the MP4, a beat-sheet notes file, and an asset pack (the stills, the mockup clips, the original and fitted music).
Always include:
- **Post caption** for TikTok and Instagram: a hook line, 2–4 short lines of the idea in his voice, one CTA
  (follow for Part 2 / save this), then the hashtags from his script.
- **Cover**, built from Peter's own footage (he asked for this on 2026-12-12; his own covers use his photo):
  1. Make 1 fps contact sheets of the clips; pick a frame with eye contact, open mouth and a gesture that says the
     title (v4: both palms up, "hold on" for *Don't automate yet*). Check neighbouring frames for sharp hands.
  2. `python tools/py/cutout.py <clip> <seconds> peter_cut.png` (rembg, birefnet-portrait, alpha matting).
  3. Render `tools/templates/cover.html?peter=…&l1=&l2=&key=&sub=&subkey=` at 1080x1920 with deviceScaleFactor 2.
     Layout: headline in the top third (white Montserrat Black italic, key word in a gold box between gold bars),
     a blue-bordered subline pill, Peter full-width so his hands meet the frame edges (never a hard cut-off edge
     mid-frame), a blue rim glow, the honest sample-chat phone *behind* his raised hand, and the bottom band with
     the logo tile exactly as supplied + "APEX CORE BUILDS / YOUR BRAND. PEAK LEVEL.".
  4. Check the Instagram grid crop (centre 1080x1440, y 240–1680): headline, face and phone must all be in it.
  Never a generated face, a real app's logo on the phone, or a fake success state ("Status: tracking") on the cover.
  Still give a **cover prompt** too, for when he wants to generate one himself.
- Flags: length, credits used, which visuals are AI or sample, and the lines left out.

Nothing is posted or scheduled. Peter reviews first.

## 10. Improve next time (backlog)

- Make a second, 60–90 s cut for short-form when the full cut runs past 2 minutes.
- A water-drop animation on the tap still.
- Raise the hook music a little: the generated intro was very quiet under the voice.
- Caption sound: a soft tick on each key-word box was left out of v5. Try it quietly.

## 11. What changed in v5 ("Stop collecting AI tools", 2026-12-12)

- **Bold colourful captions** (section 3b).
- **Several mockup scenes in one page** (`templates/scenes_v5.html#scene=…`): a Saved grid that fills with
  bookmarks and then shows "NOT OPENED"; three customers asking the same question → rows pasted into a sheet; steps
  that sort into "needs a human brain" / "just copy & paste" on his exact words (cue times in the hash: `L1`, `R1`);
  16 tool names flying away → ONE TOOL; a chat drafting a reply; a Mon–Sun tracker → week 2; collector vs builder.
  Every one carries a small "Illustration" / "Sample data" label. Time every pop to the word that triggers it.
- **Split pieces at internal pauses** (`py/split_pauses.py`) before captions: a pause over 0.4 s inside a kept range
  becomes a cut. Give each word to the segment that holds its midpoint, or words get doubled or lost.
- **A second transcription pass with `medium.en`** for names and odd words (it fixed Claude, AUTOMATE, "orders").
- **Level each clip's voice before the mix.** Peter's clips came in between −25.8 and −10.4 LUFS. Measure each clip with
  `ebur128` and apply a per-piece gain in the voice chain (a `volume='if(lt(t,…),…)':eval=frame` step) before the
  compressor and the final loudnorm.
- **Whole-frame pieces.** `py/aroll.py` now rounds every piece to whole frames for both video and audio. Unrounded
  pieces made the A-roll 7 frames longer than the caption timeline, and the captions ran up to 0.29 s early by the end.
  Check sync by transcribing the finished A-roll and comparing word times with `groups.json` (median within ±0.03 s).
  `compose.py` trims the main video with `end_frame`, not `duration`.
- **The end card text matches the video's CTA** (`templates/endcard.html`: v5 = "Pick one tool. Master it." +
  "Comment 'AUTOMATE' ↓"). Don't reuse the last video's end card.
- **Covers:** Peter prefers to make his own covers in ChatGPT from his photo. Lead with a paste-ready ChatGPT cover
  prompt; build one from his frame only when he asks.
