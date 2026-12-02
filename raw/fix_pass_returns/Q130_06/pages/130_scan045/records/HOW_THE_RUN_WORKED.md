# How the run worked: Q130_06_130_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_06_130_045

Page: cote 130, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:24:42 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=7
2026-12-02 13:26:35 UTC  CROP  P01 P01_c01.jpg scan_box=473,218,811,327 size=700x226
2026-12-02 13:26:35 UTC  CROP  P02 P02_c01.jpg scan_box=456,369,670,485 size=700x379
2026-12-02 13:26:35 UTC  CROP  P02 P02_c02.jpg scan_box=976,369,1303,492 size=700x263
2026-12-02 13:26:35 UTC  CROP  P03 P03_c01.jpg scan_box=310,698,547,782 size=700x248
2026-12-02 13:26:35 UTC  CROP  P04 P04_c01.jpg scan_box=329,805,712,915 size=700x201
2026-12-02 13:26:36 UTC  CROP  P04 P04_c02.jpg scan_box=695,808,1142,915 size=700x168
2026-12-02 13:26:36 UTC  CROP  P04 P04_c03.jpg scan_box=951,910,1354,1381 size=599x700
2026-12-02 13:26:36 UTC  CROP  P04 P04_c04.jpg scan_box=304,1151,930,1453 size=700x338 on=page.jpg
2026-12-02 13:26:36 UTC  CROP  P05 P05_c01.jpg scan_box=53,1444,423,1597 size=700x289 on=page.jpg
2026-12-02 13:26:36 UTC  CROP  P07 P07_c01.jpg scan_box=666,1929,836,2054 size=700x515
2026-12-02 13:28:30 UTC  CROP  X01 X01_c01.jpg scan_box=820,1708,956,1814 size=700x546 on=G02
2026-12-02 13:28:52 UTC  READINGS  places=6 letters=12 seen_sha256=308595fc6e7340c421218216e019270ccc000b355c4c38f9f900ebc8cd53c448
2026-12-02 13:33:47 UTC  APPLY  places=6 changed=6 page_sha256=78ebc841b9016a05f88cb746df358e145396806fae2402e75ff3d5001db889dd answers_sha256=57847fb4dc1d6b9c3046def871030b6471409b86cabd98439b020296482db432 unknown_commands=0
2026-12-02 13:33:47 UTC  DONE  all conditions hold
2026-12-02 13:44:03 UTC  DONE  all conditions hold
```
