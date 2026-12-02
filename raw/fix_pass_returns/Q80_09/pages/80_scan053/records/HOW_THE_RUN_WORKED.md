# How the run worked: Q80_09_80_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_09_80_053

Page: cote 80, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:26 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=39
2026-12-02 11:49:46 UTC  CROP  P01 P01_c01.jpg scan_box=343,23,646,168 size=700x335
2026-12-02 11:49:46 UTC  CROP  P02 P02_c01.jpg scan_box=424,170,649,274 size=700x324
2026-12-02 11:49:47 UTC  CROP  P03 P03_c01.jpg scan_box=701,176,825,250 size=700x418
2026-12-02 11:49:47 UTC  CROP  P05 P05_c01.jpg scan_box=538,282,798,389 size=700x288
2026-12-02 11:49:47 UTC  CROP  P06 P06_c01.jpg scan_box=719,368,921,474 size=700x367
2026-12-02 11:49:47 UTC  CROP  P09 P09_c01.jpg scan_box=418,536,902,670 size=700x194
2026-12-02 11:49:47 UTC  CROP  P10 P10_c01.jpg scan_box=1063,576,1341,681 size=700x264
2026-12-02 11:49:48 UTC  CROP  P11 P11_c01.jpg scan_box=498,721,645,815 size=700x448
2026-12-02 11:49:48 UTC  CROP  P12 P12_c01.jpg scan_box=903,640,1171,760 size=700x313
2026-12-02 11:49:48 UTC  CROP  P16 P16_c01.jpg scan_box=578,1016,784,1108 size=700x313
2026-12-02 11:49:48 UTC  CROP  P17 P17_c01.jpg scan_box=214,1138,390,1259 size=700x481
2026-12-02 11:49:48 UTC  CROP  P18 P18_c01.jpg scan_box=493,1081,976,1252 size=700x248
2026-12-02 11:49:49 UTC  CROP  P20 P20_c01.jpg scan_box=433,1326,654,1436 size=700x348
2026-12-02 11:49:49 UTC  CROP  P22 P22_c01.jpg scan_box=969,1256,1221,1383 size=700x353
2026-12-02 11:49:49 UTC  CROP  P23 P23_c01.jpg scan_box=723,1393,859,1489 size=700x494
2026-12-02 11:49:49 UTC  CROP  P24 P24_c01.jpg scan_box=909,1379,1032,1469 size=700x512
2026-12-02 11:49:49 UTC  CROP  P26 P26_c01.jpg scan_box=591,1464,844,1588 size=700x343
2026-12-02 11:49:50 UTC  CROP  P28 P28_c01.jpg scan_box=1162,1482,1414,1576 size=700x261
2026-12-02 11:49:50 UTC  CROP  P32 P32_c01.jpg scan_box=477,2065,718,2157 size=700x267
2026-12-02 11:49:50 UTC  CROP  P33 P33_c01.jpg scan_box=794,2110,1079,2205 size=700x233
2026-12-02 11:49:50 UTC  CROP  P34 P34_c01.jpg scan_box=524,2200,657,2266 size=700x347
2026-12-02 11:49:50 UTC  CROP  P35 P35_c01.jpg scan_box=642,2236,841,2306 size=700x246
2026-12-02 11:49:51 UTC  CROP  P38 P38_c01.jpg scan_box=1094,2279,1184,2333 size=700x420
2026-12-02 11:49:51 UTC  CROP  P40 P40_c01.jpg scan_box=7,564,279,1042 size=398x700 on=page.jpg
2026-12-02 11:50:58 UTC  CROP  P35 P35_c02.jpg scan_box=676,2213,795,2288 size=700x441
2026-12-02 11:50:58 UTC  CROP  P40 P40_c02.jpg scan_box=171,445,414,780 size=508x700 on=page.jpg
2026-12-02 11:51:58 UTC  READINGS  places=24 letters=46 seen_sha256=5bcd86d1c750d49c7f91ae6b5fa3bbfb68403e81f4aab68c349719fdf34c9f53
2026-12-02 11:55:27 UTC  APPLY  places=24 changed=7 page_sha256=6f6059ab8a21aa7d3c4b1c67576aa6aef787c16e602852b96bd2ca1079dc32ab answers_sha256=9ae7063e7025c6edd13985171c4e00a5d83cef05549460a91dddeb7f10364900 unknown_commands=0
2026-12-02 11:55:27 UTC  DONE  all conditions hold
2026-12-02 12:12:56 UTC  DONE  all conditions hold
```
