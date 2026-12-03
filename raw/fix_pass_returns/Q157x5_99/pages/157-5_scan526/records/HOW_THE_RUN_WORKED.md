# How the run worked: Q157x5_99_157-5_526

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_99_157-5_526

Page: cote 157-5, scan 526. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:04 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=26
2026-12-03 15:40:15 UTC  CROP  P01 P01_c01.jpg scan_box=745,160,1095,240 size=700x160
2026-12-03 15:40:15 UTC  CROP  P02 P02_c01.jpg scan_box=1009,365,1051,426 size=482x700
2026-12-03 15:40:15 UTC  CROP  P04 P04_c01.jpg scan_box=1197,449,1502,522 size=700x168
2026-12-03 15:40:15 UTC  CROP  P10 P10_c01.jpg scan_box=1149,1064,1654,1171 size=700x148
2026-12-03 15:40:16 UTC  CROP  P12 P12_c01.jpg scan_box=707,1316,888,1426 size=700x425 on=G04
2026-12-03 15:40:16 UTC  CROP  P16 P16_c01.jpg scan_box=1451,1486,1557,1591 size=700x693 on=G04
2026-12-03 15:40:16 UTC  CROP  P17 P17_c01.jpg scan_box=808,1687,940,1764 size=700x408 on=G04
2026-12-03 15:40:16 UTC  CROP  P20 P20_c01.jpg scan_box=1252,1783,1383,1890 size=700x572
2026-12-03 15:40:17 UTC  CROP  P24 P24_c01.jpg scan_box=730,2044,934,2154 size=700x377
2026-12-03 15:40:18 UTC  CROP  P25 P25_c01.jpg scan_box=707,2140,1039,2259 size=700x251
2026-12-03 15:40:18 UTC  CROP  P25 P25_c02.jpg scan_box=1006,2113,1365,2289 size=700x343
2026-12-03 15:40:18 UTC  CROP  P25 P25_c03.jpg scan_box=1361,2086,1651,2212 size=700x304
2026-12-03 15:40:19 UTC  CROP  P26 P26_c01.jpg scan_box=872,2249,1164,2341 size=700x221
2026-12-03 15:41:36 UTC  READINGS  places=11 letters=11 seen_sha256=9d59256f3f760314cf98578bad1cf08d2d43ea32a42dc476139635122b06db1a
2026-12-03 15:42:48 UTC  CROP  P10 P10_c02.jpg scan_box=284,1260,434,1368 size=700x504
2026-12-03 15:42:48 UTC  CROP  X01 X01_c01.jpg scan_box=661,1462,1033,1585 size=700x231 on=G04
2026-12-03 15:44:00 UTC  APPLY  places=11 changed=8 page_sha256=bf08c68ee10632b14467d9952068e4bdbde268b419ebb98df45c5d735ffcd415 answers_sha256=20db8da4ce1a423d63bc23ae58b4ab05d61e6e3657c83c87c04567771dec5a97 unknown_commands=0
2026-12-03 15:44:00 UTC  DONE  all conditions hold
2026-12-03 16:04:13 UTC  DONE  all conditions hold
```
