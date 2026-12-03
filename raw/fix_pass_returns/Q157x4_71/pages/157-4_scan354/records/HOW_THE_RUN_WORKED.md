# How the run worked: Q157x4_71_157-4_354

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_71_157-4_354

Page: cote 157-4, scan 354. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P15 (none (G03 x0.71)).

## The log

```
2026-12-03 15:36:33 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=25
2026-12-03 15:38:06 UTC  CROP  P02 P02_c01.jpg scan_box=1234,171,1590,259 size=700x173
2026-12-03 15:38:06 UTC  CROP  P04 P04_c01.jpg scan_box=1290,261,1616,386 size=700x268
2026-12-03 15:38:07 UTC  CROP  P05 P05_c01.jpg scan_box=1057,368,1155,433 size=700x464
2026-12-03 15:38:07 UTC  CROP  P06 P06_c01.jpg scan_box=1276,340,1557,472 size=700x329
2026-12-03 15:38:08 UTC  CROP  P07 P07_c01.jpg scan_box=1105,570,1569,693 size=700x186
2026-12-03 15:38:08 UTC  CROP  P08 P08_c01.jpg scan_box=392,747,756,859 size=700x215
2026-12-03 15:38:08 UTC  CROP  P09 P09_c01.jpg scan_box=764,1067,1094,1200 size=700x282
2026-12-03 15:38:09 UTC  CROP  P09 P09_c02.jpg scan_box=1413,1045,1635,1139 size=700x296
2026-12-03 15:38:09 UTC  CROP  P12 P12_c01.jpg scan_box=313,1478,758,1582 size=700x164
2026-12-03 15:38:09 UTC  CROP  P16 P16_c01.jpg scan_box=310,1750,964,1911 size=700x172
2026-12-03 15:38:10 UTC  CROP  P17 P17_c01.jpg scan_box=717,1981,874,2065 size=700x375
2026-12-03 15:38:10 UTC  CROP  P19 P19_c01.jpg scan_box=1172,1930,1572,2017 size=700x152
2026-12-03 15:38:10 UTC  CROP  P20 P20_c01.jpg scan_box=877,2081,974,2135 size=700x390
2026-12-03 15:38:10 UTC  CROP  P21 P21_c01.jpg scan_box=1419,2003,1513,2089 size=700x640
2026-12-03 15:38:11 UTC  CROP  P24 P24_c01.jpg scan_box=385,2260,514,2342 size=700x445
2026-12-03 15:38:11 UTC  CROP  P25 P25_c01.jpg scan_box=1100,2256,1248,2333 size=700x364
2026-12-03 15:39:30 UTC  READINGS  places=15 letters=15 seen_sha256=59fe06ae2b7276081a985bc6534fc2408566af4c9e80c4fb10cd54ee05a06264
2026-12-03 15:41:13 UTC  CROP  X01 X01_c01.jpg scan_box=574,1894,661,1977 size=700x668 on=G04
2026-12-03 15:41:13 UTC  CROP  X02 X02_c01.jpg scan_box=1090,2111,1235,2204 size=700x449 on=G04
2026-12-03 15:43:40 UTC  CROP  P03 P03_c01.jpg scan_box=866,295,979,357 size=700x384
2026-12-03 15:43:41 UTC  CROP  X03 X03_c01.jpg scan_box=1030,741,1091,819 size=547x700 on=G02
2026-12-03 15:43:41 UTC  CROP  X04 X04_c01.jpg scan_box=284,1023,411,1103 size=700x441 on=G03
2026-12-03 15:43:41 UTC  CROP  X05 X05_c01.jpg scan_box=915,1343,1009,1422 size=700x588 on=G03
2026-12-03 15:43:42 UTC  CROP  X06 X06_c01.jpg scan_box=754,1568,849,1644 size=700x560 on=G03
2026-12-03 15:45:52 UTC  APPLY  places=15 changed=18 page_sha256=fc55dce9122bb1e8adb066a305d180fb0dd9f2b679af2e99fa21ad401f2c37c3 answers_sha256=86e3b4d617864c65af5698391de769d2eeaee1b5b3cce3c684f24e86ec60e188 unknown_commands=0
2026-12-03 15:45:52 UTC  DONE  all conditions hold
2026-12-03 16:06:18 UTC  DONE  all conditions hold
```
