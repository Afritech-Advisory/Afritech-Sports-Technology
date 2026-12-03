# MOTION.md: Spring Cleaning Services motion system

Read this file in full before designing, generating or animating anything for Spring
Cleaning Services. Every colour, font, timing and motion value comes from here.
The file sets the look, not the ambition. When Andrew says go all out, go all out.

Built 3 December 2026 with the brand-intake method (Charlie Hills' motion-graphics-skills,
MIT) as a client look under Afritech's motion system. Sources: the v2 site's brand (colours
and fonts typed in the brief) and this website's own build. No reference frames have been
supplied yet. Where the sources could not tell, the line says ASK ME.

ASK ME: 3 to 5 reference frames of motion the owners like (from their own posts or sites
they admire). When they arrive, run brand-intake Step 3 on them and update sections 3 to 5.
Brand colours below win over anything sampled from a frame.

## 0. One look

One master look for everything Spring says: bright, airy grounds, steel blue as the main
colour, pollen gold as the single spark. This is a client look: it never borrows Afritech
navy and green.

## 1. Colours, as hex, and what each is for

| Hex | Role |
|---|---|
| #2f5f8a | Steel blue. Main colour: buttons, icons, the logo tile, motion fills |
| #24507a / #1d4266 | Deep steel. Hover states, big prices, the dark end of gradients |
| #10233a | Navy. Top bar, footer, the dark ground of video frames |
| #15263a | Ink. Headlines and body text on light grounds |
| #ffffff | White. The page ground and card surfaces (Spring's own brand, kept from v2) |
| #f1f6fb / #e3edf6 | Sky tints. Section bands and the light ground of video frames |
| #f2c94c | Pollen gold. The one accent: the sparkle, the "Most popular" tag, the motion edge marker, the key number on dark grounds |
| #fdf5d8 | Gold soft. Pollen and review callouts |
| #1d6b3a on #e7f4ec | Savings. "Save 15%", "You save $35" |

Kept for meaning only: the red error state (#b3261e). No other accents.

## 2. Fonts and type sizes

| Role | Font | Web | Video at 1080 px wide |
|---|---|---|---|
| Hero title | Montserrat 800 | clamp(2rem, 7vw, 3.4rem) | 104 to 120 px, leading 1.05 |
| Section title | Montserrat 800 | clamp(1.6rem, 4.6vw, 2.4rem) | 64 to 72 px |
| Big number (price) | Montserrat 800, tabular | 2.2 to 2.4rem | 180 to 220 px |
| Body and captions | Inter 400 to 600 | 16 to 18 px | 40 to 46 px, 600 |
| Labels | Montserrat 700, upper case, 0.08 em | 0.8rem | 26 px |

Fonts are embedded in every self-contained motion file.

## 3. Timing: how things come in, hold and leave

- **Web entrances:** rise 24 px and fade in over 0.7 s (60 px at video scale). Cards in one
  row stagger by 0.1 s; lines of text in one block stagger by 0.3 s.
- **Numbers:** count to the real value over 0.9 s on first view, 0.45 s on a live change,
  and stop on it exactly. Never count a value that is not a real number ("Free", "$0").
- **Estimate panel:** the button that was pressed grows into the panel over 0.45 s; the
  panel's contents fade in over the last 0.2 s. Closing shrinks it back into the button
  over 0.35 s.
- **Hero:** the headline fills over 1.35 s from 0.15 s after load; the lead line rises
  through a mask from 0.95 s; the owners' picture pushes in 5 % over 9 s.
- **Loops (posts, GIFs):** 8 s. Move 0.0 to 2.2 s, hold to 6.6 s, return by 8.0 s.
  Something small stays alive in the hold.
- **Video frame rate:** 30 fps.

## 4. How things move

- **Easing:** ease-out cubic (cubic-bezier(.33,1,.68,1)) for entrances; ease-in-out cubic
  (cubic-bezier(.65,0,.35,1)) for shape changes and camera moves. Springs only on the
  plan cards. No bounce on prices or facts.
- **One object changing shape** beats a fade: the button becomes the panel; the pill
  becomes the price card.
- **Springs:** the three plan cards fan out of a stack with their own damping. "Every 2
  weeks" (the popular plan) is the least damped and settles last.
- **One clock** in every exported loop: `window.seek(seconds)`, `?render` stops autoplay.
- **Reduced motion:** with prefers-reduced-motion, everything appears in its final state
  at once. No exceptions.

## 5. Texture and finish

Clean and bright: no film grain, no vignette, no light leaks (that is Afritech's finish,
not Spring's). Cards have 18 px corners and soft steel-tinted shadows. The gold sparkle
is the only flourish, and it twinkles only in loops.

## 6. Five things Spring motion must never do

1. Never show a price that the estimate logic would not give. Sample content says "example".
2. Never invent a review, rating, badge, city or service in motion either.
3. Never move text the visitor is reading: entrances finish before anyone could start a line.
4. Never block the page: motion never delays a button, the menu or the estimate.
5. Never run with prefers-reduced-motion on.

## 7. One example, shot by shot, done right

The 8-second "estimate" loop (1080 x 1350, `motion/estimate-loop.html`):
1. 0.0 s: on a sky ground, the logo top left, a steel-blue pill "Get my estimate" in the
   middle of the frame, and the line "A cleaner home, with the owners just a text away."
2. 0.0 to 2.2 s: the pill's shell stretches into a white estimate card. Its label fades
   in the first quarter; a faint outline of the pill stays where it started.
3. The card fills in: "Every 2 weeks · 3 bed / 2 bath", the price counting up to $200,
   and "You save $35 a visit" in the savings green.
4. 2.2 to 6.6 s: the hold. The gold sparkle twinkles and the "Send to the owners by text"
   bar fills.
5. 6.6 to 8.0 s: the card folds back into the pill.
