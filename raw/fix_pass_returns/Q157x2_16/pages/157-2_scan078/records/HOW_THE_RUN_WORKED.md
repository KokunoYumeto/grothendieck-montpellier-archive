# How the run worked: Q157x2_16_157-2_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_16_157-2_078

Page: cote 157-2, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:45 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:36:15 UTC  CROP  P01 P01_c01.jpg scan_box=266,125,972,257 size=700x131
2026-12-03 15:36:15 UTC  CROP  P04 P04_c01.jpg scan_box=1213,695,1355,757 size=700x306
2026-12-03 15:36:16 UTC  CROP  P07 P07_c01.jpg scan_box=1231,950,1360,1013 size=700x342
2026-12-03 15:36:16 UTC  CROP  P08 P08_c01.jpg scan_box=1556,979,1668,1059 size=700x500
2026-12-03 15:36:16 UTC  CROP  P09 P09_c01.jpg scan_box=599,1132,746,1255 size=700x586
2026-12-03 15:36:17 UTC  CROP  P09 P09_c02.jpg scan_box=951,1236,1088,1376 size=685x700
2026-12-03 15:36:17 UTC  CROP  P11 P11_c01.jpg scan_box=738,1552,886,1633 size=700x383
2026-12-03 15:36:17 UTC  CROP  P13 P13_c01.jpg scan_box=1079,1617,1155,1688 size=700x654
2026-12-03 15:36:17 UTC  CROP  P16 P16_c01.jpg scan_box=778,1903,936,2021 size=700x523
2026-12-03 15:36:18 UTC  CROP  P18 P18_c01.jpg scan_box=1426,2064,1642,2173 size=700x353
2026-12-03 15:37:34 UTC  READINGS  places=9 letters=9 seen_sha256=e96ddf6c7bce41ce5641b663704838fec654aa12477a059b5c729702661fa1b0
2026-12-03 15:38:30 UTC  CROP  P07 P07_c02.jpg scan_box=952,969,1075,1031 size=700x353
2026-12-03 15:40:34 UTC  APPLY  places=9 changed=6 page_sha256=674103a40a4bfca91afc332d8af4099c92cc4a09deae21b6c02c10c57b020091 answers_sha256=668b5bb836b387c609717f4bd34ec86bd2b2d062d89d403f81cd1cde52c4d05e unknown_commands=0
2026-12-03 15:40:34 UTC  DONE  all conditions hold
2026-12-03 16:08:06 UTC  DONE  all conditions hold
```
