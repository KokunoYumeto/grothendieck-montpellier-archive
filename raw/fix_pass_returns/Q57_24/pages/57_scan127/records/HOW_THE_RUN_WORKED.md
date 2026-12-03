# How the run worked: Q57_24_57_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_24_57_127

Page: cote 57, scan 127. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: P13 (none (G01 x0.85)).

## The log

```
2026-12-03 14:24:17 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=28
2026-12-03 14:25:37 UTC  CROP  P01 P01_c01.jpg scan_box=293,73,482,143 size=700x259
2026-12-03 14:25:37 UTC  CROP  P03 P03_c01.jpg scan_box=979,60,1253,150 size=700x230
2026-12-03 14:25:37 UTC  CROP  P04 P04_c01.jpg scan_box=1249,64,1430,136 size=700x278
2026-12-03 14:25:37 UTC  CROP  P05 P05_c01.jpg scan_box=519,175,592,242 size=700x642
2026-12-03 14:25:37 UTC  CROP  P10 P10_c01.jpg scan_box=1398,246,1631,335 size=700x267
2026-12-03 14:25:38 UTC  CROP  P16 P16_c01.jpg scan_box=674,617,1280,730 size=700x131
2026-12-03 14:25:38 UTC  CROP  P17 P17_c01.jpg scan_box=739,750,914,836 size=700x344
2026-12-03 14:25:38 UTC  CROP  P20 P20_c01.jpg scan_box=945,829,1283,952 size=700x255
2026-12-03 14:25:38 UTC  CROP  P22 P22_c01.jpg scan_box=992,1185,1272,1299 size=700x285
2026-12-03 14:25:38 UTC  CROP  P22 P22_c02.jpg scan_box=1244,1200,1460,1296 size=700x311
2026-12-03 14:25:38 UTC  CROP  P23 P23_c01.jpg scan_box=1039,1295,1453,1385 size=700x152
2026-12-03 14:25:38 UTC  CROP  P24 P24_c01.jpg scan_box=1023,1390,1528,1483 size=700x129
2026-12-03 14:25:39 UTC  CROP  P25 P25_c01.jpg scan_box=1388,1483,1528,1568 size=700x425
2026-12-03 14:25:39 UTC  CROP  P26 P26_c01.jpg scan_box=1111,1650,1625,1739 size=700x121
2026-12-03 14:25:39 UTC  CROP  P26 P26_c02.jpg scan_box=740,1744,1443,1847 size=700x103
2026-12-03 14:25:39 UTC  CROP  P26 P26_c03.jpg scan_box=810,1863,1147,1989 size=700x262
2026-12-03 14:25:39 UTC  CROP  P27 P27_c01.jpg scan_box=96,1670,493,1883 size=700x376
2026-12-03 14:25:39 UTC  CROP  P27 P27_c02.jpg scan_box=90,1846,361,2075 size=700x592
2026-12-03 14:25:39 UTC  CROP  P28 P28_c01.jpg scan_box=438,1996,765,2068 size=700x154
2026-12-03 14:25:40 UTC  CROP  P29 P29_c01.jpg scan_box=37,177,301,420 size=700x644 on=G01
2026-12-03 14:25:40 UTC  CROP  P30 P30_c01.jpg scan_box=65,1110,214,1197 size=700x409 on=G03
2026-12-03 14:25:40 UTC  CROP  P32 P32_c01.jpg scan_box=47,503,734,626 size=700x125 on=G02
2026-12-03 14:25:40 UTC  CROP  P32 P32_c02.jpg scan_box=24,589,293,940 size=536x700
2026-12-03 14:26:48 UTC  CROP  P03 P03_c02.jpg scan_box=1118,62,1168,159 size=361x700
2026-12-03 14:26:48 UTC  CROP  P32 P32_c03.jpg scan_box=47,743,268,864 size=700x383 on=G02
2026-12-03 14:27:34 UTC  READINGS  places=20 letters=39 seen_sha256=3ecf72dbe2b1ca137e677454e610c36d3218627a42cbbfbe1e52e4ca7a60cb86
2026-12-03 14:28:03 UTC  CROP  P20 P20_c02.jpg scan_box=1270,836,1663,951 size=700x205
2026-12-03 14:28:03 UTC  CROP  P30 P30_c02.jpg scan_box=45,492,735,610 size=700x120 on=G02
2026-12-03 14:28:03 UTC  CROP  P32 P32_c04.jpg scan_box=67,1118,209,1192 size=700x365 on=G03
2026-12-03 14:28:03 UTC  CROP  X01 X01_c01.jpg scan_box=818,157,1026,250 size=700x313 on=G01
2026-12-03 14:28:03 UTC  CROP  X02 X02_c01.jpg scan_box=489,332,737,430 size=700x277 on=G01
2026-12-03 14:28:04 UTC  CROP  X03 X03_c01.jpg scan_box=1218,536,1415,625 size=700x316 on=G02
2026-12-03 14:32:08 UTC  APPLY  places=20 changed=17 page_sha256=7f94171d3aac737d943d85a4d08b81299987b1e3fe9f6b428f262b0384af8a22 answers_sha256=954c265d9146df632e296ede11c4b2e7a4214527aff2b789a95a63b4ba93911c unknown_commands=0
2026-12-03 14:32:08 UTC  DONE  all conditions hold
2026-12-03 14:45:24 UTC  DONE  all conditions hold
```
