# How the run worked: Q156x7_21_156-7_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_21_156-7_111

Page: cote 156-7, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 12:04:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:00:40 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-03 12:01:21 UTC  CROP  P01 P01_c01.jpg scan_box=549,323,737,402 size=700x294
2026-12-03 12:01:21 UTC  CROP  P02 P02_c01.jpg scan_box=801,420,1100,526 size=700x248
2026-12-03 12:01:21 UTC  CROP  P02 P02_c02.jpg scan_box=1114,417,1436,523 size=700x230
2026-12-03 12:01:22 UTC  CROP  P03 P03_c01.jpg scan_box=987,616,1240,683 size=700x185
2026-12-03 12:01:22 UTC  CROP  P04 P04_c01.jpg scan_box=552,716,742,795 size=700x291
2026-12-03 12:01:22 UTC  CROP  P05 P05_c01.jpg scan_box=1269,663,1671,761 size=700x171
2026-12-03 12:01:22 UTC  CROP  P06 P06_c01.jpg scan_box=791,960,1030,1050 size=700x264
2026-12-03 12:01:22 UTC  CROP  P06 P06_c02.jpg scan_box=1074,955,1291,1040 size=700x274
2026-12-03 12:01:22 UTC  CROP  P07 P07_c01.jpg scan_box=1163,1071,1291,1155 size=700x459
2026-12-03 12:01:23 UTC  CROP  P08 P08_c01.jpg scan_box=558,1185,792,1302 size=700x350
2026-12-03 12:01:23 UTC  CROP  P09 P09_c01.jpg scan_box=847,1318,959,1406 size=700x550
2026-12-03 12:01:23 UTC  CROP  P10 P10_c01.jpg scan_box=292,1485,501,1594 size=700x365
2026-12-03 12:01:23 UTC  CROP  P10 P10_c02.jpg scan_box=789,1442,1374,1556 size=700x136
2026-12-03 12:01:23 UTC  CROP  P11 P11_c01.jpg scan_box=416,1708,611,1808 size=700x359
2026-12-03 12:01:24 UTC  CROP  P12 P12_c01.jpg scan_box=708,1782,917,1890 size=700x362
2026-12-03 12:01:24 UTC  CROP  P12 P12_c02.jpg scan_box=1089,1750,1385,1905 size=700x367
2026-12-03 12:01:24 UTC  CROP  P13 P13_c01.jpg scan_box=292,1976,465,2085 size=700x441
2026-12-03 12:01:24 UTC  CROP  P15 P15_c01.jpg scan_box=877,1983,1141,2065 size=700x217
2026-12-03 12:01:24 UTC  CROP  P16 P16_c01.jpg scan_box=1464,2036,1629,2123 size=700x369
2026-12-03 12:01:24 UTC  CROP  P17 P17_c01.jpg scan_box=292,2168,895,2299 size=700x152
2026-12-03 12:02:31 UTC  READINGS  places=16 letters=28 seen_sha256=f30c8b38cd368426f19c061b09c5a8643e5b6c9effccbd0cd930e8ab32570ae2
2026-12-03 12:03:22 UTC  CROP  X01 X01_c01.jpg scan_box=620,621,705,696 size=700x618 on=G02
2026-12-03 12:04:28 UTC  APPLY  places=16 changed=13 page_sha256=1eb82454a8fefdac1bc9a41ab36ad080f8205658d61b08ee7b8e6d6d3f3d2b42 answers_sha256=54cd6888388bed69b0bde99ec14fec10083f7dbceabf9b3e44d263482c5a7bd1 unknown_commands=0
2026-12-03 12:04:28 UTC  DONE  all conditions hold
```
