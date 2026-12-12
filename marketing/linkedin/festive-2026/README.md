# LinkedIn festive branding, December 2026

Two complementary looks for Andrew Rukidi's personal profile and the Afritech Sports
company page, built 11 December 2026 from Andrew's Gatekeeper answers 1D 2D 3D 4D 5D.

| | Personal profile (thought leadership) | Company page (business development) |
|---|---|---|
| Who it is for | Scouts, coaches, analysts and club people who listen to Deep Dive Into Soccer | Clubs, academies, agents and federations in African football |
| What they get | A thank-you and the podcast's 2026 milestones | A season's greeting, the 2026 desks and an offer for 2027 |
| Why they believe us | 5,000 plays and downloads by 16 March 2026, 10,000 by 23 September 2026; Spotify for Creators 2026 Wrapped accolades | Live Tournament Desk (FIFA U-17 World Cup Qatar 2026, FIFA Intercontinental Cup 2026) and the CV Desk |
| One action | DM Andrew: "Let's talk 2027 football" | Book a 2027 briefing (page message or andrewrukidi@gmail.com) |
| Greeting | Merry Christmas | Season's greetings |

## Why the banners are still images

LinkedIn does not animate profile or page banners: the personal background takes JPG or
PNG only, and a GIF shows as a still. The Skool "animated cover" idea therefore lives in
the feed (MP4 video with music, plus a silent GIF loop) and in the Featured section, with
a matching still banner on each page.

## Files (out/)

| File | Size | Where it goes | When |
|---|---|---|---|
| personal-banner.png | 1584 x 396 | Profile > background photo | 12 Dec 2026 to 6 Jan 2027 |
| personal-banner-2027.png | 1584 x 396 | Profile > background photo | from 6 Jan 2027 |
| company-banner.png | 1512 x 256 (fits the older 1128 x 191 slot, same shape) | Page > Edit page > Cover image | 12 Dec 2026 to 6 Jan 2027 |
| company-banner-2027.png | 1512 x 256 | Page > Edit page > Cover image | from 6 Jan 2027 |
| personal-featured.png | 1200 x 627 | Profile > Featured > add link (Apple Podcasts) with this image | from 12 Dec 2026 |
| company-featured.png | 1200 x 627 | Page post image or Featured | from 12 Dec 2026 |
| personal-video.mp4 | 1080 x 1350, 17 s, music | Personal post | 12 Dec 2026 |
| company-video.mp4 | 1080 x 1350, 17.5 s, music | Company page post | 12 Dec 2026 |
| *-video-loop.gif | 432 x 540, silent | Comments, DMs, a second post | any time |
| personal-banner-loop.mp4 / .gif | 1584 x 396, 8 s loop (GIF 1056 wide) | Post or Featured; LinkedIn shows only a still banner | from 12 Dec 2026 |
| company-banner-loop.mp4 / .gif | 1512 x 256, 8 s loop (GIF 1008 wide) | Company page post | from 12 Dec 2026 |
| podcast-chart.mp4 / .gif | 1080 x 1350, 8 s loop | Personal post or first comment | from 12 Dec 2026 |
| *-cover.jpg, *-end-card.jpg | 1080 x 1350 | Video thumbnail, stills | with the videos |

Post text and first comments: personal-post.txt, personal-first-comment.txt,
company-post.txt, company-first-comment.txt.

## Sources and credits

- Podcast milestones: Andrew's current LinkedIn banner (5,000 streams and downloads,
  16 March 2026; 10,000 plays and downloads, 23 September 2026). Accolades: his Spotify for
  Creators 2026 Wrapped card (src/assets/wrapped-2026.jpg). Not affiliated with or endorsed by Spotify.
- Desk facts: the live Tournament Desk and CV Desk pages, captured 11 December 2026
  (src/assets/desk.png, cvdesk.png). Not affiliated with or endorsed by FIFA.
- Logo: Andrew's file, 11 December 2026 (src/assets/logo.png). Headshot: cropped from his
  profile photo.
- Music: the instrumental beds already approved for the ICC 2026 MatchIQ analysis films
  (Pixabay Content License, no credit required, so none is shown): "Afrobeat Instrumental
  Summer Groove" by alex-morgan (personal video, personal banner loop, podcast chart) and
  "Afrobeat Afro Summer" by SolarFLEX (company video, company banner loop).
- The night stadium is drawn in code: Unsplash and Pexels block automated downloads, so
  no stock photo was used.

## Christmas look (chosen 11 December 2026)

For the festive season the brand rules are relaxed. Andrew chose look B: one Christmas
red, #C8102E for fills and #FF6B7D for text on navy (6.4:1 contrast). It is used on the label
lines, the chip dots and every third string light; everything else stays navy and blue. The
chips show numbers rather than the Spotify award names (5,000 by March, 10,000 by
September, +100% in 6 months); the Spotify Wrapped card stays, because creators and
fans recognise it. This kit goes on the profile (background photo, and Featured under
About), not in posts. The January 2027 banners stay on the standard brand.

stage.html defaults to look B for every festive piece and to the standard brand for any
piece with 2027 in its name. Add &theme= to the piece name (blank, b or d) to override,
&chips=awards for the award names, &panel=chart for a milestone chart in place of the
Wrapped card. Look D (red, green and gold, warm floodlights, baubles) was the alternative.

## 8-second loops

The banner loops and the podcast chart repeat every 8 seconds with no jump: snow, sway,
twinkle, floodlight flicker and grain all complete whole cycles in 8 s (the LOOP setting in
stage.html), so the render at 0 s and at 8 s is pixel-identical. The chart follows the
animated-chart skill: only the two real values (5,000 and 10,000) are ever shown, the
labels fade in at their final value and never count, the title and axes never move, and the
colours are flat (no gradient, glow or grain). Its loop starts on the hold, so the first
frame, which LinkedIn uses as the poster, shows the full chart. The banner loops keep the
approved banner look, with its glow and vignette. The 8 s music beds are cut from the
same tracks (the chart uses the alex-morgan track from 0:45).

## Rebuild

```
cd src
node render.js still personal-banner ../out/personal-banner.png 3.3
node render.js frames personal-video /tmp/frames-personal 30
./encode.sh /tmp/frames-personal music/personal.m4a ../out/personal-video
```

Pieces: personal-banner, personal-banner-2027, company-banner, company-banner-2027,
personal-featured, company-featured, personal-video, company-video,
personal-banner-loop, company-banner-loop, podcast-chart. Music beds are cut
from the tracks above (both from 0:20, -16 LUFS).
Colours, type and timing follow MOTION.md at the repo root.
