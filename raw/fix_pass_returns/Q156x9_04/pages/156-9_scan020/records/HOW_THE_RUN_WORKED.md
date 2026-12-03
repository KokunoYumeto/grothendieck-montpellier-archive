# How the run worked: Q156x9_04_156-9_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_04_156-9_020

Page: cote 156-9, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 12:39:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:18:53 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=15
2026-12-03 12:20:05 UTC  CROP  P02 P02_c01.jpg scan_box=524,170,722,261 size=700x322
2026-12-03 12:20:05 UTC  CROP  P02 P02_c02.jpg scan_box=1195,180,1487,365 size=700x443
2026-12-03 12:20:05 UTC  CROP  P03 P03_c01.jpg scan_box=626,470,1043,629 size=700x267
2026-12-03 12:20:06 UTC  CROP  P03 P03_c02.jpg scan_box=1172,529,1497,653 size=700x267
2026-12-03 12:20:06 UTC  CROP  P03 P03_c03.jpg scan_box=1164,654,1362,742 size=700x311
2026-12-03 12:20:06 UTC  CROP  P04 P04_c01.jpg scan_box=226,925,542,1014 size=700x197
2026-12-03 12:20:06 UTC  CROP  P04 P04_c02.jpg scan_box=263,1029,620,1141 size=700x220
2026-12-03 12:20:06 UTC  CROP  P05 P05_c01.jpg scan_box=1436,1183,1529,1243 size=700x452
2026-12-03 12:20:06 UTC  CROP  P07 P07_c01.jpg scan_box=273,1365,809,1454 size=700x116
2026-12-03 12:20:07 UTC  CROP  P07 P07_c02.jpg scan_box=1114,1501,1611,1655 size=700x217
2026-12-03 12:20:07 UTC  CROP  P08 P08_c01.jpg scan_box=877,1799,1282,1897 size=700x169
2026-12-03 12:20:07 UTC  CROP  P10 P10_c01.jpg scan_box=1390,1944,1587,2045 size=700x359
2026-12-03 12:20:07 UTC  CROP  P11 P11_c01.jpg scan_box=1124,2037,1406,2108 size=700x176
2026-12-03 12:20:07 UTC  CROP  P12 P12_c01.jpg scan_box=261,2140,532,2228 size=700x227
2026-12-03 12:20:08 UTC  CROP  P14 P14_c01.jpg scan_box=620,2176,786,2266 size=700x380
2026-12-03 12:20:08 UTC  CROP  P14 P14_c02.jpg scan_box=1177,2159,1653,2237 size=700x115
2026-12-03 12:20:08 UTC  CROP  P16 P16_c01.jpg scan_box=39,1889,291,2197 size=573x700 on=page.jpg
2026-12-03 12:20:08 UTC  CROP  P16 P16_c02.jpg scan_box=131,1682,331,1973 size=481x700 on=page.jpg
2026-12-03 12:20:08 UTC  CROP  P16 P16_c03.jpg scan_box=183,1435,383,1750 size=444x700 on=page.jpg
2026-12-03 12:21:48 UTC  READINGS  places=15 letters=30 seen_sha256=d05407c2958e40a1f81644ce684a5e22fef9f20e5579ac6e00fdbcebebfb4b62
2026-12-03 12:23:11 UTC  CROP  P03 P03_c04.jpg scan_box=1299,460,1571,592 size=700x340
2026-12-03 12:23:12 UTC  CROP  P07 P07_c03.jpg scan_box=254,1468,366,1611 size=548x700
2026-12-03 12:25:37 UTC  CROP  X01 X01_c01.jpg scan_box=545,2122,894,2207 size=700x170 on=G06
2026-12-03 12:27:41 UTC  APPLY  places=15 changed=9 page_sha256=13054ada8f665b8b2662e428f10647cac573dd49ea77eb37ae4950a88a22cd93 answers_sha256=db60918c60db55ed9759b2a13df0f6702497d0454b3fc3b5c5fe8f0a85064f82 unknown_commands=0
2026-12-03 12:27:42 UTC  DONE  all conditions hold
2026-12-03 12:39:00 UTC  DONE  all conditions hold
```
