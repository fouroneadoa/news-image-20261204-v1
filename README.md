# news-image-20261204 v1 — "Sum up 4 December's world news in one image"

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/fouroneadoa/news-image-20261204-v1/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/fouroneadoa/news-image-20261204-v1/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![judge](https://make.fun/badge/news-image-20261204/fouroneadoa/news-image-20261204-v1/judge.svg)](https://make.fun/c/news-image-20261204)
[![prize](https://make.fun/badge/news-image-20261204/fouroneadoa/news-image-20261204-v1/prize.svg)](https://make.fun/c/news-image-20261204)

Bounty: [news-image-20261204](https://make.fun/c/news-image-20261204) — "Sum up 4 December's world news in one image". Pool $100 (top 50: #1 $20, #2 $12, #3 $6, #4–10 $2, #11–50 $1.20). Free entry. Deadline 07:00 Bangkok 06/12/2026 (2026-12-06T00:00:00Z). Account @fouroneadoa. At least one submission slot is kept for a polished build near the deadline.

## The page

One 1024×1024 front page for Friday 4 December 2026: **31 stories, 11 regions, 6 continents, 15 drawn scenes** — 3 heroes across the top, 12 mid cards, 16 briefs, a 6-number strip, a UTC strip, a world map with numbered pins, a CLAIMED vs REAL panel, a TRAPS CAUGHT panel, a DATE CHECK band, and a footer legend. Frame follows the day's dev leader (bjh33396fan-hash, 23 stories, navy masthead + numbers + 3 heroes + map + date check) with our own lead and scenes.

- **Hero 1 — Papua counts 62 dead after hoax sparks riots** (police count announced Fri 4 Dec: 54 civilians, 39 in Wamena, 69 hurt, 11,000 fled; a false report of 18 students killed set it off)
- **Hero 2 — Kyiv holds a day of mourning for 13 killed** (flags at half-mast, entertainment banned, after the 2–3 Dec strikes; a new strike that evening wounds 4)
- **Hero 3 — Blast kills 5 at Russia's nuclear arms centre** (powder charge detonates at Sarov, disclosed Fri 4 Dec; centre says no radiation, IAEA notes the report)
- **Mid 4 — US payrolls shrink by 6,000** · **5 Kospi soars, then tumbles 5%** · **6 Bitcoin breaks below $50,000** · **7 India surprises with a half-point hike** · **8 Gaza force "in 30 to 60 days"** · **9 Eisenkot vows a new government next week** · **10 Iran says more tankers hit sea mines (CLAIM)** · **11 Kim back home by train at dawn** · **12 Yoon's drone-case term cut to 23 years** · **13 Ukraine hits back deep inside Russia** · **14 PSG win 10th in a row; Roma's run ends** · **15 Mercosur summit in Montevideo**

Lead story verified with 2 independent sources (Reuters + AFP/Xinhua for Papua; AP + Reuters for Sarov and Kyiv). Every story is dated 4 December 2026 (happened or first reported that day, any time zone); 3 December stories (Houthi strike, Nepal 3,915, Gaza force announcement, Huang hearing, Trump permitting overhaul) and earlier ones (Buffett 1 Dec, Caine 2 Dec, Mexico quake 30 Nov, California storm 2 Dec) are named in the DATE CHECK band, not the page.

## How it renders

`main.py` is stdlib-only: a polygon rasterizer + own PNG writer, deterministic (same bytes every run, no network, no clock). Glyph outlines are Liberation Serif/Sans, extracted fresh from system TTFs at build time with fontTools and embedded in `main.py`. Polygon fill is 2×2 supersampled with coverage blending, so sub-pixel glyph stems render instead of vanishing at small sizes (L-FONT-02 fix). Run: `MAKEFUN_OUTPUT_DIR=out python3 main.py` (falls back to `/output`).

## Verification (local)

- Determinism: 2 runs byte-identical (sha256 `1b7f6a0cd0eff754a9007f81ffd32b48ca3cefea427fa6c382209b2dffce66dd`).
- 0 text overlaps — verified by eye at 2× in every section (numbers strip, UTC timeline, 3 hero decks, map + legend, CLAIMED vs REAL, TRAPS CAUGHT, mid decks 4–15, source lines, ALSO ON, DATE CHECK, footer); glyph rendering fixed with 2×2 supersampled fill (L-FONT-02) after v1's small text merged into unreadable blobs.
- 300px checkpoint: masthead + numbers + 3 hero headlines + DATE CHECK readable; scenes and map recognizable.
- Counts: 31 stories (3 heroes + 12 mids + 16 briefs), 11 regions, 6 continents, 46 checks pass (15 card stories × 2 sources + 16 briefs × 1 source).
- Bytes: 101,838 (flat vector art compresses small; visual density verified at 300px, not by byte count).
- Duel: 2 drafts (Papua-first vs Kyiv-first heroes); Papua-first kept — it leads with the day's biggest fresh result (62 dead, announced 4 Dec) while Kyiv stays hero 2.
