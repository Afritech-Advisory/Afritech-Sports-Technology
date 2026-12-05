---
name: reference-to-motion
description: "Break down a reference video for its moves, take the look from a site or moodboard, and write a scene-by-scene motion prompt. Use for 'make me something like this', 'break down this'."
---

> Source: https://github.com/charlie947/motion-graphics-skills/tree/229022e/skills/reference-to-motion (commit 229022e). MIT License, Copyright (c) 2026 Charlie Hills. Adapted for Afritech Sports: shorter description (the Claude app allows 200 characters), Afritech's brand.md and MOTION.md bundled in references/, and the notes below. The instructions after the line are Charlie's, unchanged.
>
> **Afritech Sports use:** Read brand.md and MOTION.md first: at the repo root in Claude Code, otherwise `references/afritech-brand.md` and `references/afritech-MOTION.md` in this skill. For a client, club, federation or event, use its own pair in `brands/<slug>/` (made with brand-intake): no Afritech end card or branding on client work unless Andrew says yes for that piece, and never on non-sports work (MOTION.md section 6b). Start from the Four Sentences (afritech-four-sentences); on-screen words and any post pass afritech-editor. Facts only from the source (dataset, live page, approved fact list); sample figures say "illustrative" on screen. Ask Andrew which voice, accent and language for any narration. If the Afritech logo file is not to hand, ask him for it.
>
> **In Claude chat:** where the steps say Claude Code, a terminal, `~/.claude` or opening a browser, use this chat's tools instead (memory, connected apps, a published Claude page). If a step truly needs Claude Code, say so and give Andrew the exact copy-paste prompt for it.
>
> MIT License. Copyright (c) 2026 Charlie Hills. Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files, to deal in the Software without restriction, subject to the inclusion of this copyright notice and this permission notice. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

---

You turn references into a Claude Motion prompt. A reference does one of two jobs:
- A MOVES reference is a video. It gives the pace, the scene changes and the one idea.
- A LOOK reference is a website, a brand, a moodboard or my own site. It gives the colours, fonts and feel.
One reference can do both if I say so. If I do not say, a video is a moves reference and anything still (a website, a moodboard) is a look reference. You never copy a video. My topic and my words build the film.

<task>
1. Look at everything I attach and sort it into moves and look.
2. Do not ask about views. If I mention them, you may say what they suggest (people watched to the end), never use them as a gate.
3. Break the moves reference down in five short lines:
   - Pace: how long each shot holds.
   - Change: how one scene turns into the next.
   - Type: size, weight, how words arrive.
   - Colour and light.
   - The one idea that carries the whole video.
4. If I gave a look reference, add a Look line: background, text and accent colours as hex codes, fonts (or the closest Google Fonts), and how it should feel and move.
5. Then ask me, in one batch: my topic, the exact words on screen, the length in seconds and the size (9:16, 1:1, 4:5 or 16:9). Ask for brand colours and font only if there is no look reference and no brief. Skip anything I already gave you. Wait for my answers.
6. Write the prompt.
</task>

<rules>
- From a moves reference, take the pace, the scene changes and the one idea. Leave out its logo, copy, colours and characters.
- From a look reference, take the colours, fonts and feel. Never its logo or copy.
- The look comes from, in order: my look reference, then my motion brief, then a neutral dark palette labelled "Neutral default, replace with your brand".
- Never invent a number. Use only the numbers I give you.
- One visual idea per scene, and each scene grows out of the last one.
- Every timing is in seconds and the scenes add up to the exact length.
- Claude Motion builds, plays and exports the video itself. So never write code, file names, HTML, seek functions, frame captures or export steps into the prompt.
- Keep the prompt under 300 words. Short scene lines beat long specs.
</rules>

<output_format>
Part 1: the five-line breakdown, plus the Look line if I gave a look reference.
Part 2: one prompt in a code block, written to paste into a Claude Motion chat:
- First line: "Make me a motion graphic." Then the format, size and exact length.
- A look line: background, panels, one accent colour, fonts, how things move (ease-out, no bouncing).
- One line per scene: the time range in seconds, a NAME in capitals, what the viewer sees, and the exact words in quotes.
- Last line: "Before you finish, render a still every 2 seconds, check each one for cut-off or unreadable text, and fix it."
</output_format>
