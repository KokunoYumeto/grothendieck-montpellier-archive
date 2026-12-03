# How the run worked: Q57_27_57_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_27_57_154

Page: cote 57, scan 154. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 55 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 58 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

55 places listed.

| by choice | places |
|---|---|
| a letter | 55 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 49 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 55 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 55 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:14:01 UTC  PLACES  places=55 pictures=7 his=0 placed_by_map=56
2026-12-03 12:16:33 UTC  CROP  P01 P01_c01.jpg scan_box=648,1926,805,1977 size=700x227 on=G07
2026-12-03 12:16:33 UTC  CROP  P02 P02_c01.jpg scan_box=1290,1885,1475,1933 size=700x182 on=G07
2026-12-03 12:16:34 UTC  CROP  P03 P03_c01.jpg scan_box=946,1884,1199,1935 size=700x141 on=G07
2026-12-03 12:16:34 UTC  CROP  P04 P04_c01.jpg scan_box=778,1886,867,1934 size=700x378 on=G07
2026-12-03 12:16:34 UTC  CROP  P05 P05_c01.jpg scan_box=645,1885,773,1936 size=700x279 on=G07
2026-12-03 12:16:34 UTC  CROP  P06 P06_c01.jpg scan_box=393,1886,496,1938 size=700x353 on=G07
2026-12-03 12:16:34 UTC  CROP  P07 P07_c01.jpg scan_box=804,1849,923,1895 size=700x271 on=G07
2026-12-03 12:16:34 UTC  CROP  P08 P08_c01.jpg scan_box=321,1851,404,1895 size=700x371 on=G07
2026-12-03 12:16:34 UTC  CROP  P09 P09_c01.jpg scan_box=702,1811,800,1857 size=700x329 on=G07
2026-12-03 12:16:35 UTC  CROP  P10 P10_c01.jpg scan_box=824,1622,1080,1672 size=700x137 on=G06
2026-12-03 12:16:35 UTC  CROP  P12 P12_c01.jpg scan_box=423,1579,616,1622 size=700x156 on=G06
2026-12-03 12:16:35 UTC  CROP  P13 P13_c01.jpg scan_box=814,1298,963,1347 size=700x230 on=G05
2026-12-03 12:16:35 UTC  CROP  P14 P14_c01.jpg scan_box=322,1297,532,1348 size=700x170 on=G05
2026-12-03 12:16:35 UTC  CROP  P15 P15_c01.jpg scan_box=1309,1257,1356,1299 size=700x626 on=G05
2026-12-03 12:16:35 UTC  CROP  P16 P16_c01.jpg scan_box=970,1258,1012,1308 size=588x700 on=G05
2026-12-03 12:16:36 UTC  CROP  P17 P17_c01.jpg scan_box=897,1257,945,1308 size=659x700 on=G05
2026-12-03 12:16:36 UTC  CROP  P18 P18_c01.jpg scan_box=821,1257,859,1300 size=619x700 on=G05
2026-12-03 12:16:36 UTC  CROP  P19 P19_c01.jpg scan_box=719,1257,763,1301 size=700x700 on=G05
2026-12-03 12:16:36 UTC  CROP  P20 P20_c01.jpg scan_box=435,1259,472,1305 size=563x700 on=G05
2026-12-03 12:16:36 UTC  CROP  P21 P21_c01.jpg scan_box=706,1182,748,1228 size=639x700 on=G04
2026-12-03 12:16:36 UTC  CROP  P22 P22_c01.jpg scan_box=318,1179,471,1229 size=700x229 on=G04
2026-12-03 12:16:36 UTC  CROP  P23 P23_c01.jpg scan_box=1241,1105,1327,1151 size=700x374 on=G04
2026-12-03 12:16:37 UTC  CROP  P24 P24_c01.jpg scan_box=1008,1033,1042,1074 size=580x700 on=G03
2026-12-03 12:16:37 UTC  CROP  P25 P25_c01.jpg scan_box=683,1029,780,1072 size=700x310 on=G03
2026-12-03 12:16:37 UTC  CROP  P26 P26_c01.jpg scan_box=529,1028,648,1074 size=700x271 on=G03
2026-12-03 12:16:37 UTC  CROP  P27 P27_c01.jpg scan_box=1327,992,1370,1031 size=700x635 on=G03
2026-12-03 12:16:37 UTC  CROP  P28 P28_c01.jpg scan_box=359,991,644,1035 size=700x108 on=G03
2026-12-03 12:17:19 UTC  CROP  P29 P29_c01.jpg scan_box=1161,951,1203,991 size=700x667 on=G03
2026-12-03 12:17:19 UTC  CROP  P30 P30_c01.jpg scan_box=1089,951,1135,993 size=700x639 on=G03
2026-12-03 12:17:19 UTC  CROP  P31 P31_c01.jpg scan_box=1013,951,1062,994 size=700x614 on=G03
2026-12-03 12:17:19 UTC  CROP  P32 P32_c01.jpg scan_box=898,951,948,993 size=700x588 on=G03
2026-12-03 12:17:20 UTC  CROP  P33 P33_c01.jpg scan_box=656,951,696,996 size=622x700 on=G03
2026-12-03 12:17:20 UTC  CROP  P34 P34_c01.jpg scan_box=655,914,691,953 size=646x700 on=G02
2026-12-03 12:17:20 UTC  CROP  P35 P35_c01.jpg scan_box=927,875,1059,919 size=700x233 on=G02
2026-12-03 12:17:20 UTC  CROP  P36 P36_c01.jpg scan_box=798,875,925,919 size=700x243 on=G02
2026-12-03 12:17:20 UTC  CROP  P37 P37_c01.jpg scan_box=326,875,463,918 size=700x220 on=G02
2026-12-03 12:17:20 UTC  CROP  P38 P38_c01.jpg scan_box=1075,834,1120,877 size=700x669 on=G02
2026-12-03 12:17:20 UTC  CROP  P39 P39_c01.jpg scan_box=322,835,447,880 size=700x252 on=G02
2026-12-03 12:17:21 UTC  CROP  P40 P40_c01.jpg scan_box=1175,797,1364,838 size=700x152 on=G02
2026-12-03 12:17:21 UTC  CROP  P41 P41_c01.jpg scan_box=407,797,440,836 size=592x700 on=G02
2026-12-03 12:17:21 UTC  CROP  P42 P42_c01.jpg scan_box=1078,757,1205,800 size=700x237 on=G02
2026-12-03 12:17:21 UTC  CROP  P43 P43_c01.jpg scan_box=572,757,719,800 size=700x205 on=G02
2026-12-03 12:17:21 UTC  CROP  P44 P44_c01.jpg scan_box=1144,718,1184,761 size=651x700 on=G02
2026-12-03 12:17:21 UTC  CROP  P45 P45_c01.jpg scan_box=1059,720,1098,762 size=650x700 on=G02
2026-12-03 12:17:22 UTC  CROP  P46 P46_c01.jpg scan_box=528,720,628,762 size=700x294 on=G02
2026-12-03 12:17:22 UTC  CROP  P47 P47_c01.jpg scan_box=1321,689,1480,725 size=700x158 on=G02
2026-12-03 12:17:22 UTC  CROP  P48 P48_c01.jpg scan_box=929,689,966,727 size=682x700 on=G02
2026-12-03 12:17:22 UTC  CROP  P49 P49_c01.jpg scan_box=929,604,969,648 size=636x700 on=G01
2026-12-03 12:17:22 UTC  CROP  P50 P50_c01.jpg scan_box=1079,567,1398,611 size=700x97 on=G01
2026-12-03 12:17:22 UTC  CROP  P51 P51_c01.jpg scan_box=324,565,527,610 size=700x155 on=G01
2026-12-03 12:17:22 UTC  CROP  P52 P52_c01.jpg scan_box=1171,525,1213,572 size=626x700 on=G01
2026-12-03 12:17:23 UTC  CROP  P53 P53_c01.jpg scan_box=1102,527,1139,571 size=589x700 on=G01
2026-12-03 12:17:23 UTC  CROP  P54 P54_c01.jpg scan_box=651,525,688,571 size=563x700 on=G01
2026-12-03 12:17:23 UTC  CROP  P55 P55_c01.jpg scan_box=1290,490,1394,535 size=700x303 on=G01
2026-12-03 12:17:23 UTC  CROP  P56 P56_c01.jpg scan_box=651,426,1179,495 size=700x91 on=page.jpg
2026-12-03 12:18:09 UTC  CROP  P47 P47_c02.jpg scan_box=1319,682,1484,722 size=700x170 on=G01
2026-12-03 12:18:09 UTC  CROP  P50 P50_c02.jpg scan_box=1154,563,1215,611 size=700x551 on=G01
2026-12-03 12:18:09 UTC  CROP  P56 P56_c02.jpg scan_box=876,430,941,487 size=700x614 on=page.jpg
2026-12-03 12:19:00 UTC  READINGS  places=55 letters=110 seen_sha256=88bfff490e5737a566b9a200c4717a29cec9743b1ab21520d079629632944c5e
2026-12-03 12:22:50 UTC  APPLY  places=55 changed=0 page_sha256=8f1f3e2f3af7f469b7ec7bf3ba69e8cc91407f8404b628608d3a218b23097615 answers_sha256=39e22ec57f8afe48e5e20691ce0da9f2ee99119b32430910bfc30e2a4867aabb unknown_commands=0
2026-12-03 12:22:51 UTC  DONE  all conditions hold
2026-12-03 12:28:30 UTC  DONE  all conditions hold
```
