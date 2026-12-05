#!/usr/bin/env python3
"""Adopt Charlie Hills' motion-graphics-skills for Afritech Sports.

Pulls charlie947/motion-graphics-skills at a pinned commit, adds the Afritech header
(source, MIT notice, Afritech notes) to each SKILL.md with a description short enough
for the Claude app (200 characters), bundles brand.md and MOTION.md into each skill's
references/, and writes:

  <repo>/.claude/skills/<name>/        Claude Code loads these in every session here
  skills/motion-graphics/dist/afritech-motion.zip      one plugin for the Claude app
  skills/motion-graphics/dist/skills/<name>.zip        one skill per zip (fallback)

Usage (from the Afritech-Sports-Technology root):
  python3 skills/motion-graphics/build.py                      # build at the pinned commit
  python3 skills/motion-graphics/build.py --commit <sha>       # move to a newer upstream commit
  python3 skills/motion-graphics/build.py --also ../afritech-sports-cv-desk   # also install there

Charlie's instructions stay unchanged below the header line.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path

UPSTREAM = "https://github.com/charlie947/motion-graphics-skills.git"
PINNED = "229022e"
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# Claude app limit: 200 characters. Trigger phrases kept where they fit.
DESC = {
    "brand-intake": "Set up a brand for motion: interview + 3-5 reference frames write brand.md and MOTION.md that every motion skill reads. Use for 'set up my brand', 'brand intake', a new client's look.",
    "motion-brief-writer": "Turn a rough idea for an animated graphic into a precise build brief in the brand. Never invents a figure. Use for 'brief this animation', 'write me a motion brief'.",
    "reference-to-motion": "Break down a reference video for its moves, take the look from a site or moodboard, and write a scene-by-scene motion prompt. Use for 'make me something like this', 'break down this'.",
    "motion-prompt-writer": "Write a full 8-part motion prompt (bar, format, one rule, look, motion, never, self-check, scene) for one short looping graphic in the brand. Use for 'write me a Motion prompt'.",
    "launch-video": "Make a 30-45 s launch video in code: one sentence across scenes, real product screens, slow camera, proof beat, one call to action. Use for 'launch video', 'promo for my product'.",
    "apple-launch-film": "Make an Apple-style Mac launch film in code: menu bar, notch growing into widgets, gradient wallpapers, one caption per scene. Use for 'Apple-style launch', 'keynote-style video'.",
    "vox-explainer": "Make a 30-60 s Vox-style documentary explainer in code: torn paper, halftone, bold condensed type, motion on twos. Use for 'Vox-style video', 'explainer about', 'why does X happen'.",
    "animated-chart": "Make a looping animated chart in code; every value stays exactly as given. Bars to line, count-up, before and after. Use for 'animate my chart', 'make my results move', 'stat animation'.",
    "milestone-reveal": "Make a 12 s looping milestone clip: points drift like a night sky and pull into the real number. Use for 'milestone video', 'celebrate 10k followers', 'number reveal'.",
    "motion-effects": "Build any of 16 premium motion effects (UI, data, type, systems) as an 8 s looping HTML file in the brand, exportable to MP4/GIF. Use for 'chart morph', 'particle logo', 'kinetic type'.",
    "title-sequence-3d": "Make an 8-15 s cinematic 3D title sequence in code with Three.js: a camera moves through a lit scene, then the title lands. Use for '3D intro', 'cinematic opener', 'title sequence'.",
    "model-showdown": "Give one motion brief to three AI models, keep each first try and stack them into one comparison video (16:9 and 9:16). Use for 'compare three models', 'model showdown'.",
    "newsletter-promo": "Turn a newsletter edition or post into a 12-20 s promo clip: hook question, three proof frames, then where to read it. Use for 'promo for my newsletter', 'teaser video'.",
    "loop-cover": "Turn a cover image into a looping GIF where only the named element moves and the seam is measured. Use for 'animated cover', 'make my cover move', 'looping GIF'.",
    "reel-export": "Turn any motion video into a clean 1080 x 1920 Reel or TikTok: safe zones, H.264, yuv420p, bt709, silent track, ffprobe check. Use for 'make this a reel', 'vertical version'.",
}

SPECIFIC = {
    "brand-intake": "Afritech's own brand.md and MOTION.md already exist (repo root of Afritech-Sports-Technology). Do not rerun the interview for Afritech; run it for a client, club, federation or event and save the two files in `brands/<slug>/`. Andrew's five reference frames are still ASK ME in MOTION.md: when they arrive, run Step 3 on them and update the master. In the client files, no Afritech logo, wordmark or end card unless Andrew says yes for that piece (sports clients only, never non-sports work; MOTION.md section 6b).",
    "model-showdown": "Use it for internal tool choices and for posts about how Afritech builds; model names and logos belong to their owners.",
    "newsletter-promo": "For Afritech, the 'edition' is a match report, desk update or LinkedIn post; the call to action is the one in the Four Sentences.",
    "reel-export": "LinkedIn house size stays 1080 x 1350; make the 9:16 version only when the post goes to Reels or TikTok.",
    "apple-launch-film": "The Apple look is borrowed for structure and pace only. Afritech's colours, type and logo come from MOTION.md; no Apple marks.",
    "vox-explainer": "The Vox look is borrowed for method; colours and type come from MOTION.md (Montserrat only: use its 800 weight where the Vox look wants a bold condensed face).",
}

HEADER = """> Source: https://github.com/charlie947/motion-graphics-skills/tree/{commit}/skills/{name} (commit {commit}). MIT License, Copyright (c) 2026 Charlie Hills. Adapted for Afritech Sports: shorter description (the Claude app allows 200 characters), Afritech's brand.md and MOTION.md bundled in references/, and the notes below. The instructions after the line are Charlie's, unchanged.
>
> **Afritech Sports use:** Read brand.md and MOTION.md first: at the repo root in Claude Code, otherwise `references/afritech-brand.md` and `references/afritech-MOTION.md` in this skill. For a client, club, federation or event, use its own pair in `brands/<slug>/` (made with brand-intake): no Afritech end card or branding on client work unless Andrew says yes for that piece, and never on non-sports work (MOTION.md section 6b). Start from the Four Sentences (afritech-four-sentences); on-screen words and any post pass afritech-editor. Facts only from the source (dataset, live page, approved fact list); sample figures say "illustrative" on screen. Ask Andrew which voice, accent and language for any narration. If the Afritech logo file is not to hand, ask him for it.{specific}
>
> **In Claude chat:** where the steps say Claude Code, a terminal, `~/.claude` or opening a browser, use this chat's tools instead (memory, connected apps, a published Claude page). If a step truly needs Claude Code, say so and give Andrew the exact copy-paste prompt for it.
>
> MIT License. Copyright (c) 2026 Charlie Hills. Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files, to deal in the Software without restriction, subject to the inclusion of this copyright notice and this permission notice. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

---

"""


def run(*a, **k):
    return subprocess.run(a, check=True, text=True, capture_output=True, **k).stdout.strip()


def adapt(src: Path, dst: Path, name: str, commit: str):
    shutil.copytree(src, dst)
    md = (dst / "SKILL.md").read_text()
    assert md.startswith("---\n"), name
    _, fm, body = md.split("---\n", 2)
    if len(DESC[name]) > 200:
        sys.exit(f"description too long: {name} ({len(DESC[name])})")
    if "claude" in name or "anthropic" in name:
        sys.exit(f"reserved word in name: {name}")
    spec = SPECIFIC.get(name, "")
    head = HEADER.format(commit=commit, name=name, specific=(" " + spec) if spec else "")
    new = f"---\nname: {name}\ndescription: {json.dumps(DESC[name], ensure_ascii=False)}\n---\n\n" + head + body.lstrip("\n")
    (dst / "SKILL.md").write_text(new)
    ref = dst / "references"
    ref.mkdir(exist_ok=True)
    shutil.copy(ROOT / "brand.md", ref / "afritech-brand.md")
    shutil.copy(ROOT / "MOTION.md", ref / "afritech-MOTION.md")
    shutil.copy(UP / "LICENSE", dst / "LICENSE")


def zipdir(folder: Path, out: Path, arc_root: str):
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(folder.rglob("*")):
            if p.is_file():
                z.write(p, f"{arc_root}/{p.relative_to(folder)}" if arc_root else str(p.relative_to(folder)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", default=PINNED)
    ap.add_argument("--also", action="append", default=[], help="another repo root to install into")
    a = ap.parse_args()

    tmp = Path(tempfile.mkdtemp())
    UP = tmp / "upstream"
    run("git", "clone", "-q", UPSTREAM, str(UP))
    run("git", "-C", str(UP), "checkout", "-q", a.commit)
    commit = run("git", "-C", str(UP), "rev-parse", "--short=7", "HEAD")
    names = sorted(p.name for p in (UP / "skills").iterdir() if (p / "SKILL.md").exists())
    missing = set(names) ^ set(DESC)
    if missing:
        sys.exit(f"upstream skill list changed, update DESC: {sorted(missing)}")

    built = tmp / "built"
    for n in names:
        adapt(UP / "skills" / n, built / n, n, commit)

    for repo in [ROOT] + [Path(x).resolve() for x in a.also]:
        for n in names:
            d = repo / ".claude" / "skills" / n
            if d.exists():
                shutil.rmtree(d)
            shutil.copytree(built / n, d)
        if repo != ROOT:  # the master pair lives here; other repos get copies
            for f in ("brand.md", "MOTION.md"):
                shutil.copy(ROOT / f, repo / f)
        print(f"installed {len(names)} skills into {repo}/.claude/skills")

    dist = HERE / "dist"
    if dist.exists():
        shutil.rmtree(dist)
    plugin = tmp / "plugin"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin" / "plugin.json").write_text(json.dumps({
        "name": "afritech-motion",
        "version": f"1.1.0+{commit}",
        "description": "Afritech Sports motion system: Charlie Hills' 15 motion-graphics skills (MIT) with Afritech's brand.md and MOTION.md bundled.",
        "author": {"name": "Afritech Sports (adapted from Charlie Hills, MIT)"},
        "license": "MIT",
    }, indent=2) + "\n")
    shutil.copytree(built, plugin / "skills")
    zipdir(plugin, dist / "afritech-motion.zip", "")
    for n in names:
        zipdir(built / n, dist / "skills" / f"{n}.zip", n)
    (HERE / "UPSTREAM_COMMIT").write_text(commit + "\n")
    print(f"upstream {commit}; plugin and {len(names)} skill zips in {dist}")
    shutil.rmtree(tmp)
