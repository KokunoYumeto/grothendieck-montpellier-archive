# How the run worked: Q64_16_64_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_16_64_029

Page: cote 64, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:25 UTC.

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
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:23:29 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=11
2026-12-03 16:24:06 UTC  CROP  P04 P04_c01.jpg scan_box=1385,211,1630,297 size=700x246
2026-12-03 16:24:07 UTC  CROP  P05 P05_c01.jpg scan_box=462,309,998,376 size=700x88
2026-12-03 16:24:07 UTC  CROP  P07 P07_c01.jpg scan_box=943,495,1120,554 size=700x233
2026-12-03 16:24:07 UTC  CROP  P08 P08_c01.jpg scan_box=559,676,798,783 size=700x313
2026-12-03 16:24:07 UTC  CROP  P09 P09_c01.jpg scan_box=850,950,1012,1010 size=700x259
2026-12-03 16:24:07 UTC  CROP  P10 P10_c01.jpg scan_box=1040,1596,1280,1655 size=700x172
2026-12-03 16:24:08 UTC  CROP  P11 P11_c01.jpg scan_box=506,1939,1004,2266 size=700x460 on=page.jpg
2026-12-03 16:24:08 UTC  CROP  P11 P11_c02.jpg scan_box=506,2039,678,2243 size=590x700 on=page.jpg
2026-12-03 16:24:47 UTC  READINGS  places=7 letters=14 seen_sha256=2c8fd029fb645e6ab352b8121ed8d170ef4931dae17f79ce879cb62ba4d93201
2026-12-03 16:26:05 UTC  CROP  X01 X01_c01.jpg scan_box=401,779,777,869 size=700x168 on=G03
2026-12-03 16:26:05 UTC  CROP  X02 X02_c01.jpg scan_box=609,1055,1116,1263 size=700x287 on=page.jpg
2026-12-03 16:27:28 UTC  CROP  X03 X03_c01.jpg scan_box=875,1049,1043,1140 size=700x379 on=G04
2026-12-03 16:28:25 UTC  APPLY  places=7 changed=7 page_sha256=475a9ad312120ad50e05f2b23d3eb7d2eb3e1ed977a99df017ea09cc052332e8 answers_sha256=695ebde5485ac8e6393462fdcf861607c495bdc26b00352b49a2e4c8654874c4 unknown_commands=0
2026-12-03 16:28:25 UTC  DONE  all conditions hold
```
