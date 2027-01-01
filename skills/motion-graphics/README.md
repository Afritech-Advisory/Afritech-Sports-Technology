# Afritech motion system (Charlie Hills' motion-graphics-skills, adopted)

**For:** whoever builds an Afritech video, reel, loop or animated graphic, in Claude Code
or the Claude app. **You get:** 15 motion skills that read Afritech's brand.md and
MOTION.md before they animate anything, so every build comes out in the Afritech look,
or in a client's own look when the job calls for it. **Why trust it:** it is Charlie Hills'
public pack ([charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills),
MIT), pinned to commit `229022e`, with his instructions unchanged. **Do this:** say what you
want ("make a milestone video for 1,000 followers", "build the chart morph with these
numbers") and the right skill loads itself.

## What runs automatically

| Where | How it loads |
|---|---|
| Claude Code, this repo | `.claude/skills/` (15 skills) + the read-first rule in `.claude/CLAUDE.md` |
| Claude Code, afritech-sports-cv-desk | Same 15 skills, copies of brand.md and MOTION.md, same read-first rule |
| Claude app (chat, Duet) | `dist/afritech-motion.zip`, uploaded once as a plugin (steps below) |
| Existing Afritech tools | afritech-pitch-graphics and `marketing/video-tour-template` read MOTION.md first |

## The skills, in the order you use them

| Stage | Skill | Afritech use |
|---|---|---|
| Set up | brand-intake | Afritech's pair exists. Run it per client, club, federation or event into `brands/<slug>/` |
| Plan | motion-brief-writer, reference-to-motion, motion-prompt-writer | Brief a reel; borrow a big brand's moves without copying the brand |
| Launch | launch-video, apple-launch-film | Desk, CV desk or MatchIQ launches |
| Explain | vox-explainer, animated-chart, milestone-reveal, motion-effects | Match numbers, desk results, follower milestones, 16 premium effects |
| Open | title-sequence-3d | Cinematic opener for a tournament video |
| Compare | model-showdown | How Afritech builds: one brief, three models |
| Promote | newsletter-promo, loop-cover, reel-export | Post promos, title-loop GIFs, 9:16 versions |

## Install in the Claude app (once)

1. Download [`dist/afritech-motion.zip`](dist/afritech-motion.zip) from this repo.
2. Claude app sidebar → **Plugins** → **Upload a plugin**.
3. Pick `afritech-motion.zip`, check the Preview shows 15 skills, click the upload button at the bottom.
4. If the plugin upload is refused, upload the single-skill zips in `dist/skills/` the same way, starting with `brand-intake.zip`.

## Update to Charlie's latest

```bash
python3 skills/motion-graphics/build.py --commit <new-sha> --also ../afritech-sports-cv-desk
```

The build stops if Charlie adds or removes a skill, so a new one gets its 200-character
description in `DESC` first. Change brand.md or MOTION.md at the repo root, then rerun the
build so every skill's `references/` copy and the zips match. `UPSTREAM_COMMIT` records
the commit in use. Re-upload the plugin zip to the Claude app after each update.

**Before you upload a rebuilt plugin:** the copy installed in the Claude app is newer than this
one (1.3.2). Don't upload `dist/afritech-motion.zip` over it. Add the change to the installed
copy instead.

## Client and event looks

See [`../../brands/README.md`](../../brands/README.md).

## Licence

MIT License, Copyright (c) 2026 Charlie Hills. Each skill folder carries the LICENSE file.
The Afritech notes, brand.md and MOTION.md are Afritech Sports'.
