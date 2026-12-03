# How the run worked: Q157x2_41_157-2_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_41_157-2_205

Page: cote 157-2, scan 205. Written by tools/done.py from out/progress.log, 2026-12-03 18:22:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X03 (none (G05 x1.00)).

## The log

```
2026-12-03 18:17:25 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=11
2026-12-03 18:18:37 UTC  CROP  P01 P01_c01.jpg scan_box=1143,66,1239,119 size=700x386
2026-12-03 18:18:37 UTC  CROP  P02 P02_c01.jpg scan_box=1065,260,1434,361 size=700x192
2026-12-03 18:18:37 UTC  CROP  P03 P03_c01.jpg scan_box=811,436,1115,520 size=700x193
2026-12-03 18:18:37 UTC  CROP  P06 P06_c01.jpg scan_box=439,882,747,1064 size=700x414
2026-12-03 18:18:37 UTC  CROP  P06 P06_c02.jpg scan_box=445,1089,789,1220 size=700x267
2026-12-03 18:18:38 UTC  CROP  P07 P07_c01.jpg scan_box=313,1583,411,1674 size=700x650
2026-12-03 18:18:38 UTC  CROP  P10 P10_c01.jpg scan_box=281,1996,601,2103 size=700x234
2026-12-03 18:18:38 UTC  CROP  P11 P11_c01.jpg scan_box=555,2066,741,2176 size=700x414
2026-12-03 18:19:38 UTC  READINGS  places=7 letters=7 seen_sha256=9ba231237bbdd4eece0bb22f8c0e375bd59f6cb1f8221579335cd05f2fe13677
2026-12-03 18:20:30 UTC  CROP  P06 P06_c03.jpg scan_box=1404,1327,1550,1429 size=700x489 on=G04
2026-12-03 18:20:30 UTC  CROP  X01 X01_c01.jpg scan_box=496,273,629,345 size=700x379 on=G02
2026-12-03 18:20:30 UTC  CROP  X02 X02_c01.jpg scan_box=1076,592,1195,654 size=700x365 on=G02
2026-12-03 18:22:29 UTC  APPLY  places=7 changed=8 page_sha256=d74c055403333e7435ce612aba2c3dac818f201297903883e5993a3cf418fb24 answers_sha256=95b210cf4e10055cea7cd8b24e8fa0fe2b7ad2b6d219603cbdaf015237ab7d2e unknown_commands=0
2026-12-03 18:22:29 UTC  DONE  all conditions hold
```
