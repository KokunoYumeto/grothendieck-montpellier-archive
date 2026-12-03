# How the run worked: Q123_02_123_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_02_123_013

Page: cote 123, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 19:11:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:06:13 UTC  PLACES  places=23 pictures=5 his=6 placed_by_map=32
2026-12-03 19:06:52 UTC  CROP  P02 P02_c01.jpg scan_box=808,280,1025,352 size=700x232
2026-12-03 19:06:52 UTC  CROP  P03 P03_c01.jpg scan_box=605,453,705,512 size=700x413
2026-12-03 19:06:52 UTC  CROP  P04 P04_c01.jpg scan_box=726,432,1244,498 size=700x89
2026-12-03 19:06:52 UTC  CROP  P05 P05_c01.jpg scan_box=532,514,1043,585 size=700x97
2026-12-03 19:06:53 UTC  CROP  P05 P05_c02.jpg scan_box=1036,489,1242,585 size=700x326
2026-12-03 19:06:53 UTC  CROP  P05 P05_c03.jpg scan_box=1074,571,1603,641 size=700x93
2026-12-03 19:06:53 UTC  CROP  P06 P06_c01.jpg scan_box=249,612,316,661 size=700x512
2026-12-03 19:06:53 UTC  CROP  P09 P09_c01.jpg scan_box=604,768,771,824 size=700x235
2026-12-03 19:06:53 UTC  CROP  P10 P10_c01.jpg scan_box=1149,726,1384,787 size=700x182
2026-12-03 19:06:53 UTC  CROP  P12 P12_c01.jpg scan_box=474,927,817,1002 size=700x153
2026-12-03 19:06:54 UTC  CROP  P13 P13_c01.jpg scan_box=869,877,1635,969 size=700x84
2026-12-03 19:06:54 UTC  CROP  P14 P14_c01.jpg scan_box=471,1013,839,1083 size=700x133
2026-12-03 19:06:54 UTC  CROP  P15 P15_c01.jpg scan_box=1130,967,1556,1066 size=700x163
2026-12-03 19:06:54 UTC  CROP  P16 P16_c01.jpg scan_box=211,1088,450,1195 size=700x313
2026-12-03 19:06:54 UTC  CROP  P18 P18_c01.jpg scan_box=712,1190,1085,1268 size=700x146
2026-12-03 19:06:54 UTC  CROP  P19 P19_c01.jpg scan_box=262,1379,521,1454 size=700x203
2026-12-03 19:06:54 UTC  CROP  P20 P20_c01.jpg scan_box=687,1356,832,1416 size=700x290
2026-12-03 19:06:55 UTC  CROP  P21 P21_c01.jpg scan_box=843,1398,1445,1474 size=700x88
2026-12-03 19:06:55 UTC  CROP  P25 P25_c01.jpg scan_box=284,1767,515,1877 size=700x333
2026-12-03 19:06:55 UTC  CROP  P26 P26_c01.jpg scan_box=1292,1721,1347,1794 size=527x700
2026-12-03 19:06:55 UTC  CROP  P27 P27_c01.jpg scan_box=702,1791,1174,1881 size=700x133
2026-12-03 19:06:55 UTC  CROP  P27 P27_c02.jpg scan_box=1168,1757,1646,1860 size=700x151
2026-12-03 19:06:55 UTC  CROP  P28 P28_c01.jpg scan_box=280,1907,453,1977 size=700x283
2026-12-03 19:06:55 UTC  CROP  P29 P29_c01.jpg scan_box=1419,1843,1507,1912 size=700x549
2026-12-03 19:06:56 UTC  CROP  P30 P30_c01.jpg scan_box=635,1944,788,2023 size=700x361
2026-12-03 19:06:56 UTC  CROP  P31 P31_c01.jpg scan_box=875,1926,950,2027 size=520x700
2026-12-03 19:08:17 UTC  READINGS  places=23 letters=46 seen_sha256=b1a988fd208b3682339b1ca856ab6612a4464328fec799b2b5028310e5533b8b
2026-12-03 19:08:54 UTC  CROP  P04 P04_c02.jpg scan_box=732,430,998,498 size=700x179
2026-12-03 19:08:54 UTC  CROP  X01 X01_c01.jpg scan_box=734,435,900,495 size=700x253 on=G02
2026-12-03 19:11:34 UTC  APPLY  places=23 changed=11 page_sha256=66d3191188c78957b99ab4abba279b6027129a3f96fc37e925739c536ca72d5d answers_sha256=11bd26ba087f73a63d1651d1dece7d7008172cea6c3e2190a75f0ba0322a9c52 unknown_commands=0
2026-12-03 19:11:34 UTC  DONE  all conditions hold
```
