# How the run worked: Q157x2_25_157-2_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_25_157-2_125

Page: cote 157-2, scan 125. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:11 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-03 15:31:20 UTC  CROP  P03 P03_c01.jpg scan_box=1071,601,1234,696 size=700x408
2026-12-03 15:31:20 UTC  CROP  P04 P04_c01.jpg scan_box=768,783,1080,897 size=700x256
2026-12-03 15:31:21 UTC  CROP  P05 P05_c01.jpg scan_box=1141,928,1369,1021 size=700x286
2026-12-03 15:31:21 UTC  CROP  P09 P09_c01.jpg scan_box=1327,1176,1575,1288 size=700x316
2026-12-03 15:31:21 UTC  CROP  P10 P10_c01.jpg scan_box=1141,1336,1402,1441 size=700x282
2026-12-03 15:31:21 UTC  CROP  P17 P17_c01.jpg scan_box=504,2259,675,2328 size=700x282
2026-12-03 15:31:22 UTC  CROP  P18 P18_c01.jpg scan_box=7,259,403,730 size=589x700
2026-12-03 15:32:24 UTC  CROP  P19 P19_c01.jpg scan_box=3,530,611,1101 size=700x657
2026-12-03 15:32:24 UTC  CROP  P19 P19_c02.jpg scan_box=3,957,611,1579 size=684x700
2026-12-03 15:33:29 UTC  CROP  P18 P18_c02.jpg scan_box=155,350,371,530 size=700x583
2026-12-03 15:33:29 UTC  CROP  P19 P19_c03.jpg scan_box=11,905,363,1268 size=679x700
2026-12-03 15:34:33 UTC  READINGS  places=8 letters=8 seen_sha256=df0ab3461fff82cba1c893c49ef86dbc4285bd09f0983f012e0a85c6630032ff
2026-12-03 15:35:56 UTC  CROP  X01 X01_c01.jpg scan_box=167,1415,615,1950 size=586x700 on=page.jpg
2026-12-03 15:38:19 UTC  APPLY  places=8 changed=9 page_sha256=84daf8da0b84375c52480599e63592cf4f38050792ba1ac096e282f65ba4e016 answers_sha256=024823cb7b907a677f199223d3c045947f30f6c0b72a0a71be6ea5ed33f529de unknown_commands=0
2026-12-03 15:38:19 UTC  DONE  all conditions hold
2026-12-03 15:55:29 UTC  DONE  all conditions hold
```
