# Afritech Sports: working rule for this repo

Before writing or changing any page, card, dashboard or text in this repo, read
the Afritech Four Sentences (the afritech-four-sentences skill and the
afritech-four-sentences memory file):

1. Who this is for
2. What they get
3. Why they'd believe us
4. The one action we want them to take

Every page's first screen must pass the stranger test: someone outside football
can say who it's for and what to do next. If they would ask "so what do you
actually do?", rewrite before publishing.

When work here shows a sharper way to say one of the four sentences for this
repo's reader, put it to Andrew as a lettered Gatekeeper question. Don't change
the master yourself.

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

## Andrew decides (Andrew, 13 Dec 2026, "I am the boss")
- Andrew makes the calls on content, tools, order of work and what goes live. Where a choice is open, ask him a Gatekeeper question; don't decide it yourself.
- A template he shares is there to take its ideas, its thought process and its visualisation. Build on them; don't replace them with your own approach.
- Nothing goes on LinkedIn while the work behind it isn't ready. New published content waits in a pull request until he has seen it and merged it.

## Professional standard, no shortcuts (Andrew, 13 Dec 2026, applies to every Afritech repo)
In his words: "we're running a professional outfit here and not a unit in the hood so the standards that have been set and systems that we have developed cannot be ignored, sidestepped or can hallucinations etc be allowed out ... if Claude can't make it then ask Gemini or ChatGPT to do it and send it rather than doing a 3/10 pdf carousel for my LinkedIn pages."
- **Standards and systems are followed, never sidestepped:** every rule, skill, template and check already set applies in full. If one can't be met, stop and say so; don't ship around it.
- **No hallucinations go out:** every fact, number, name and claim comes from a checked source. Anything unconfirmed stays out.
- **Below standard never ships:** if Claude can't make a deliverable to the set standard (for example a LinkedIn PDF carousel to Andrew's template), the work goes to Gemini or ChatGPT and their result is sent instead of a weak one.
