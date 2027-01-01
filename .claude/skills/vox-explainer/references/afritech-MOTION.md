# MOTION.md: Afritech Sports motion system

Read this file in full before designing, generating or animating anything for
Afritech Sports. Every colour, font, timing and motion value comes from here.
The file sets the look, not the ambition. When Andrew says go all out, go all out.

Built 3 December 2026 with the brand-intake method from Charlie Hills'
motion-graphics-skills (MIT). Colours and type moved on 4 December 2026 to the brand
Andrew settled on 3 December 2026 (logo navy and blue, Montserrat only, no further
palette changes; Gatekeeper answers 2D and 3D). Sources: Andrew's brand decision of
3 December 2026 and the two shipped videos, `marketing/linkedin/u17-tournament-desk-tour/`
and `marketing/linkedin/south-africa-v-kenya/v2/`, read from their code
(`marketing/video-tour-template/stage.html`, `pitch-visualizer/scripts/reel/`).
Where the sources could not tell, the line says ASK ME.

## 0. Which look goes with which job

The two shipped videos hold three looks. Brand-intake's rule is one master look, or a
named look per job:

| Look | Use it for | Ground |
|---|---|---|
| **Master: Afritech navy** | Anything Afritech says about itself: launches, desk and CV tours, milestones, explainers, promos, end cards | Logo navy #041448, or tint #EEF1F7 for light frames |
| **Event skin** | A tournament or client deliverable (e.g. the U-17 tour in FIFA maroon and lime). Built from that client's own brand-intake in `brands/<slug>/`. No Afritech logo, wordmark or end card unless Andrew says yes for that piece (sports clients only; see section 6b). When he does, they stay in Afritech colours | The event's or client's colours |
| **Analysis** | Pitch-visualizer match reels: broadcast clip above, 3D pitch below | Logo navy #041448 (the SA v Kenya reel used a near-black ground; new reels move to logo navy) |

ASK ME: Andrew's five reference frames of motion he admires. When they arrive, run
brand-intake Step 3 on them and fold what they add into sections 3 to 5 here. Brand
colours below win over anything sampled from a frame.

## 1. Colours, as hex, and what each is for

| Hex | Role |
|---|---|
| #041448 | Afritech logo navy. Main colour and every dark ground: headlines on light grounds, the wordmark, dark frames. Never plain black |
| #006CD2 | Afritech blue. The one accent: buttons, the active state, the number that matters, progress, shapes and lines on navy |
| #EEF1F7 | Page tint. Light grounds. Never plain white |
| #E4EAF3 | Card tint. Cards and panels on a light ground |
| #E6F0FA | Blue band. Callout strips and chips on a light ground |
| #0059AD | Blue text on light tints (6.1:1 on #EEF1F7) |
| #7DB8F2 | Blue text on navy (8.4:1 on #041448). #006CD2 is never text on navy: it is only 3.4:1 |
| #FFFFFF | Only as text on a blue button (5.2:1 on #006CD2) |

Surfaces on a navy ground (cards, panels, hover states) are white at 6 to 10 % opacity
with a 1 px line of white at 12 %, since the main navy and the dark ground are now the
same colour.

Colours kept for meaning, not decoration: chart series, the red error and loss state,
amber "to fill" markers, and the pitch-visualizer heat and threat palette (magenta to
yellow heat, xT and xG tags) in Analysis reels. No orange, teal, gold or green accents. No further palette changes (Andrew, 3 Dec 2026).
All text passes WCAG AA against its ground.

## 2. Fonts and type sizes

At 1080 px wide (1080 x 1350 LinkedIn portrait is the house size). Montserrat is the
only typeface (never Inter); the weights do the work. Montserrat sets wider than the old
condensed display face, so titles run a step smaller than before:

| Role | Font | Size and weight |
|---|---|---|
| Hero title | Montserrat | 84 to 104 px, 800, tight leading (0.98) |
| Section or chapter title | Montserrat | 52 to 64 px, 700 |
| Big number | Montserrat | 120 to 180 px, 800, tabular figures |
| Body and captions | Montserrat | 38 to 44 px, 600, burned in, word by word |
| Labels, timestamps, data tags | Montserrat | 22 to 26 px, 600, upper case, letter spacing 0.08 em, tabular figures |

Montserrat (SIL Open Font License 1.1) is embedded in every self-contained file. Every visual carries the Afritech logo. "Afritech Sports" is always set in
the brand colours and font.

## 3. Timing: how things come in, hold and leave

- **Frame rate:** 30 fps for every export. Film grain steps at 24 fps for a handmade feel.
- **Voice leads.** Under narration, every move lands on the word the voice is saying
  (cue by spoken word, as `cue(scene, word)` does in stage.html). Without a voice,
  use Charlie's 8-second loop: move 0.0 to 2.2 s, hold to 6.6 s, return by 8.0 s.
- **Cold open:** 2.4 s of picture before the voice starts.
- **In:** text rises 60 px and fades in over 0.7 s; lines in a block stagger by 0.3 to 0.35 s.
- **Hold:** a line stays until the voice has finished it; a chapter card holds about 2 s.
- **Out:** fades over 0.4 to 0.6 s, or crossfades into the next scene over 0.5 s.
- **Highlights:** a box draws in over 0.35 s with a 6 % scale settle, and switches off
  0.3 s before the next one. Reset every frame so none is left on.
- **Length:** under two minutes for a tour, 12 to 20 s for a promo, 8 s for a loop.

## 4. How things move

- **Easing:** ease-in-out cubic for camera moves and scrolls; ease-out cubic for
  entrances. No bounce, no elastic overshoot on facts or numbers.
- **One clock:** every frame is computed from time alone, with `window.seek(seconds)`,
  so a frame renders the same on every run.
- **Camera:** slow push-ins (up to 16 % over a scene), scroll keyframes on page captures,
  tilt-down on full-bleed photos. The camera follows the action the voice describes.
- **Cuts:** light leak swept across each cut (peak opacity 0.45, about 0.9 s).
- **Numbers:** count up to the real value and stop on it exactly. A progress ring or
  bar fills to the same value.
- **Handmade finish:** film grain, a soft vignette, letterbox bars that open over the
  first 1.5 s.

## 5. Texture and finish

Subtle film grain and vignette on every frame. Cards have soft shadows and 18 to 24 px
corner radii. Pill chips for one-line takeaways. Burned-in captions with the key word in
blue (#7DB8F2 on navy), because most LinkedIn video plays on mute. Every video ships
with its title-loop GIF and end-card still.

## 6. Five things Afritech motion must never do

1. Never show a fact, score, scorer, figure or player name that is not in the source
   (dataset, live page or approved fact list). Sample figures carry "illustrative" on screen.
2. Never use plain black or plain white grounds, or orange, teal, gold or green accents.
3. Never end Afritech's own videos without the Afritech logo end card and one action (for example
   "Message us"). A client's video ends on the client's own card (section 6b).
4. Never use a voice, accent or language Andrew has not chosen for that video.
5. Never use footage or event images without the owner's credit on screen and the
   "Not affiliated with or endorsed by <owner>" line on the end card.

Moving scenes (1 January 2027): only scenes with no real people may be animated from a still. Make a 5-second test before the full length. A camera push, pan or tilt over a real photo is still fine; the people in it never move.

## 6b. Afritech branding on client work (Andrew, 5 Dec 2026)

1. Non-sports clients (for example Spring Cleaning Services, a cleaning company): never any Afritech
   logo, wordmark, end card or "made by Afritech" line, anywhere in the video, Reel, loop or page.
   The video ends on the client's own card: their logo, their one action, their contact details.
2. Sports clients (clubs, federations, events): no Afritech branding by default. Ask Andrew first,
   per piece, as a question card marked "Needs your OK:". Add it only after his yes. Never assume it.
3. Afritech's own work (launches, desk and CV tours, milestones, promos) always keeps the Afritech
   end card (section 6, item 3).

## 7. One example, shot by shot, done right

The U-17 Tournament Desk tour (103 s, 1080 x 1350, 30 fps):
1. 0 to 2.4 s: the event poster pushes in under letterbox bars; no voice yet.
2. The title rises line by line: "Africa's ten in Qatar. Seen first." with the reader
   line "For clubs, agents and federations scouting Africa's young players" and a
   progress ring filling to 10/48.
3. The page capture slides up into a card; a chapter card ("01 THE DESK") holds about 2 s.
4. Each chapter scrolls the real page to the section the voice names; a highlight box
   lands on the exact result as the word is spoken (Senegal 9-0 Cuba).
5. A real reader quote, no name, on a dimmed ground.
6. End card: logo, "Recruiting at the U-17 World Cup?", one button "Message us",
   the contact line, the deadline and the not-affiliated line.
In the master look, the same structure runs on logo navy #041448 with blue #006CD2 as the only accent.
