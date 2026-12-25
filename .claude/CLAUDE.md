# Afritech Sports: working rules for this repo

## Afritech Sports, every repository (short form, Andrew's yes 24 Dec 2026)
- Andrew decides on content, tools, order of work and what goes live. Where a choice is open, ask him a lettered Gatekeeper question; don't decide it yourself.
- A template he shares is there for its ideas, its thought process and its visualisation. Build on it; don't replace it with your own approach.
- New published content waits in a pull request until he has seen it and merged it. Nothing goes on LinkedIn while the work behind it isn't ready.
- Every rule, skill, template and check already set applies in full. If one can't be met, stop and say so; don't ship around it.
- Every fact, number, name and claim comes from a checked source. Anything unconfirmed stays out.
- If Claude can't make a deliverable to the set standard (for example a LinkedIn PDF carousel to his template), the work goes to Gemini or ChatGPT and their result is sent. Nothing weak ships.
- Before writing or changing any page, card, dashboard or text, read the Four Sentences (the afritech-four-sentences skill and memory file): who it's for, what they get, why they'd believe us, the one action. Every page's first screen passes the stranger test: someone outside football can say who it's for and what to do next. If not, rewrite before publishing. There is no fixed set: ask Andrew for the four sentences on every task as lettered Gatekeeper questions, and his answers are the sentences for that piece (question 22A, 25 Dec 2026). A sharper sentence, or a change to the standard itself, also goes to him as a lettered Gatekeeper question.

## Motion system (3 Dec 2026)

Before designing, generating or animating anything, read MOTION.md in full.

Every colour, font, timing and motion value comes from that file.

The file sets the look, not the ambition. When I say go all out, go all out.

If something I ask for is not covered there, ask me rather than choosing for yourself.

When you have finished, check your own frames against MOTION.md, fix what fails, and only then show me.

- The block above is Charlie Hills' read-first rule from brand-intake (charlie947/motion-graphics-skills, MIT), word for word.
- Brand (settled by Andrew on 3 Dec 2026, no further palette changes): logo navy #041448, blue #006CD2, Montserrat only (never Inter), the Afritech logo on every visual. Tints, text colours and contrast are in MOTION.md section 1.
- brand.md and MOTION.md at this repo's root are the Afritech master. A client, club, federation or event gets its own pair in `brands/<slug>/` (brand-intake). Afritech branding on client work: never on non-sports work; on a sports client's piece only after Andrew's yes for that piece (MOTION.md section 6b).
- The 15 motion skills live in `.claude/skills/` and load in every Claude Code session here. Rebuild or update them with `python3 skills/motion-graphics/build.py --also ../afritech-sports-cv-desk` (see `skills/motion-graphics/README.md`). Never edit the copies in `.claude/skills/` by hand.
- afritech-pitch-graphics and `marketing/video-tour-template` read MOTION.md first. Where an older file disagrees with MOTION.md, MOTION.md wins.
