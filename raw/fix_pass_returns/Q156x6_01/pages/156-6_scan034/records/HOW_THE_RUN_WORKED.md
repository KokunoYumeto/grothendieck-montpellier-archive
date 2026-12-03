# How the run worked: Q156x6_01_156-6_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_01_156-6_034

Page: cote 156-6, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 08:41:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 13 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 13 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 5 |
| INK | 8 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 31 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 11 |
| kept, without a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:34:05 UTC  PLACES  places=39 pictures=5 his=13 placed_by_map=37
2026-12-03 08:35:39 UTC  CROP  P01 P01_c01.jpg scan_box=357,120,494,233 size=700x577
2026-12-03 08:35:39 UTC  CROP  P02 P02_c01.jpg scan_box=831,107,1008,217 size=700x435
2026-12-03 08:35:39 UTC  CROP  P03 P03_c01.jpg scan_box=334,241,576,337 size=700x278
2026-12-03 08:35:39 UTC  CROP  P05 P05_c01.jpg scan_box=433,338,662,419 size=700x248
2026-12-03 08:35:40 UTC  CROP  P06 P06_c01.jpg scan_box=1049,345,1246,407 size=700x220
2026-12-03 08:35:40 UTC  CROP  P07 P07_c01.jpg scan_box=639,446,909,548 size=700x264
2026-12-03 08:35:40 UTC  CROP  P08 P08_c01.jpg scan_box=1123,417,1198,499 size=640x700
2026-12-03 08:35:40 UTC  CROP  P09 P09_c01.jpg scan_box=1244,589,1402,658 size=700x306
2026-12-03 08:35:40 UTC  CROP  P12 P12_c01.jpg scan_box=339,816,512,930 size=700x461
2026-12-03 08:35:40 UTC  CROP  P14 P14_c01.jpg scan_box=813,923,974,1006 size=700x361
2026-12-03 08:35:41 UTC  CROP  P16 P16_c01.jpg scan_box=496,1032,869,1138 size=700x199
2026-12-03 08:35:41 UTC  CROP  P17 P17_c01.jpg scan_box=346,1161,519,1282 size=700x490
2026-12-03 08:35:41 UTC  CROP  P18 P18_c01.jpg scan_box=926,1109,1162,1214 size=700x311
2026-12-03 08:35:41 UTC  CROP  P19 P19_c01.jpg scan_box=337,1311,485,1392 size=700x383
2026-12-03 08:35:41 UTC  CROP  P20 P20_c01.jpg scan_box=620,1243,705,1334 size=654x700
2026-12-03 08:35:41 UTC  CROP  P22 P22_c01.jpg scan_box=305,1381,574,1522 size=700x367
2026-12-03 08:35:42 UTC  CROP  P23 P23_c01.jpg scan_box=498,1470,734,1583 size=700x335 on=G03
2026-12-03 08:35:42 UTC  CROP  P24 P24_c01.jpg scan_box=807,1454,973,1557 size=700x434 on=G03
2026-12-03 08:35:42 UTC  CROP  P26 P26_c01.jpg scan_box=522,1599,647,1680 size=700x454
2026-12-03 08:35:42 UTC  CROP  P27 P27_c01.jpg scan_box=715,1575,886,1682 size=700x438
2026-12-03 08:35:42 UTC  CROP  P28 P28_c01.jpg scan_box=1127,1523,1264,1623 size=700x511
2026-12-03 08:35:42 UTC  CROP  P29 P29_c01.jpg scan_box=1293,1516,1501,1623 size=700x360
2026-12-03 08:35:43 UTC  CROP  P32 P32_c01.jpg scan_box=360,1765,518,1880 size=700x509
2026-12-03 08:35:43 UTC  CROP  P33 P33_c01.jpg scan_box=1543,1689,1665,1805 size=700x666
2026-12-03 08:35:43 UTC  CROP  P43 P43_c01.jpg scan_box=1337,2055,1655,2156 size=700x222
2026-12-03 08:35:43 UTC  CROP  P44 P44_c01.jpg scan_box=31,459,282,701 size=700x675
2026-12-03 08:35:43 UTC  CROP  P45 P45_c01.jpg scan_box=1240,990,1668,1180 size=700x311 on=G02
2026-12-03 08:35:43 UTC  CROP  P46 P46_c01.jpg scan_box=2,1378,504,1741 size=700x506
2026-12-03 08:35:44 UTC  CROP  P47 P47_c01.jpg scan_box=13,1933,321,2334 size=538x700
2026-12-03 08:37:48 UTC  READINGS  places=39 letters=76 seen_sha256=5cd2e89b6b1de42332106be969e76aca120a585adc8a7b2f9095db70c3917723
2026-12-03 08:38:56 UTC  CROP  P44 P44_c02.jpg scan_box=27,235,367,786 size=432x700 on=page.jpg
2026-12-03 08:38:56 UTC  CROP  P46 P46_c02.jpg scan_box=39,1293,583,1828 size=700x688 on=page.jpg
2026-12-03 08:38:56 UTC  CROP  P47 P47_c02.jpg scan_box=27,1768,431,2131 size=700x629 on=page.jpg
2026-12-03 08:38:56 UTC  CROP  P22 P22_c02.jpg scan_box=207,1257,479,1469 size=700x546 on=page.jpg
2026-12-03 08:38:57 UTC  CROP  P23 P23_c02.jpg scan_box=171,1405,523,1605 size=700x398 on=page.jpg
2026-12-03 08:41:43 UTC  APPLY  places=39 changed=18 page_sha256=80d266d9cf773897ad1decfefe0baca36cead6a2049ae27f5076c3b9c8d332f9 answers_sha256=0d2d69d87ad9149d82a5c0d7a27640d1cf75d5348083ebba2250456eba3392d4 unknown_commands=0
2026-12-03 08:41:43 UTC  DONE  all conditions hold
```
