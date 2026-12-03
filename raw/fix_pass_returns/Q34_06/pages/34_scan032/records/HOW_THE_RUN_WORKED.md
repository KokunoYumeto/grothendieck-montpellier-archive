# How the run worked: Q34_06_34_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_06_34_032

Page: cote 34, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 12:06:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 46 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

46 places listed.

| by choice | places |
|---|---|
| a letter | 35 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 30 |

| confidence | places |
|---|---|
| high | 37 |
| low | 8 |
| medium | 1 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 23 |
| kept, without a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:56:10 UTC  PLACES  places=46 pictures=6 his=0 placed_by_map=52
2026-12-03 11:57:20 UTC  CROP  P01 P01_c01.jpg scan_box=121,74,197,193 size=447x700
2026-12-03 11:57:20 UTC  CROP  P04 P04_c01.jpg scan_box=577,253,1029,311 size=700x90
2026-12-03 11:57:20 UTC  CROP  P06 P06_c01.jpg scan_box=533,378,612,447 size=700x611
2026-12-03 11:57:20 UTC  CROP  P07 P07_c01.jpg scan_box=609,367,678,432 size=700x659
2026-12-03 11:57:20 UTC  CROP  P09 P09_c01.jpg scan_box=1064,362,1370,432 size=700x160
2026-12-03 11:57:20 UTC  CROP  P10 P10_c01.jpg scan_box=168,466,561,667 size=700x358
2026-12-03 11:57:21 UTC  CROP  P10 P10_c02.jpg scan_box=507,482,1121,561 size=700x90
2026-12-03 11:57:21 UTC  CROP  P12 P12_c01.jpg scan_box=916,523,1129,626 size=700x338
2026-12-03 11:57:21 UTC  CROP  P12 P12_c02.jpg scan_box=1147,550,1295,623 size=700x345
2026-12-03 11:57:21 UTC  CROP  P13 P13_c01.jpg scan_box=1537,569,1670,634 size=700x342
2026-12-03 11:57:21 UTC  CROP  P18 P18_c01.jpg scan_box=576,813,858,892 size=700x196
2026-12-03 11:57:21 UTC  CROP  P20 P20_c01.jpg scan_box=1078,796,1570,893 size=700x138
2026-12-03 11:57:21 UTC  CROP  P20 P20_c02.jpg scan_box=256,892,1009,960 size=700x63
2026-12-03 11:57:22 UTC  CROP  P21 P21_c01.jpg scan_box=193,968,697,1050 size=700x114
2026-12-03 11:57:22 UTC  CROP  P22 P22_c01.jpg scan_box=851,935,1042,1019 size=700x308
2026-12-03 11:57:22 UTC  CROP  P24 P24_c01.jpg scan_box=1182,920,1354,1009 size=700x362
2026-12-03 11:57:22 UTC  CROP  P27 P27_c01.jpg scan_box=1008,1027,1097,1090 size=700x496
2026-12-03 11:57:22 UTC  CROP  P29 P29_c01.jpg scan_box=526,1080,1010,1174 size=700x136
2026-12-03 11:57:22 UTC  CROP  P31 P31_c01.jpg scan_box=357,1151,987,1255 size=700x116
2026-12-03 11:57:22 UTC  CROP  P32 P32_c01.jpg scan_box=399,1206,1042,1312 size=700x115
2026-12-03 11:57:23 UTC  CROP  P34 P34_c01.jpg scan_box=287,1295,1288,1385 size=700x63
2026-12-03 11:57:23 UTC  CROP  P35 P35_c01.jpg scan_box=747,1334,1016,1434 size=700x260
2026-12-03 11:57:23 UTC  CROP  P37 P37_c01.jpg scan_box=1048,1271,1609,1387 size=700x145
2026-12-03 11:57:23 UTC  CROP  P37 P37_c02.jpg scan_box=377,1434,602,1519 size=700x264
2026-12-03 11:57:23 UTC  CROP  P40 P40_c01.jpg scan_box=1220,1387,1537,1466 size=700x174
2026-12-03 11:57:23 UTC  CROP  P42 P42_c01.jpg scan_box=924,1490,1190,1569 size=700x208
2026-12-03 11:57:23 UTC  CROP  P44 P44_c01.jpg scan_box=734,1647,948,1709 size=700x203
2026-12-03 11:57:23 UTC  CROP  P46 P46_c01.jpg scan_box=509,1844,1009,1916 size=700x101 on=G06
2026-12-03 11:57:24 UTC  CROP  P47 P47_c01.jpg scan_box=1122,1840,1348,1897 size=700x177 on=G06
2026-12-03 11:57:24 UTC  CROP  P48 P48_c01.jpg scan_box=642,1873,860,1936 size=700x202 on=G06
2026-12-03 11:57:24 UTC  CROP  P49 P49_c01.jpg scan_box=931,1923,1086,1984 size=700x275 on=G06
2026-12-03 11:57:24 UTC  CROP  P51 P51_c01.jpg scan_box=421,2064,500,2134 size=700x620
2026-12-03 11:57:24 UTC  CROP  P52 P52_c01.jpg scan_box=1437,2042,1653,2118 size=700x246
2026-12-03 11:59:35 UTC  READINGS  places=46 letters=92 seen_sha256=ed0529656d38c1143a9aea882cfb59825237521c25bd882d3269e07dda3d295b
2026-12-03 12:00:17 UTC  CROP  P06 P06_c02.jpg scan_box=1384,309,1502,385 size=700x451
2026-12-03 12:00:17 UTC  CROP  P34 P34_c02.jpg scan_box=1342,1176,1634,1312 size=700x326
2026-12-03 12:00:17 UTC  CROP  P47 P47_c02.jpg scan_box=1300,1842,1439,1889 size=700x237 on=G06
2026-12-03 12:00:18 UTC  CROP  P44 P44_c02.jpg scan_box=733,1637,988,1715 size=700x214
2026-12-03 12:00:18 UTC  CROP  P45 P45_c01.jpg scan_box=968,1802,1140,1876 size=700x301 on=G06
2026-12-03 12:02:09 UTC  CROP  X01 X01_c01.jpg scan_box=464,960,727,1041 size=700x216 on=G03
2026-12-03 12:02:10 UTC  CROP  X02 X02_c01.jpg scan_box=324,1439,628,1538 size=700x228 on=G04
2026-12-03 12:02:10 UTC  CROP  P20 P20_c03.jpg scan_box=841,889,1156,960 size=700x158
2026-12-03 12:05:38 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:06:03 UTC  APPLY  places=46 changed=8 page_sha256=23ff23fc65e489c1d46f0e1bf6b44655beaff41a92564e9c7ffbe7612c19a2f1 answers_sha256=b0f5003abfad04d478fc81ae536923b4f9310caeef9bb0feb55dc2155fd0c2d9 unknown_commands=0
2026-12-03 12:06:03 UTC  DONE  all conditions hold
```
