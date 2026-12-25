# Match analysis film: method

How Afritech Sports makes a coaching film from original match video. Look, colour, type and motion come from [MOTION.md](../../MOTION.md). Worked example: South Africa 2-2 Kenya, 13 November 2026.

## Two film shapes
1. **One goal, one question** (about 100 s): a real clip, count the defenders, the first defender, the far side, the answer in 3D, after the pass, the goal and its replay, two lessons, one action.
2. **Pattern film** (about 160 s, plus a 60 s cut): one idea seen in several moments, a pattern map, what the team did well, a training drill in 3D, from the clip to a one-page report, the offer, the end card. The cut keeps the hook, the promise, two or three moments and the end card, and its chapter numbers restart at 1.

## Graphic layers, one at a time
Team shape and line distances · shaded space (nearest player) · passing options open or closed · numbers up or down · pressing and cover · pattern map of repeats · drill on a 3D pitch.

## Full tag set
Technical, tactical, physical, cognitive, scanning, communication, shaded space, distance. Each card carries one label: **SEEN** (visible in the picture), **MEASURED** (from the pitch lines) or **COACH'S READING** (opinion). `v6/code/tags.py` writes the matching tag sheet.

## Evidence rules
- Match the footage, the date and the team sheet before naming anyone. A team sheet from another date has different starters.
- Check head direction picture by picture before any scanning claim. "His back is turned" was wrong once.
- Positions are good to about 1 m, so new films show whole metres. Say it on screen.
- Count a pattern in the highlights only, and never word it as a full-match rate. Check each repeat: "same side, same man" can be true while "same target" is false.
- Count every player in the picture before writing "2 v 6", and say "outfield players in the picture".
- A player who cannot be identified stays unnamed. Note it in the delivery message.
- Say what learners will do, and never that they will build 3D rebuilds or automatic measuring.

## Layout rules
- Labels 28 px or more on a 1920 px picture. Credits, footage label and end-card lines about 40 px, so they read on a phone held upright.
- Zooming in cuts the broadcaster's scoreboard and logo. Cover the top 130 px with a navy strip that carries the chapter, clock, footage credit and error, or show the full picture.
- Tags, badges and cards never sit on a player who is being discussed or counted. Look at the frame where the camera has moved most, not only the first frame.
- Cards sit low on empty grass and finish above the bottom edge. A caption never touches a label.
- Every map or table carries "How to read" and a source line.
- End a replay before the broadcaster's next shot. Check the last ten pictures one by one.
- End card: both logos when there is a partner, dates, one action, "Produced by Afritech Sports Technology and Innovation Group Limited", and the "not affiliated" line for the broadcaster and federations. No phone or email on films.
- Shade in blues. Red over grass turns brown.
- The file may be interlaced. Split the fields and slow motion gets 60 real pictures a second.

## Checks before release
1. Voice against picture, line by line: no gap.
2. Live match sound against the original video: no gap.
3. Loudness about -14.5 LUFS, true peak under -1 dB, 1920 x 1080, 30 pictures a second.
4. Every name, number, date and distance traced to a source that was opened.
5. A checker who did not make the film marks the finished file. Any change to the file means a new check.
