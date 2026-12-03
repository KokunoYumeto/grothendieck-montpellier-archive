# How the run worked: Q157x3_27_157-3_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_27_157-3_136

Page: cote 157-3, scan 136. Written by tools/done.py from out/progress.log, 2026-12-03 18:31:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:21 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-03 18:26:15 UTC  CROP  P01 P01_c01.jpg scan_box=254,166,483,269 size=700x315
2026-12-03 18:26:15 UTC  CROP  P01 P01_c02.jpg scan_box=491,446,724,555 size=700x327
2026-12-03 18:26:15 UTC  CROP  P03 P03_c01.jpg scan_box=475,1249,559,1361 size=525x700
2026-12-03 18:26:15 UTC  CROP  P04 P04_c01.jpg scan_box=730,1300,928,1403 size=700x364
2026-12-03 18:26:15 UTC  CROP  P04 P04_c02.jpg scan_box=898,1276,1542,1379 size=700x112
2026-12-03 18:26:15 UTC  CROP  P06 P06_c01.jpg scan_box=918,1351,1155,1456 size=700x310
2026-12-03 18:26:16 UTC  CROP  P08 P08_c01.jpg scan_box=558,1822,954,1940 size=700x209
2026-12-03 18:26:16 UTC  CROP  P09 P09_c01.jpg scan_box=1102,1945,1527,2075 size=700x214
2026-12-03 18:26:16 UTC  CROP  P11 P11_c01.jpg scan_box=1432,2052,1571,2159 size=700x539
2026-12-03 18:26:16 UTC  CROP  P13 P13_c01.jpg scan_box=632,2224,919,2341 size=700x285
2026-12-03 18:27:43 UTC  READINGS  places=8 letters=8 seen_sha256=a76369ac73fae8c95b12048f186976807b5774870492e364c13a09b3da39e7e8
2026-12-03 18:31:01 UTC  APPLY  places=8 changed=6 page_sha256=538a21e45a711a215f960f5e96c0225a2c06670a01bb1814b8d16b4ebae1c698 answers_sha256=20d0bb5a9c3c5eac0085487ca9108110c8e604437d5649471cf36e31cb66ffaa unknown_commands=0
2026-12-03 18:31:01 UTC  DONE  all conditions hold
2026-12-03 18:31:17 UTC  DONE  all conditions hold
```
