# How the run worked: Q29_03_29_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_03_29_044

Page: cote 29, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:03 UTC  PLACES  places=8 pictures=4 his=1 placed_by_map=8
2026-12-03 15:16:00 UTC  CROP  P01 P01_c01.jpg scan_box=257,106,425,205 size=700x413
2026-12-03 15:16:00 UTC  CROP  P02 P02_c01.jpg scan_box=1058,190,1263,264 size=700x253
2026-12-03 15:16:00 UTC  CROP  P03 P03_c01.jpg scan_box=184,295,557,394 size=700x186
2026-12-03 15:16:01 UTC  CROP  P03 P03_c02.jpg scan_box=1311,1142,1498,1253 size=700x416
2026-12-03 15:16:01 UTC  CROP  P03 P03_c03.jpg scan_box=230,466,882,564 size=700x105
2026-12-03 15:16:01 UTC  CROP  P04 P04_c01.jpg scan_box=265,1296,543,1406 size=700x277
2026-12-03 15:16:01 UTC  CROP  P05 P05_c01.jpg scan_box=382,1650,556,1747 size=700x390
2026-12-03 15:16:01 UTC  CROP  P06 P06_c01.jpg scan_box=244,1750,402,1844 size=700x416
2026-12-03 15:16:02 UTC  CROP  P07 P07_c01.jpg scan_box=907,1893,1146,2009 size=700x340
2026-12-03 15:16:02 UTC  CROP  P08 P08_c01.jpg scan_box=976,2018,1106,2088 size=700x377
2026-12-03 15:17:09 UTC  READINGS  places=8 letters=16 seen_sha256=54fa3158bd903fd1a92b59898f9afabeca3fd290c5dfee5405656010470a0498
2026-12-03 15:18:07 UTC  CROP  P03 P03_c04.jpg scan_box=352,382,617,480 size=700x259
2026-12-03 15:18:08 UTC  CROP  P03 P03_c05.jpg scan_box=228,1042,773,1166 size=700x159
2026-12-03 15:18:08 UTC  CROP  P03 P03_c06.jpg scan_box=939,680,1291,779 size=700x197
2026-12-03 15:19:58 UTC  APPLY  places=8 changed=5 page_sha256=01ff5f5c908e4afbd9688a75837f256d60fce05249f2042389559c671217689f answers_sha256=a7938fd8ddf3e07eab3c7418fd36a382794ec14d3d378c05d0137782ab1eac06 unknown_commands=0
2026-12-03 15:19:58 UTC  DONE  all conditions hold
```
