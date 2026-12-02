# How the run worked: Q142s_09_142_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_09_142_061

Page: cote 142, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 8 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:38:52 UTC  PLACES  places=21 pictures=4 his=1 placed_by_map=28
2026-12-02 15:40:54 UTC  CROP  P03 P03_c01.jpg scan_box=223,160,506,245 size=700x210
2026-12-02 15:40:54 UTC  CROP  P04 P04_c01.jpg scan_box=1084,145,1431,237 size=700x186
2026-12-02 15:40:54 UTC  CROP  P07 P07_c01.jpg scan_box=866,437,1228,507 size=700x135
2026-12-02 15:40:54 UTC  CROP  P09 P09_c01.jpg scan_box=1073,807,1198,869 size=700x347
2026-12-02 15:40:54 UTC  CROP  P12 P12_c01.jpg scan_box=252,745,321,817 size=671x700
2026-12-02 15:40:55 UTC  CROP  P16 P16_c01.jpg scan_box=144,873,321,983 size=700x435
2026-12-02 15:40:55 UTC  CROP  P18 P18_c01.jpg scan_box=164,895,323,967 size=700x317
2026-12-02 15:40:55 UTC  CROP  P19 P19_c01.jpg scan_box=168,919,321,987 size=700x311
2026-12-02 15:40:55 UTC  CROP  P21 P21_c01.jpg scan_box=343,900,437,973 size=700x544
2026-12-02 15:40:55 UTC  CROP  P24 P24_c01.jpg scan_box=466,830,560,914 size=700x626
2026-12-02 15:40:55 UTC  CROP  P25 P25_c01.jpg scan_box=429,887,500,954 size=700x661
2026-12-02 15:40:56 UTC  CROP  P28 P28_c01.jpg scan_box=772,875,965,959 size=700x305
2026-12-02 15:40:56 UTC  CROP  P29 P29_c01.jpg scan_box=966,836,1161,930 size=700x337
2026-12-02 15:40:56 UTC  CROP  P31 P31_c01.jpg scan_box=278,1089,625,1200 size=700x224
2026-12-02 15:40:56 UTC  CROP  P32 P32_c01.jpg scan_box=280,1290,622,1441 size=700x309
2026-12-02 15:40:56 UTC  CROP  P35 P35_c01.jpg scan_box=1106,1386,1612,1471 size=700x118
2026-12-02 15:40:56 UTC  CROP  P36 P36_c01.jpg scan_box=280,1554,405,1643 size=700x498
2026-12-02 15:40:56 UTC  CROP  P37 P37_c01.jpg scan_box=463,1526,889,1616 size=700x148
2026-12-02 15:40:57 UTC  CROP  P40 P40_c01.jpg scan_box=1029,1644,1186,1789 size=700x646
2026-12-02 15:40:57 UTC  CROP  P45 P45_c01.jpg scan_box=395,2254,939,2343 size=700x115
2026-12-02 15:40:57 UTC  CROP  P45 P45_c02.jpg scan_box=938,2224,1411,2335 size=700x164
2026-12-02 15:40:57 UTC  CROP  X01 X01_c01.jpg scan_box=1296,2060,1626,2175 size=700x244 on=G04
2026-12-02 15:41:47 UTC  CROP  P31 P31_c02.jpg scan_box=636,1082,1048,1184 size=700x173
2026-12-02 15:41:47 UTC  CROP  P45 P45_c03.jpg scan_box=769,2250,1016,2338 size=700x249
2026-12-02 15:42:39 UTC  READINGS  places=21 letters=23 seen_sha256=7121c90f7566176c3a4c1ac40819d15754892eb77a1e1ccc488b2d2dafac67c2
2026-12-02 15:44:54 UTC  CROP  P31 P31_c03.jpg scan_box=576,1100,721,1178 size=700x377
2026-12-02 15:44:55 UTC  CROP  X02 X02_c01.jpg scan_box=1122,261,1214,305 size=700x335 on=G01
2026-12-02 15:47:02 UTC  APPLY  places=21 changed=15 page_sha256=f330eed3d3abbb8082798736e026548a43e7a352c40bf604fc83d71a62d14f49 answers_sha256=3d5346a8341db2dc1ad6c70c52aab36ae5385e081dcfb17795d0780139e5e05a unknown_commands=0
2026-12-02 15:47:02 UTC  DONE  all conditions hold
```
