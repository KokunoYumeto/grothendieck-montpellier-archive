# How the run worked: Q57_09_57_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_09_57_066

Page: cote 57, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 14:20:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 10 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 21 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:12:34 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=32
2026-12-03 14:14:06 UTC  CROP  P01 P01_c01.jpg scan_box=288,231,508,284 size=700x169
2026-12-03 14:14:06 UTC  CROP  P02 P02_c01.jpg scan_box=300,303,520,366 size=700x200
2026-12-03 14:14:06 UTC  CROP  P03 P03_c01.jpg scan_box=420,364,890,425 size=700x91
2026-12-03 14:14:06 UTC  CROP  P05 P05_c01.jpg scan_box=342,475,511,559 size=700x348
2026-12-03 14:14:06 UTC  CROP  P06 P06_c01.jpg scan_box=1199,490,1280,552 size=700x536
2026-12-03 14:14:06 UTC  CROP  P07 P07_c01.jpg scan_box=1470,473,1612,536 size=700x311
2026-12-03 14:14:07 UTC  CROP  P08 P08_c01.jpg scan_box=213,571,283,641 size=700x700
2026-12-03 14:14:07 UTC  CROP  P09 P09_c01.jpg scan_box=635,570,805,644 size=700x305
2026-12-03 14:14:07 UTC  CROP  P11 P11_c01.jpg scan_box=210,645,867,746 size=700x108
2026-12-03 14:14:07 UTC  CROP  P11 P11_c02.jpg scan_box=1081,645,1216,728 size=700x430
2026-12-03 14:14:07 UTC  CROP  P12 P12_c01.jpg scan_box=225,758,289,840 size=546x700
2026-12-03 14:14:07 UTC  CROP  P13 P13_c01.jpg scan_box=218,849,289,951 size=487x700
2026-12-03 14:14:08 UTC  CROP  P14 P14_c01.jpg scan_box=579,943,1085,1024 size=700x112
2026-12-03 14:14:08 UTC  CROP  P15 P15_c01.jpg scan_box=1163,787,1668,912 size=700x173
2026-12-03 14:14:08 UTC  CROP  P16 P16_c01.jpg scan_box=219,1026,320,1117 size=700x631
2026-12-03 14:14:08 UTC  CROP  P17 P17_c01.jpg scan_box=374,1022,498,1102 size=700x452
2026-12-03 14:14:51 UTC  CROP  P18 P18_c01.jpg scan_box=808,1030,1118,1106 size=700x172 on=G03
2026-12-03 14:14:51 UTC  CROP  P19 P19_c01.jpg scan_box=1101,1017,1183,1072 size=700x470 on=G03
2026-12-03 14:14:51 UTC  CROP  P20 P20_c01.jpg scan_box=1479,1002,1669,1088 size=700x317 on=G03
2026-12-03 14:14:51 UTC  CROP  P22 P22_c01.jpg scan_box=626,1089,1213,1162 size=700x87
2026-12-03 14:14:51 UTC  CROP  P23 P23_c01.jpg scan_box=1378,1299,1549,1367 size=700x278
2026-12-03 14:14:51 UTC  CROP  P24 P24_c01.jpg scan_box=847,1381,1006,1478 size=700x427
2026-12-03 14:14:51 UTC  CROP  P25 P25_c01.jpg scan_box=374,1463,593,1535 size=700x230
2026-12-03 14:14:52 UTC  CROP  P26 P26_c01.jpg scan_box=1080,1460,1200,1530 size=700x408
2026-12-03 14:14:52 UTC  CROP  P27 P27_c01.jpg scan_box=1473,1640,1617,1711 size=700x345
2026-12-03 14:14:52 UTC  CROP  P31 P31_c01.jpg scan_box=248,1812,465,1920 size=700x348
2026-12-03 14:14:52 UTC  CROP  P33 P33_c01.jpg scan_box=237,1857,462,2016 size=700x495
2026-12-03 14:14:52 UTC  CROP  P34 P34_c01.jpg scan_box=419,2097,479,2135 size=700x443
2026-12-03 14:14:52 UTC  CROP  P35 P35_c01.jpg scan_box=471,2101,560,2135 size=700x267
2026-12-03 14:14:52 UTC  CROP  P36 P36_c01.jpg scan_box=38,1308,318,1488 size=700x450 on=page.jpg
2026-12-03 14:16:43 UTC  READINGS  places=33 letters=64 seen_sha256=d7aebedc72586169be9196a48ef67231a6d0b46664d1221f86472d444cc681d1
2026-12-03 14:18:33 UTC  CROP  P19 P19_c02.jpg scan_box=1283,1012,1358,1074 size=700x579 on=G03
2026-12-03 14:18:33 UTC  CROP  P29 P29_c01.jpg scan_box=247,1664,337,1878 size=294x700
2026-12-03 14:18:33 UTC  CROP  P30 P30_c01.jpg scan_box=249,1714,312,1867 size=288x700
2026-12-03 14:20:33 UTC  APPLY  places=33 changed=10 page_sha256=7c4aa7d480c380581e09c8a64a0bbc721cb5419b20f713f6752a0276d07d9543 answers_sha256=76b359bc8e43a53c0dcadeac7a3ddbe365817abaf4c6ae0264f97a86a41ad865 unknown_commands=0
2026-12-03 14:20:33 UTC  DONE  all conditions hold
```
