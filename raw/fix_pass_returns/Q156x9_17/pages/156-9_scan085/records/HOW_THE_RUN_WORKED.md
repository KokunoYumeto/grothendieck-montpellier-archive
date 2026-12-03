# How the run worked: Q156x9_17_156-9_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_17_156-9_085

Page: cote 156-9, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 14:40:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:33:10 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=30
2026-12-03 14:34:26 UTC  CROP  P01 P01_c01.jpg scan_box=315,384,588,484 size=700x256
2026-12-03 14:34:26 UTC  CROP  P01 P01_c02.jpg scan_box=966,381,1400,473 size=700x148
2026-12-03 14:34:26 UTC  CROP  P02 P02_c01.jpg scan_box=865,283,1096,366 size=700x252 on=G01
2026-12-03 14:34:26 UTC  CROP  P03 P03_c01.jpg scan_box=307,742,481,825 size=700x334
2026-12-03 14:34:26 UTC  CROP  P04 P04_c01.jpg scan_box=799,669,1034,791 size=700x363
2026-12-03 14:34:26 UTC  CROP  P07 P07_c01.jpg scan_box=1239,969,1471,1050 size=700x244
2026-12-03 14:34:26 UTC  CROP  P08 P08_c01.jpg scan_box=399,1320,542,1397 size=700x377
2026-12-03 14:34:27 UTC  CROP  P09 P09_c01.jpg scan_box=292,1394,389,1470 size=700x548
2026-12-03 14:34:27 UTC  CROP  P10 P10_c01.jpg scan_box=299,1448,745,1571 size=700x193
2026-12-03 14:34:27 UTC  CROP  P11 P11_c01.jpg scan_box=295,1573,437,1658 size=700x419
2026-12-03 14:34:27 UTC  CROP  P15 P15_c01.jpg scan_box=627,1695,1082,1789 size=700x145
2026-12-03 14:34:27 UTC  CROP  P17 P17_c01.jpg scan_box=342,1866,703,1952 size=700x167
2026-12-03 14:34:27 UTC  CROP  P18 P18_c01.jpg scan_box=698,1856,812,1948 size=700x565
2026-12-03 14:34:28 UTC  CROP  P19 P19_c01.jpg scan_box=1026,1842,1316,1939 size=700x234
2026-12-03 14:34:28 UTC  CROP  P20 P20_c01.jpg scan_box=523,1942,599,2012 size=700x645
2026-12-03 14:34:28 UTC  CROP  P23 P23_c01.jpg scan_box=658,2014,964,2129 size=700x263
2026-12-03 14:34:28 UTC  CROP  P24 P24_c01.jpg scan_box=554,2088,776,2172 size=700x265
2026-12-03 14:34:28 UTC  CROP  P25 P25_c01.jpg scan_box=492,2171,903,2258 size=700x148
2026-12-03 14:34:28 UTC  CROP  P26 P26_c01.jpg scan_box=1098,2160,1237,2245 size=700x428
2026-12-03 14:34:29 UTC  CROP  P27 P27_c01.jpg scan_box=744,2227,1335,2313 size=700x102
2026-12-03 14:34:29 UTC  CROP  P29 P29_c01.jpg scan_box=722,2289,860,2344 size=700x279
2026-12-03 14:34:29 UTC  CROP  P30 P30_c01.jpg scan_box=876,2283,999,2342 size=700x336
2026-12-03 14:36:11 UTC  READINGS  places=20 letters=38 seen_sha256=2ac0ad5c782aaf6f4b6e6336a6cc2be368edd3ade4c8f3b7a3e96b1c233d22a3
2026-12-03 14:36:38 UTC  CROP  P07 P07_c02.jpg scan_box=292,1047,792,1152 size=700x147
2026-12-03 14:40:34 UTC  APPLY  places=20 changed=13 page_sha256=2eb70161d533b14841ab2596e68492eb837a8a434de99884c88d6eb02777b0d1 answers_sha256=7fa925f2ffbd10752dbd0b72c98cdea38144b01ebe9c5c868a87200580b18d0d unknown_commands=0
2026-12-03 14:40:34 UTC  DONE  all conditions hold
```
