# How the run worked: FIXA86_77_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA86_77_132

Page: cote 77, scan 132. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:16:03 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=0
2026-12-01 11:16:30 UTC  CROP  P01 P01_c01.jpg scan_box=306,60,629,165 size=700x228
2026-12-01 11:16:31 UTC  CROP  P02 P02_c01.jpg scan_box=361,208,527,277 size=700x291
2026-12-01 11:16:31 UTC  CROP  P02 P02_c02.jpg scan_box=589,171,675,271 size=602x700
2026-12-01 11:16:31 UTC  CROP  P02 P02_c03.jpg scan_box=658,203,813,259 size=700x253
2026-12-01 11:16:32 UTC  CROP  P02 P02_c04.jpg scan_box=914,186,1057,288 size=700x499
2026-12-01 11:16:32 UTC  CROP  P02 P02_c05.jpg scan_box=1086,179,1202,258 size=700x477
2026-12-01 11:16:33 UTC  CROP  P03 P03_c01.jpg scan_box=250,301,317,378 size=609x700
2026-12-01 11:16:33 UTC  CROP  P04 P04_c01.jpg scan_box=501,383,584,503 size=484x700
2026-12-01 11:16:33 UTC  CROP  P04 P04_c02.jpg scan_box=712,364,819,454 size=700x589
2026-12-01 11:18:20 UTC  CROP  P04 P04_c03.jpg scan_box=432,379,724,584 size=700x491 on=page.jpg
2026-12-01 11:18:20 UTC  CROP  P04 P04_c04.jpg scan_box=684,375,1132,520 size=700x227 on=page.jpg
2026-12-01 11:18:21 UTC  CROP  P04 P04_c05.jpg scan_box=788,475,1244,680 size=700x315 on=page.jpg
2026-12-01 11:18:21 UTC  CROP  P05 P05_c01.jpg scan_box=304,682,564,734 size=700x140
2026-12-01 11:18:21 UTC  CROP  P06 P06_c01.jpg scan_box=277,731,418,822 size=700x452
2026-12-01 11:18:22 UTC  CROP  P07 P07_c01.jpg scan_box=1342,735,1418,786 size=700x470
2026-12-01 11:18:29 UTC  CROP  P08 P08_c01.jpg scan_box=1008,922,1190,1044 size=700x469
2026-12-01 11:18:29 UTC  CROP  P08 P08_c02.jpg scan_box=664,1059,754,1140 size=700x630
2026-12-01 11:18:29 UTC  CROP  P09 P09_c01.jpg scan_box=315,1243,413,1335 size=700x657
2026-12-01 11:18:30 UTC  CROP  P10 P10_c01.jpg scan_box=1129,1233,1223,1299 size=700x491
2026-12-01 11:18:30 UTC  CROP  P10 P10_c02.jpg scan_box=1389,1223,1523,1309 size=700x449
2026-12-01 11:18:31 UTC  CROP  P10 P10_c03.jpg scan_box=1524,1215,1621,1327 size=606x700
2026-12-01 11:18:38 UTC  CROP  P11 P11_c01.jpg scan_box=710,1424,830,1491 size=700x391
2026-12-01 11:18:38 UTC  CROP  P11 P11_c02.jpg scan_box=1039,1427,1148,1514 size=700x559
2026-12-01 11:18:38 UTC  CROP  P11 P11_c03.jpg scan_box=572,1511,1364,1631 size=700x106 on=page.jpg
2026-12-01 11:18:39 UTC  CROP  P11 P11_c04.jpg scan_box=964,1507,1084,1603 size=700x560 on=page.jpg
2026-12-01 11:18:39 UTC  CROP  P11 P11_c05.jpg scan_box=1200,1499,1372,1627 size=700x521 on=page.jpg
2026-12-01 11:18:40 UTC  CROP  P12 P12_c01.jpg scan_box=461,1714,709,1773 size=700x167
2026-12-01 11:18:49 UTC  CROP  P13 P13_c01.jpg scan_box=280,1899,576,2007 size=700x255 on=page.jpg
2026-12-01 11:18:49 UTC  CROP  P14 P14_c01.jpg scan_box=704,1903,1224,2043 size=700x188 on=page.jpg
2026-12-01 11:18:50 UTC  CROP  P14 P14_c02.jpg scan_box=1000,1923,1192,2019 size=700x350 on=page.jpg
2026-12-01 11:19:30 UTC  READINGS  places=14 letters=23 seen_sha256=edc7d71e7a1eceda0d38d558f5b3a746547d2480344f379f1d66e340910758cf
2026-12-01 11:19:41 UTC  CROP  P03 P03_c02.jpg scan_box=220,167,400,468 size=419x700 on=page.jpg
2026-12-01 11:19:41 UTC  CROP  P04 P04_c06.jpg scan_box=788,519,968,612 size=700x362 on=page.jpg
2026-12-01 11:19:42 UTC  CROP  P08 P08_c03.jpg scan_box=785,1060,930,1132 size=700x348
2026-12-01 11:19:42 UTC  CROP  P11 P11_c06.jpg scan_box=1028,1523,1116,1607 size=700x668 on=page.jpg
2026-12-01 11:19:42 UTC  CROP  P12 P12_c02.jpg scan_box=256,1655,704,1795 size=700x219 on=page.jpg
2026-12-01 11:20:29 UTC  APPLY  places=14 changed=5 page_sha256=db4f9e4cad8d567478c9b580899d0cfef0d39d882b006c78865816a1ab9f5ecc answers_sha256=650f78b32efc2574460a9b5af65acc32306cde25f677a534cbd391c8f83ddd12 unknown_commands=0
2026-12-01 11:20:59 UTC  APPLY  places=14 changed=5 page_sha256=35b635c5bac700af90d4bcce4360ae19781c85d2bd32cfd81687ee3535fbef97 answers_sha256=f255d0e5615e0b36085d51b776c608cabd5a4aecec1ecc639f098af93085fe64 unknown_commands=0
2026-12-01 11:21:00 UTC  DONE  all conditions hold
2026-12-01 11:25:17 UTC  DONE  all conditions hold
```
