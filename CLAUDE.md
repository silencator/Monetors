# Brevenue: faceless money explainers (TikTok + YouTube)

**Channel name: Brevenue** (YouTube, handle @Brevenue; said "B Revenue"). The name is a pun on the bee mascot (see "The bee" below).
Profile picture: the **striped B** (an orange Inter ExtraBold "B" with two ink stripes and two small wings), in
`branding/final/` (source: `branding/profile-options/pfp_b.html`, option 3).

This repository makes finance explainers in two formats (see "The two formats"): watchable, enjoyable explainers about money
(why your raise doesn't feel like one, where your paycheck really goes, how compounding works, the tricks
stores, banks and subscriptions use on you). Each video takes one money moment and tells it as a story that
ends on a twist. Read this file before starting any new video, and follow it without asking the person to
explain the workflow or the rules again.

**Scope:** personal finance and money psychology only. Car videos live in `silencator/CarsHp`; don't add them here.
**Look:** exactly the same house style, motion level and pipeline as CarsHp (the person approved it over several
finished videos, including the Volvo video). Only the subject, props and scenes change.
`style-samples/` holds 4 approved-direction sample frames (paycheck torn apart, subscription phone,
two compounding jars, inflation cart and receipt) and their `index.html`.

## The two formats (the person's goal)

- **TikTok: about 1 minute, 4:5 (1080×1350).** The person's choice; keep 4:5, don't switch to 9:16. Same house style,
  layout and pipeline as below.
- **YouTube: long-form only, about 5 minutes, horizontal 16:9 (1920×1080).** No YouTube Shorts for this channel
  (the person wants long videos for the better CPM); don't propose Shorts cut-downs. Same look (paper, ink, one orange accent, Playfair big
  word, rolling counter, faceless figure, bee cameo), laid out for 16:9. Needs a **title and a thumbnail**, made with
  the video. The 16:9 layout and render settings are written down with the first YouTube video.
- **One topic, two scripts.** Each topic is researched once and gets a 5-minute YouTube script and its own 1-minute
  TikTok script (its own hook and payoff, not a trimmed copy). The scenes and drawings are shared between them.
- **The quality bar, for both: no wasted minute.** Someone who gives us 1 or 5 minutes leaves with a purpose: the real
  answer (not vague "it depends"), the numbers that prove it, what is good and what is bad, and one thing to do.
  Before writing, state in one sentence: "After watching, the viewer knows ___ and will ___." If a line doesn't serve
  that, cut it. Real answers only: say what actually works and what doesn't, with sources, never hype.

### YouTube 5-minute structure (on top of the script rules below)
- **Cold open, 0–20 s:** the hook contradiction plus the promise of what they'll know by the end. No intro, no
  "hey guys", no channel name, no "before we start".
- **3–4 acts of about 60–80 s**, each answering one sub-question and ending on a mini-reveal or a question that
  pulls into the next act (an open loop every 45–60 s).
- **The "but" turn about 70% in**, then a **"what to actually do"** act: concrete steps, a line to check, numbers to plug in.
- **Payoff line and a fast ending:** no recap of everything, no long outro. One short identity-based follow line at most.
- Pacing: a new visual beat every 2–3 s (slightly calmer than TikTok, never still); 8–12 mini-scenes.

## The workflow (always in this order)

1. **Ideas.** When asked, propose 5 topics and recommend one. Each topic needs a hook, a breakdown, a twist, a one-line
   payoff and the "after watching, the viewer knows ___ and will ___" sentence. Each must work as both a 5-minute and a 1-minute video.
2. **Script.** Write it in the structure below, with short lines and no target length. The person decides length.
   **The video is always exactly as long as the voiceover they send** (plus about 1 s of hold).
3. **Voiceover.** The person makes it in **ElevenLabs** and sends the MP3. Do **not** clone, pitch-shift or
   re-synthesize voices locally (tried before; rejected as robotic). Use the MP3 exactly as delivered.
4. **Word timings.** Transcribe the MP3 with `faster-whisper` (`small.en`, `word_timestamps=True`) and save `words.json`
   plus `words.js` (`window.WORDS = [...]`, each item `{w, s, e}`).
5. **Line → visual list.** Before drawing, write one physical action per line (finance ideas are abstract:
   inflation = a price tag growing, interest = a snowball or a jar filling, fees = a leaking bucket). No line is
   just text over a background.
6. **Storyboard first.** Render **6 key stills** on one labelled sheet (3×2, timecode + spoken line under each).
   Send it, then **wait for approval or fixes before rendering the full video.** Check 20–30 stills yourself first.
7. **Render** the full MP4 only after approval (with sound effects). Send it, add a row to the video log, commit and push.

## Script rules: "can't stop watching"

1. **Hook in 1–2 s:** a contradiction, never an intro or a plain fact ("You got a raise. You're poorer." ✓).
2. **Story, not list.** No listicles. Beats: **hook → curiosity (remove easy explanations) → question → re-hook
   ("It's not X. Not Y. It's one thing.") → reveal → proof (simple numbers) → unexpected twist → quotable payoff → ending.**
3. **A new reveal every 3–5 s.** Cut any line that adds nothing new.
4. **Spoken rhythm, not chopped lines:** mostly short sentences (about 10 words), mixed with a few longer, flowing
   story sentences, like someone explaining over coffee. One idea per sentence.
5. **Specific numbers**, never vague ("$881 a year", not "a lot").
6. **Talk to "you".**
7. **The "but" turn** about 70% of the way in.
8. **A quotable payoff line** people repeat and share.
9. **Standalone ending, no part 2.** No follow-begging; any follow call is short and identity-based.
10. **Leave the viewer with a tool:** a line on their bill to check, a question to ask, a habit to change.
    Finance videos get saved when they give something usable.
11. **Honest, not advice:** no invented statistics. Check every real figure (inflation, tax rates, interest, prices)
    and tell the person the sources. Frame examples as examples ("say you put in $200 a month at 7%…"),
    show the assumption on screen when it matters, and never tell people to buy a specific stock, coin or product.

## Voice (learned from the reference script the person sent, `reference/youngest-sibling.md`)

That script ("Youngest sibling usually ends up making the most money") got strong attention. Keep what made it work,
drop what made it cringe or untrue:
- **Hook = an identity plus a counter-intuitive claim:** the viewer instantly checks whether it's about them ("careful
  people", "the oldest child", "people who never miss a bill"). It makes people comment.
- **"Most people would expect X. And exactly that is the problem."** Set up the obvious answer, then flip it.
- **Explain the mechanism inside people's heads:** why someone behaves like this, step by step, as a story. This is the
  "learn something" part; it matters more than a pile of numbers. Use 2–3 numbers, only where each one proves a step.
- **Flip a strength into a trap, or a weakness into an advantage.** That's what makes people feel seen and motivated.
- **End by zooming out:** one calm, universal line that holds beyond money.
- **But it must be true.** The reference's claim is not supported by research (Black, Devereux & Salvanes find
  earlier-born children earn slightly more on average). Never state a claim about a group unless research backs it;
  an argument ("it traps careful people") must be clearly reasoned, not dressed up as a statistic.
- **Mix:** mostly "learn something real", sometimes "motivate". Avoid guru tone and over-dramatic wording.

## House style (identical to the approved car channel CarsHp; change it only if the person asks)

- **Format:** 1080×1350 (4:5), 60 fps, 20 Mbps (see Render settings). Length = the voiceover's length plus about 1 s of hold.
- **Background:** warm cream paper, radial gradient `#EEE9E2` (centre) → `#CFC6BA` (edges), soft vignette,
  very light animated grain. No clutter.
- **Colours:** ink `#221d19`, soft ink `#3a332d`, muted labels `#7a7068`, **one accent: orange `#D9772B`**,
  used for key numbers (prices, salaries, totals, percentages, years) only.
- **Top line:** Inter Medium 46px, building **word by word in sync with the voice**. Each word blurs in
  (blur 12→0, y+10→0, about 0.3 s, ease-out). The full line is laid out centred from the start.
- **Big word:** Playfair Display *Italic* 500, 178px (auto-shrink to fit 950px). The key word or number of the
  line, **not** repeated in the top line. Black for words, orange for numbers. Blur 22→0 plus scale 1.06→1 in;
  blur out when replaced.
- **Bottom counter:** spaced-caps label (17px, letter-spacing .32em, muted) plus a big Inter ExtraBold number
  that **rolls** to its value with slight motion blur.
- **Hero object:** a clean, minimal, softly shaded drawing (a paycheck, phone, wallet, receipt, jar of coins, price tag, cart) with a soft shadow.
  No photos, no real footage.
- **Labels on parts:** thin black leader line + dot + spaced-caps label ending in a period ("PAYCHECK.").
- **Icons:** thin line icons in white circles with a soft shadow, spaced-caps caption underneath.
- **Pacing:** a new visual beat every 1–2 seconds, always landing on the spoken word.
- **No static start, no fade-in from empty:** the video must grab attention from frame 1, or people skip.
  The hero is **already fully on screen at t=0** and **already moving** (coins falling, a receipt printing,
  a figure walking, slow push-in). Only the **text** has an entrance transition, starting with the first spoken word.
  Something visibly changes in the first second. Check the stills at t=0 and t=0.5 before sending the storyboard.
- **Clean text, always:** text (labels, captions, badges, counters, big words) must **never touch or overlap**
  objects, lines or other text. Keep clear space around every piece of text. If an object has to pass where a
  label is, fade the label out for that moment. Check this in the stills before sending the storyboard.
- **Brands:** never draw a real company's logo, app icon or card design, or copy real bank statements or
  documents. Draw generic objects (a generic phone app row, a plain card). Saying a company's name in the script is fine.
- **Characters matter more than in the car channel:** money is about people's choices, so the faceless figure
  (head, body, arms, in ink `#3a332d`) is in most scenes: paying, shrugging, pushing a cart, watching a jar fill.

## The bee (brand signature in every video, not the main character)

The channel's mascot is a **bee**: a chunky, faceless bee with an orange body, thick ink stripes, an ink
head and pale wings outlined in ink (draw it exactly as the `bee()` function in
`branding/profile-options/bees.html`). The human figure still carries every story; the bee is the brand signature
(the person wants it in every video, at least once, with its buzz, so people know the account by it).
- **At least once in every video, just the bee itself.** It flies in, moves around freely with its buzz, and flies
  off: about 2 s. Put it where the screen has room for it to roam (the start, a calm middle moment, or the end; in
  lottery-neighbor it loops around the frame during the final camera pull-back and exits right before the last frame).
  No props or actions for it: no honey, no carrying coins, no interacting with the scene (the person's choice).
  Never write a line or a scene around it.
- **Screen-space overlay:** draw it in its own `<svg id="beeov">` above the world (stays sharp over camera blur), driven
  by keyframes `[t, x, y, scale]` with Catmull-Rom (`BEEK`, `crom`, `seekBee` in `lottery-neighbor/index.html`). It
  faces left in `bee()`, so flip it by the sign of its horizontal speed; wings flap with fast rotation; scale about .48.
- **The buzz:** `buzz()` in `lottery-neighbor/sfx/make_sfx.py`, following the same keyframes (louder near the middle
  of the frame), written to its own stem `sfx/bee.wav`. `tools/mix.sh` mixes it separately, its loudest moment
  `BEE_DB=-10` dB under the voice (the SFX normalization would otherwise bury it).
- **Clean text:** it never touches text, labels or the counter and never hides the hero object. While it flies,
  keep its centre lower on screen than y 440 (y > 440) while the top line and big word are on screen.
- Log what it did in the video log's "Devices used" column.

## Motion and storytelling

Same rules and density as CarsHp ("way more graphic motion"): an action on almost every line landing on the
spoken word, nothing ever still, 5–7 mini-scenes in about 60 s (none longer than about 10 s), varied camera moves
(zoom through an object, whip pan, pan up/down, push into a screen, pull back), objects that turn into the next
idea, simple faceless characters, subtle synthesized SFX about −20 to −26 dB under the voice, no music unless asked.
**New devices every video:** check the log and avoid repeating the last video's tricks.

**Bottom counter = the viewer's money.** Label it from their side ("YOU ACTUALLY KEEP", "EVERY YEAR", "THE GAP",
"YOU PAID") and roll it as the story moves. It is the main retention device.

Finance-ready devices (use when they fit, invent new ones too): a paycheck with chunks torn off (tax, rent, prices);
a receipt printing longer and longer; a price tag swinging, struck through, flipping to a new price; a phone list of
subscriptions stacking up; two jars filling at different rates (compounding); a snowball rolling and growing; a
calendar flipping years; a credit-card bill unrolling; a leaking bucket for fees; coins flying from a wallet into a
store, a bank or a screen; a shopping cart with a figure mid-stride; a split-flap board for rates; a pie sliced
into where the money goes; an ATM printing a receipt; a cursor clicking "subscribe".

## Video log (devices used, so they aren't repeated by default)

| Video | Folder | Hero object | Devices used |
|---|---|---|---|
| Your Neighbor Won the Lottery (TikTok, 64.9 s) | `lottery-neighbor/` | two houses on one street (you vs the winner) | Volvo-style world camera gliding across 10 cells, looping back to frame 1; coin rain at t=0; winning ticket; moth from an empty wallet; property line; top-down street map with magnifier and rings; doorstep papers + calendar 1→2; furniture struck out; house growing + SUV + LOAN tags; thought bubble; tape measure; bill stack toppling on "broke"; eyes closing on "nobody"; hidden jar filling under your house (SEEN./UNSEEN.); counter $1,000 → +2.4%; bee once at the end, looping around the frame with its buzz during the pull-back |

Add a row after every finished video.

## Technical setup

- **The pipeline is already in this repo** (copied from CarsHp, identical for both channels): `tools/`
  (render.cjs, mix.sh, make_sfx.py), `assets/fonts/`, `example-motion-video/`, `example-video/`.
- **`style-samples/`** is the finance look the person approved as the direction: `index.html?f=1…4` shows one
  frame each (static mock-ups, not animated); `finance_look_sheet.png` is the 2×2 sheet. Its figures are
  placeholders: the jar numbers assume 7% a year, and the paycheck and grocery numbers are illustrative.

- Each video is a folder (e.g. `raise-poorer/`) with `index.html` (the whole animation is one deterministic
  `seek(t)` function driven by `words.js`, exposing `window.seek`, `window.DUR` and `window.ready`),
  `words.js`/`words.json`, `assets/voice.mp3`, `assets/fonts/` (copy from the repo's `assets/fonts/`:
  Playfair Display Italic woff2; Inter is installed system-wide) and, once made, `assets/mix.wav` (voice + SFX).
- **`example-motion-video/` is the main reference** ("Why MacBooks Cost So Much"): start from this one. It has
  each scene as its own full-frame layer (`.scene`) and a transition list `TR` (`zoom` through a point, `panL`,
  `panU`, `zoomOut`) that moves the outgoing and incoming layers with blur; a push into a screen and pull back
  inside the last scene; a laptop/chip builder, a split-flap board, a pie slicer, a configurator with a cursor.
  Its `sfx/make_sfx.py` has extra generators (drill, riser, hum, scribble). Audio isn't included.
  **Gotcha:** hide inactive scene layers with `display: none`, never `visibility: hidden`: a child with
  `visibility: visible` (set by `set()`) shows through a hidden parent.
- **`example-video/` is the older reference** ("How TikTok Paid Me" from the finance channel): copy its structure
  and helpers (easing `E`, `prog`, `set`, the `TOPS`/`BIGS` text system, the camera that slides between scenes),
  not its visuals. Its audio isn't included.
- Render from inside the video folder:
  `node ../tools/render.cjs stills <dir> t1 t2 …` for stills, and
  `node ../tools/render.cjs video out/<name>_4x5_1080p60.mp4 60` for the MP4 (Playwright screenshots piped into
  FFmpeg; uses `assets/mix.wav` if present, otherwise `assets/voice.mp3`). About 13–20 frames
  per second, so a 75 s video takes about 6 minutes.
- **Audio:** make SFX with `sfx/make_sfx.py`, then run `bash ../tools/mix.sh` from the video folder: voice to
  −14 LUFS, SFX about 22 dB under it (`SFX_DB=-20 … -26` to change), fixed `volume=` gains plus a limiter.
  **Never use FFmpeg `loudnorm`**: in the finance channel it silently dropped the last ~3 s of the voice and the
  person heard nothing at the end. The render adds no loudness filter (`-af apad` only).
- **After every render, check the ending:** transcribe the last 5 s of the MP4 with faster-whisper and confirm the
  final spoken line is there before sending the video.
- 20 Mbps renders are about 150 MB per minute, over GitHub's 100 MB file limit. `out/` and `*.mp4` are in
  `.gitignore`: send the MP4 to the person directly and commit only the project files.
- Python tools (faster-whisper, numpy, soundfile, PIL) go in a venv in the scratchpad; PyTorch's own download
  host is blocked, so install from PyPI.
- The HyperFrames plugin CLI failed in this environment ("Invalid HyperFrames plugin release"), so the plain
  Playwright + FFmpeg pipeline is used instead.

## Render settings (the person's choice)

**1080×1350 (4:5), 60 fps, 20 Mbps** (H.264 `-b:v 20M -maxrate 24M -bufsize 40M`), AAC 256k, −14 LUFS (set in `tools/mix.sh`).

### 4:5 layout (positions on the 1080×1350 stage)
- Top line at top 92px; big word box at top 148px, height 220px, font 178px (auto-fit to 950px).
- Bottom counter at top 1142px, number 84px.
- The hero/scene area is the band between about y 400 and y 1120.
