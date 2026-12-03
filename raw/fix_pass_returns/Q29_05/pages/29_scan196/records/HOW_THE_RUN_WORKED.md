# How the run worked: Q29_05_29_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_05_29_196

Page: cote 29, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 08:53:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 30 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 24 |
| kept, without a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:47:41 UTC  PLACES  places=34 pictures=5 his=2 placed_by_map=46
2026-12-03 08:48:37 UTC  CROP  P02 P02_c01.jpg scan_box=790,71,1117,128 size=700x122
2026-12-03 08:48:37 UTC  CROP  P04 P04_c01.jpg scan_box=624,143,755,199 size=700x299
2026-12-03 08:48:37 UTC  CROP  P06 P06_c01.jpg scan_box=533,192,995,268 size=700x115
2026-12-03 08:48:38 UTC  CROP  P07 P07_c01.jpg scan_box=517,263,621,334 size=700x478
2026-12-03 08:48:38 UTC  CROP  P08 P08_c01.jpg scan_box=658,424,945,490 size=700x161
2026-12-03 08:48:38 UTC  CROP  P09 P09_c01.jpg scan_box=983,420,1244,496 size=700x204
2026-12-03 08:48:38 UTC  CROP  P10 P10_c01.jpg scan_box=534,578,640,656 size=700x515
2026-12-03 08:48:38 UTC  CROP  P12 P12_c01.jpg scan_box=1061,634,1196,705 size=700x368
2026-12-03 08:48:38 UTC  CROP  P13 P13_c01.jpg scan_box=1224,631,1664,702 size=700x113
2026-12-03 08:48:39 UTC  CROP  P14 P14_c01.jpg scan_box=268,726,371,784 size=700x394
2026-12-03 08:48:39 UTC  CROP  P18 P18_c01.jpg scan_box=1364,698,1673,762 size=700x145
2026-12-03 08:48:39 UTC  CROP  P19 P19_c01.jpg scan_box=592,779,726,868 size=700x465
2026-12-03 08:48:39 UTC  CROP  P20 P20_c01.jpg scan_box=1095,772,1605,845 size=700x100
2026-12-03 08:48:39 UTC  CROP  P23 P23_c01.jpg scan_box=1341,1249,1403,1316 size=648x700
2026-12-03 08:48:39 UTC  CROP  P24 P24_c01.jpg scan_box=1408,1250,1638,1340 size=700x274
2026-12-03 08:48:39 UTC  CROP  P25 P25_c01.jpg scan_box=524,1309,609,1390 size=700x667
2026-12-03 08:48:40 UTC  CROP  P29 P29_c01.jpg scan_box=1382,1378,1600,1444 size=700x212
2026-12-03 08:48:40 UTC  CROP  P31 P31_c01.jpg scan_box=1090,1475,1259,1539 size=700x265
2026-12-03 08:48:40 UTC  CROP  P33 P33_c01.jpg scan_box=518,1537,647,1629 size=700x499
2026-12-03 08:48:40 UTC  CROP  P34 P34_c01.jpg scan_box=977,1532,1100,1614 size=700x467
2026-12-03 08:48:40 UTC  CROP  P35 P35_c01.jpg scan_box=296,1652,414,1735 size=700x492
2026-12-03 08:48:40 UTC  CROP  P36 P36_c01.jpg scan_box=1272,1605,1357,1701 size=620x700
2026-12-03 08:48:41 UTC  CROP  P37 P37_c01.jpg scan_box=1400,1597,1502,1692 size=700x652
2026-12-03 08:48:41 UTC  CROP  P39 P39_c01.jpg scan_box=1239,1701,1474,1791 size=700x268
2026-12-03 08:48:41 UTC  CROP  P41 P41_c01.jpg scan_box=1271,1777,1408,1869 size=700x470
2026-12-03 08:48:41 UTC  CROP  P45 P45_c01.jpg scan_box=597,2053,813,2132 size=700x256
2026-12-03 08:49:42 UTC  READINGS  places=34 letters=68 seen_sha256=7c4c8a7e4dbcad11a2ea4d322c7dd7a0f615f6278c9df1ec410cbcbb5a3d4671
2026-12-03 08:50:58 UTC  CROP  P06 P06_c02.jpg scan_box=1018,205,1202,268 size=700x240
2026-12-03 08:50:58 UTC  CROP  X01 X01_c01.jpg scan_box=1223,1060,1401,1130 size=700x275 on=G03
2026-12-03 08:50:58 UTC  CROP  X02 X02_c01.jpg scan_box=925,858,1087,926 size=700x294 on=G03
2026-12-03 08:50:59 UTC  CROP  P15 P15_c01.jpg scan_box=427,716,534,793 size=700x504
2026-12-03 08:50:59 UTC  CROP  P03 P03_c01.jpg scan_box=1271,80,1343,143 size=700x612
2026-12-03 08:50:59 UTC  CROP  P22 P22_c01.jpg scan_box=374,1262,561,1331 size=700x258
2026-12-03 08:51:54 UTC  CROP  X02 X02_c02.jpg scan_box=1271,80,1343,143 size=700x612 on=G01
2026-12-03 08:51:54 UTC  CROP  X03 X03_c01.jpg scan_box=283,869,492,940 size=700x238 on=G03
2026-12-03 08:53:19 UTC  APPLY  places=34 changed=4 page_sha256=d16d00e1a05b0a5380dccff546bd17e36a3d9325b275a6e46a6c25eae6775228 answers_sha256=217745698d9c6d13fc7d56aa55bb56e9ce5d8cc4c23d02519f7ceffa0514e3f1 unknown_commands=0
2026-12-03 08:53:19 UTC  DONE  all conditions hold
```
