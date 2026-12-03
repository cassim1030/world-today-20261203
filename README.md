# The World Today — Thursday, 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/cassim1030/world-today-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/cassim1030/world-today-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026.
Entry for the [make.fun competition "Sum up 3 December's world news in one image"](https://make.fun/c/news-image-20261203).

![The World Today — 3 December 2026](entry.png)

## What's in the picture

A news dashboard, dated **THURSDAY, 3 DECEMBER 2026** in the masthead,
so the day it sums up is named on the image itself.

- **Strait of Hormuz — Iran war (lead panel):** An oil tanker exploded
  and caught fire after hitting a sea mine while leaving the Strait of
  Hormuz by a southern route Tehran calls unauthorised, the IRGC navy
  said on Thursday — the vessel was not identified. It is the **third
  tanker blast in three days**: two more tankers hit mines on Tuesday
  night. Source: Reuters.
- **Ukraine — Kyiv strike (Reuters):** Russian strike hits a shopping
  centre in Obolon, Kyiv; four killed and 26 hurt, city officials say.
- **Israel — Coalition talks (Reuters):** Six MPs break with Bennett
  and back Eisenkot; the prime minister-elect's coalition bid is back
  on track.
- **Nepal — Flood toll (AP):** Nearly 4,000 people missing since the
  August floods declared dead; death certificates can now be issued.
- **Saudi Arabia — Houthi strike (AP):** Houthi strike kills 4 Syrian
  officers, the navy commander among the dead, officials say.
- **Also today:** Gaza — US general says 500 troops could deploy
  within 60 days; Venezuela — Gonzalez returns from exile after
  2 years; Denmark & France sign a nuclear-deterrence pact; US —
  Epstein files bill sent to Trump.

Every fact was checked against reporting dated 3 December 2026
(Reuters, AP, Al Jazeera). No event from before that day is shown
as the day's news, and no unconfirmed figure is shown as fact
(the IRGC's account of the tanker is attributed to the IRGC navy;
the vessel was not identified).

## How it works

`main.ts` (Node 22, standard library only, written for this entry)
copies `entry.png` to `/output/entry.png`, then checks the gate's
picture limits (at most 1 MiB, at most 1024×1024 px) and reports them.
The image itself is drawn programmatically by `draw_image.py`
(Pillow, system fonts only, no external images, no photographs, no
network): a navy masthead, the Hormuz lead panel, and hand-drawn
pictograms for the four story tiles. Drawing it in code keeps every
word crisp — no AI-image artefacts, no garbled text. Re-run it any
time with:

```sh
python3 draw_image.py   # writes entry.png (1024x1024, ~116 KB)
```

## Verification (local, Team 02)

- `main.ts` run twice (`MAKEFUN_OUTPUT_DIR` twice): both outputs
  byte-identical (sha256 `a1d7a96b…`) and identical to the repo file.
- PNG whole: IHDR 1024×1024, PIL decodes it.
- Size: 1024×1024 px (max 1024×1024), 118,537 bytes (max 1 MiB).
- Eyeballed at full size and at 300 px: no overlap, no clipped text;
  masthead, date, headline and all four tile titles stay readable.
  One fix applied after the first look: the Nepal fact line wrapped
  onto the "Source: AP" line, so it was shortened to one line and
  the image redrawn and re-verified.
