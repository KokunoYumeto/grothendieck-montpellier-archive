# How the run worked: FIXA13_43_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_152

Page: cote 43, scan 152. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:44:40 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=22
2026-12-01 10:44:58 UTC  CROP  P01 P01_c01.jpg scan_box=929,99,987,166 size=606x700
2026-12-01 10:44:58 UTC  CROP  P02 P02_c01.jpg scan_box=1391,109,1453,164 size=700x621
2026-12-01 10:44:59 UTC  CROP  P03 P03_c01.jpg scan_box=521,201,835,290 size=700x198
2026-12-01 10:44:59 UTC  CROP  P03 P03_c02.jpg scan_box=865,209,1210,314 size=700x213
2026-12-01 10:44:59 UTC  CROP  P03 P03_c03.jpg scan_box=1309,230,1614,325 size=700x218
2026-12-01 10:45:00 UTC  CROP  P05 P05_c01.jpg scan_box=1389,332,1596,424 size=700x311
2026-12-01 10:45:00 UTC  CROP  P06 P06_c01.jpg scan_box=326,437,625,525 size=700x206
2026-12-01 10:45:01 UTC  CROP  P07 P07_c01.jpg scan_box=1400,545,1485,625 size=700x659
2026-12-01 10:45:01 UTC  CROP  P08 P08_c01.jpg scan_box=351,642,438,725 size=700x668 on=G02
2026-12-01 10:45:02 UTC  CROP  P09 P09_c01.jpg scan_box=643,666,720,731 size=700x591 on=G02
2026-12-01 10:45:19 UTC  CROP  P03 P03_c04.jpg scan_box=1346,190,1658,338 size=700x332 on=page.jpg
2026-12-01 10:45:20 UTC  CROP  P06 P06_c02.jpg scan_box=678,456,1377,530 size=700x74
2026-12-01 10:45:20 UTC  CROP  P10 P10_c01.jpg scan_box=476,800,562,868 size=700x553
2026-12-01 10:45:21 UTC  CROP  P11 P11_c01.jpg scan_box=362,923,449,1012 size=684x700
2026-12-01 10:45:21 UTC  CROP  P12 P12_c01.jpg scan_box=958,922,1032,1013 size=569x700
2026-12-01 10:45:21 UTC  CROP  P13 P13_c01.jpg scan_box=688,1269,865,1447 size=696x700
2026-12-01 10:45:22 UTC  CROP  P13 P13_c02.jpg scan_box=897,1262,1089,1366 size=700x379
2026-12-01 10:45:22 UTC  CROP  P13 P13_c03.jpg scan_box=1121,1268,1314,1359 size=700x330
2026-12-01 10:45:23 UTC  CROP  P13 P13_c04.jpg scan_box=1332,1263,1532,1379 size=700x406
2026-12-01 10:45:23 UTC  CROP  P14 P14_c01.jpg scan_box=1176,1386,1521,1559 size=700x351
2026-12-01 10:45:23 UTC  CROP  P15 P15_c01.jpg scan_box=1447,1488,1532,1563 size=700x618
2026-12-01 10:45:24 UTC  CROP  P15 P15_c02.jpg scan_box=629,1603,881,1689 size=700x239
2026-12-01 10:45:24 UTC  CROP  P16 P16_c01.jpg scan_box=899,1602,1129,1678 size=700x231
2026-12-01 10:45:41 UTC  CROP  P17 P17_c01.jpg scan_box=563,1808,630,1878 size=670x700
2026-12-01 10:45:42 UTC  CROP  P18 P18_c01.jpg scan_box=911,1754,1168,1872 size=700x321
2026-12-01 10:45:42 UTC  CROP  P19 P19_c01.jpg scan_box=1334,1798,1483,1878 size=700x376
2026-12-01 10:45:42 UTC  CROP  P19 P19_c02.jpg scan_box=1474,1800,1591,1874 size=700x443
2026-12-01 10:45:43 UTC  CROP  P20 P20_c01.jpg scan_box=404,1916,520,1981 size=700x392
2026-12-01 10:45:43 UTC  CROP  P21 P21_c01.jpg scan_box=901,1853,1259,1943 size=700x176
2026-12-01 10:45:44 UTC  CROP  P21 P21_c02.jpg scan_box=1256,1848,1602,1946 size=700x198
2026-12-01 10:45:44 UTC  CROP  P22 P22_c01.jpg scan_box=1382,2077,1660,2133 size=700x141
2026-12-01 10:45:44 UTC  CROP  P23 P23_c01.jpg scan_box=300,1447,407,1942 size=151x700 on=page.jpg
2026-12-01 10:45:45 UTC  CROP  P04 P04_c01.jpg scan_box=991,343,1222,416 size=700x221
2026-12-01 10:45:45 UTC  CROP  P03 P03_c05.jpg scan_box=525,200,604,281 size=683x700
2026-12-01 10:46:15 UTC  READINGS  places=23 letters=33 seen_sha256=dfc1916cf5c7bd3a1c7108e368d6a25fd598efdd5ab849694fe446b7cd642162
2026-12-01 10:46:39 UTC  CROP  P03 P03_c06.jpg scan_box=1108,222,1210,300 size=700x535
2026-12-01 10:46:39 UTC  CROP  P13 P13_c05.jpg scan_box=1385,1293,1467,1383 size=638x700
2026-12-01 10:46:40 UTC  CROP  P07 P07_c02.jpg scan_box=1418,566,1472,623 size=663x700
2026-12-01 10:46:40 UTC  CROP  P15 P15_c03.jpg scan_box=769,1600,862,1683 size=700x625
2026-12-01 10:46:41 UTC  CROP  P22 P22_c02.jpg scan_box=1473,2081,1661,2135 size=700x201
2026-12-01 10:47:48 UTC  APPLY  places=23 changed=4 page_sha256=5b56331bf7fa218a4f1d240476181cf47c9d78477bf10e95113db00d4bc51205 answers_sha256=7f389b317f7846aa5d39673dc8d4962110d9825bae0f4f1e0ada1bcec24022f1 unknown_commands=0
2026-12-01 10:48:04 UTC  DONE  all conditions hold
2026-12-01 11:25:41 UTC  DONE  all conditions hold
```
