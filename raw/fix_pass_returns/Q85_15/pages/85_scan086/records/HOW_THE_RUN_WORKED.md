# How the run worked: Q85_15_85_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_15_85_086

Page: cote 85, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 8 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:53:08 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=21
2026-12-03 08:54:36 UTC  CROP  P01 P01_c01.jpg scan_box=427,61,750,123 size=700x134
2026-12-03 08:54:36 UTC  CROP  P02 P02_c01.jpg scan_box=1072,65,1145,132 size=700x642
2026-12-03 08:54:37 UTC  CROP  P03 P03_c01.jpg scan_box=545,134,872,229 size=700x203
2026-12-03 08:54:37 UTC  CROP  P03 P03_c02.jpg scan_box=921,132,1157,274 size=700x421
2026-12-03 08:54:37 UTC  CROP  P04 P04_c01.jpg scan_box=396,338,514,401 size=700x374
2026-12-03 08:54:38 UTC  CROP  P05 P05_c01.jpg scan_box=694,469,831,545 size=700x388
2026-12-03 08:54:38 UTC  CROP  P06 P06_c01.jpg scan_box=1354,463,1536,550 size=700x335
2026-12-03 08:54:38 UTC  CROP  P07 P07_c01.jpg scan_box=627,589,892,692 size=700x272
2026-12-03 08:54:39 UTC  CROP  P07 P07_c02.jpg scan_box=1085,569,1479,719 size=700x266
2026-12-03 08:54:39 UTC  CROP  P08 P08_c01.jpg scan_box=1397,734,1535,795 size=700x309
2026-12-03 08:54:40 UTC  CROP  P09 P09_c01.jpg scan_box=664,886,1063,1071 size=700x325
2026-12-03 08:54:40 UTC  CROP  P11 P11_c01.jpg scan_box=958,1107,1081,1204 size=700x552
2026-12-03 08:54:40 UTC  CROP  P12 P12_c01.jpg scan_box=313,1213,425,1311 size=700x612
2026-12-03 08:54:41 UTC  CROP  P13 P13_c01.jpg scan_box=1169,1211,1302,1299 size=700x463
2026-12-03 08:54:41 UTC  CROP  P14 P14_c01.jpg scan_box=683,1285,907,1385 size=700x312
2026-12-03 08:54:41 UTC  CROP  P15 P15_c01.jpg scan_box=1055,1332,1163,1411 size=700x512
2026-12-03 08:54:42 UTC  CROP  P16 P16_c01.jpg scan_box=1432,1327,1551,1411 size=700x494
2026-12-03 08:54:42 UTC  CROP  P17 P17_c01.jpg scan_box=1223,1423,1508,1491 size=700x167
2026-12-03 08:54:42 UTC  CROP  P18 P18_c01.jpg scan_box=550,1521,694,1619 size=700x476
2026-12-03 08:54:43 UTC  CROP  P19 P19_c01.jpg scan_box=763,1482,1293,1637 size=700x205
2026-12-03 08:54:43 UTC  CROP  P20 P20_c01.jpg scan_box=565,1652,955,1832 size=700x323
2026-12-03 08:54:44 UTC  CROP  P20 P20_c02.jpg scan_box=1106,1647,1564,1841 size=700x297
2026-12-03 08:54:44 UTC  CROP  P21 P21_c01.jpg scan_box=660,2049,1077,2187 size=700x232
2026-12-03 08:54:44 UTC  CROP  P21 P21_c02.jpg scan_box=1233,2090,1351,2181 size=700x540
2026-12-03 08:56:23 UTC  READINGS  places=20 letters=38 seen_sha256=14be118bfc30539acd8508547954abeb355f029631324b25b11204b5b4b81582
2026-12-03 08:57:43 UTC  CROP  X01 X01_c01.jpg scan_box=777,259,851,332 size=700x691 on=G01
2026-12-03 08:57:44 UTC  CROP  X02 X02_c01.jpg scan_box=690,380,882,456 size=700x277 on=G01
2026-12-03 08:57:44 UTC  CROP  X03 X03_c01.jpg scan_box=947,465,1038,543 size=700x600 on=G01
2026-12-03 08:59:21 UTC  APPLY  places=20 changed=18 page_sha256=6e6bb0244d402d7e6d67c7fbf438011eb676e4c228750f3ff83296f4010abb12 answers_sha256=76aa1672af6d14038ae32c7705e51242354dca60961d0ef462b99f8fa4d29db5 unknown_commands=0
2026-12-03 08:59:21 UTC  DONE  all conditions hold
2026-12-03 09:06:45 UTC  DONE  all conditions hold
```
