# How the run worked: Q127_02_127_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_02_127_010

Page: cote 127, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 13 |
| low | 9 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:31 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=36
2026-12-02 11:36:41 UTC  CROP  P01 P01_c01.jpg scan_box=1595,21,1658,90 size=639x700
2026-12-02 11:36:41 UTC  CROP  P02 P02_c01.jpg scan_box=347,25,784,112 size=700x139
2026-12-02 11:36:41 UTC  CROP  P04 P04_c01.jpg scan_box=669,104,780,176 size=700x454
2026-12-02 11:36:41 UTC  CROP  P08 P08_c01.jpg scan_box=210,259,377,329 size=700x293
2026-12-02 11:36:42 UTC  CROP  P09 P09_c01.jpg scan_box=355,253,591,328 size=700x222
2026-12-02 11:36:42 UTC  CROP  P10 P10_c01.jpg scan_box=597,242,994,315 size=700x129
2026-12-02 11:36:42 UTC  CROP  P14 P14_c01.jpg scan_box=1009,689,1518,793 size=700x143
2026-12-02 11:36:42 UTC  CROP  P16 P16_c01.jpg scan_box=1266,803,1602,870 size=700x140
2026-12-02 11:36:42 UTC  CROP  P17 P17_c01.jpg scan_box=826,932,1024,1011 size=700x279
2026-12-02 11:36:43 UTC  CROP  P18 P18_c01.jpg scan_box=830,967,1283,1074 size=700x165
2026-12-02 11:36:43 UTC  CROP  P19 P19_c01.jpg scan_box=1501,1000,1651,1070 size=700x327
2026-12-02 11:36:43 UTC  CROP  P20 P20_c01.jpg scan_box=1300,1045,1618,1155 size=700x242
2026-12-02 11:36:43 UTC  CROP  P21 P21_c01.jpg scan_box=733,1126,1357,1235 size=700x122
2026-12-02 11:36:43 UTC  CROP  P22 P22_c01.jpg scan_box=255,1221,754,1289 size=700x95
2026-12-02 11:36:44 UTC  CROP  P23 P23_c01.jpg scan_box=1154,1183,1307,1260 size=700x352
2026-12-02 11:36:44 UTC  CROP  P24 P24_c01.jpg scan_box=1435,1186,1516,1265 size=700x683
2026-12-02 11:36:44 UTC  CROP  P25 P25_c01.jpg scan_box=240,1263,862,1344 size=700x91
2026-12-02 11:36:44 UTC  CROP  P26 P26_c01.jpg scan_box=519,1342,721,1403 size=700x211
2026-12-02 11:36:44 UTC  CROP  P27 P27_c01.jpg scan_box=863,1310,1059,1382 size=700x257
2026-12-02 11:36:44 UTC  CROP  P28 P28_c01.jpg scan_box=1400,1277,1542,1358 size=700x399
2026-12-02 11:36:45 UTC  CROP  P29 P29_c01.jpg scan_box=252,1429,434,1501 size=700x277
2026-12-02 11:36:45 UTC  CROP  P30 P30_c01.jpg scan_box=244,1471,427,1557 size=700x329
2026-12-02 11:36:45 UTC  CROP  P32 P32_c01.jpg scan_box=989,1577,1264,1639 size=700x158
2026-12-02 11:36:45 UTC  CROP  P33 P33_c01.jpg scan_box=963,1610,1635,1741 size=700x136
2026-12-02 11:36:45 UTC  CROP  P34 P34_c01.jpg scan_box=325,1798,727,1908 size=700x192
2026-12-02 11:36:46 UTC  CROP  P35 P35_c01.jpg scan_box=19,2019,273,2144 size=700x344
2026-12-02 11:36:46 UTC  CROP  P36 P36_c01.jpg scan_box=525,2049,868,2111 size=700x127
2026-12-02 11:36:46 UTC  CROP  P37 P37_c01.jpg scan_box=19,901,223,1043 size=700x487 on=G02
2026-12-02 11:36:46 UTC  CROP  P38 P38_c01.jpg scan_box=23,1105,259,1272 size=700x495 on=G02
2026-12-02 11:36:47 UTC  CROP  P39 P39_c01.jpg scan_box=5,1322,271,1642 size=582x700 on=G04
2026-12-02 11:36:47 UTC  CROP  P40 P40_c01.jpg scan_box=849,951,1031,1082 size=700x504 on=G03
2026-12-02 11:36:47 UTC  CROP  P41 P41_c01.jpg scan_box=231,1436,421,1555 size=700x438 on=G04
2026-12-02 11:36:47 UTC  CROP  P43 P43_c01.jpg scan_box=25,2037,564,2148 size=700x144 on=G04
2026-12-02 11:37:49 UTC  CROP  P23 P23_c02.jpg scan_box=1003,1199,1162,1273 size=700x326
2026-12-02 11:37:49 UTC  CROP  P34 P34_c02.jpg scan_box=656,1809,1144,1926 size=700x168
2026-12-02 11:37:49 UTC  CROP  P35 P35_c02.jpg scan_box=271,2004,494,2072 size=700x213
2026-12-02 11:38:37 UTC  READINGS  places=33 letters=64 seen_sha256=bc0b4c84f7a82d9db4dd8971c00d95ad82007408d16b14f77f9faae5816c8ec1
2026-12-02 11:40:25 UTC  CROP  X01 X01_c01.jpg scan_box=1045,315,1150,381 size=700x440 on=G01
2026-12-02 11:44:09 UTC  APPLY  places=33 changed=13 page_sha256=de285db17d416795814b2333fa84f1fc3edd7ed2286fa9bbc4e1cc17533ddf5e answers_sha256=815d99264e10ece2b44641aa6255785987f0d9a6efe7e02e6c85d10ccc9a1ccb unknown_commands=0
2026-12-02 11:44:09 UTC  DONE  all conditions hold
2026-12-02 12:01:18 UTC  DONE  all conditions hold
```
