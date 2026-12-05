---
name: animated-chart
description: "Make a looping animated chart in code; every value stays exactly as given. Bars to line, count-up, before and after. Use for 'animate my chart', 'make my results move', 'stat animation'."
---

> Source: https://github.com/charlie947/motion-graphics-skills/tree/229022e/skills/animated-chart (commit 229022e). MIT License, Copyright (c) 2026 Charlie Hills. Adapted for Afritech Sports: shorter description (the Claude app allows 200 characters), Afritech's brand.md and MOTION.md bundled in references/, and the notes below. The instructions after the line are Charlie's, unchanged.
>
> **Afritech Sports use:** Read brand.md and MOTION.md first: at the repo root in Claude Code, otherwise `references/afritech-brand.md` and `references/afritech-MOTION.md` in this skill. For a client, club, federation or event, use its own pair in `brands/<slug>/` (made with brand-intake): no Afritech end card or branding on client work unless Andrew says yes for that piece, and never on non-sports work (MOTION.md section 6b). Start from the Four Sentences (afritech-four-sentences); on-screen words and any post pass afritech-editor. Facts only from the source (dataset, live page, approved fact list); sample figures say "illustrative" on screen. Ask Andrew which voice, accent and language for any narration. If the Afritech logo file is not to hand, ask him for it.
>
> **In Claude chat:** where the steps say Claude Code, a terminal, `~/.claude` or opening a browser, use this chat's tools instead (memory, connected apps, a published Claude page). If a step truly needs Claude Code, say so and give Andrew the exact copy-paste prompt for it.
>
> MIT License. Copyright (c) 2026 Charlie Hills. Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files, to deal in the Software without restriction, subject to the inclusion of this copyright notice and this permission notice. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

---

# Animated chart, built in code

Three prompts from a blank page: build it, make it look again, export it.

**Before you start:** read `brand.md` and `MOTION.md` if they exist. If not, run `brand-intake` first, or ask for hex codes, a font and a logo file. Never call a result on-brand without them.

## Step 1: Ask for the numbers, then wait

The title, the labels, the exact values, and whether they are real results or sample data. Sample data gets an "Illustrative data" label on every frame. Never round, reformat or add a number.

## Prompt 1: build it

```
I want one animated graphic for a LinkedIn post. Build it as a single HTML file I can open in my browser.

Title: "[TITLE]". [If sample data: keep "Illustrative data" visible.]
Values: [LABEL 1: VALUE 1], [LABEL 2: VALUE 2], ...

The motion has four states:
1. Start: [what it looks like first].
2. Change: [the one thing that moves]. Nothing fades out and gets replaced.
3. Hold: the finished chart, with [the headline value] labelled.
4. Return: it eases back to the start, so the loop has no jump.

Timing: 8 seconds in total. About 2 seconds for the change, 4 holding, 1.5 to return.

Look: background [BG], text [TEXT], accent [ACCENT], [FONT]. No external fonts or images. No gradients, no glow, no bouncing.

Size: 1080 x 1350 pixels.

Rules for the build:
- Work out every frame from the time alone. Add window.seek(seconds).
- The title, labels and axis never move. Only the chart changes.
- The last frame must match the first frame exactly.

After you build it, take screenshots at 0, 1, 2, 4 and 7 seconds. Check them for overlapping text or anything cut off. Fix what you find and tell me what you changed.
```

## Prompt 2: make it look again

```
Inspect the five captured frames and the loop boundary. Check that the values stay the same, labels are readable, nothing overlaps, and each element appears only when it should. Report only problems you actually observe. Fix any you find, preserve the earlier version, and capture the same frames again. If no problems are found, say so and do not invent a revision.
```

## Prompt 3: export it

```
Now turn this into a video and a GIF I can post. Use tools already on this computer. If you need something that is not installed, stop and tell me what it is before you install anything. Give me an MP4 (1080 x 1350, 8 seconds) and a GIF that loops forever. Then show me three frames from the finished GIF so I can check it came out right.
```
