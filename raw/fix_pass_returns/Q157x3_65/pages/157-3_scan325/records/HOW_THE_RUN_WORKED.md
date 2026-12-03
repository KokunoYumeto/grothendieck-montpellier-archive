# How the run worked: Q157x3_65_157-3_325

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_65_157-3_325

Page: cote 157-3, scan 325. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:01 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=4
2026-12-03 20:13:07 UTC  CROP  P01 P01_c01.jpg scan_box=590,589,849,711 size=700x330
2026-12-03 20:13:07 UTC  CROP  P02 P02_c01.jpg scan_box=1080,580,1314,674 size=700x281
2026-12-03 20:13:07 UTC  CROP  P03 P03_c01.jpg scan_box=1314,576,1486,663 size=700x354
2026-12-03 20:13:08 UTC  CROP  P01 P01_c02.jpg scan_box=183,103,853,359 size=700x267 on=page.jpg
2026-12-03 20:13:08 UTC  CROP  P01 P01_c03.jpg scan_box=797,103,1483,343 size=700x245 on=page.jpg
2026-12-03 20:13:14 UTC  READINGS  places=3 letters=3 seen_sha256=75f5a21589ad9212a2e212e9155508793f7c15623b3c9213bf74d6b5ead99e10
2026-12-03 20:13:28 UTC  APPLY  places=3 changed=3 page_sha256=fed11c157f9c20aaaf83ed6ce0645a869035dbfd5b458753a617faad53d50a4a answers_sha256=3d4ee0cd7f122c24b018922565085fdfbe19a69d44dbae9bbd325885ce430fe7 unknown_commands=0
2026-12-03 20:13:28 UTC  DONE  all conditions hold
2026-12-03 20:14:58 UTC  DONE  all conditions hold
```
