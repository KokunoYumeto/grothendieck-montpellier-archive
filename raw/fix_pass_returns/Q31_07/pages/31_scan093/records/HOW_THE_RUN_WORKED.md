# How the run worked: Q31_07_31_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_07_31_093

Page: cote 31, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 13:40:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 23 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:22 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=35
2026-12-02 13:24:06 UTC  CROP  P02 P02_c01.jpg scan_box=1136,99,1650,268 size=700x230
2026-12-02 13:24:07 UTC  CROP  P03 P03_c01.jpg scan_box=971,278,1097,363 size=700x472
2026-12-02 13:24:07 UTC  CROP  P04 P04_c01.jpg scan_box=1106,254,1553,353 size=700x155
2026-12-02 13:24:08 UTC  CROP  P05 P05_c01.jpg scan_box=505,362,1046,469 size=700x138
2026-12-02 13:24:08 UTC  CROP  P06 P06_c01.jpg scan_box=1293,382,1385,470 size=700x670
2026-12-02 13:24:09 UTC  CROP  P07 P07_c01.jpg scan_box=512,481,587,558 size=682x700
2026-12-02 13:24:09 UTC  CROP  P09 P09_c01.jpg scan_box=1071,588,1548,674 size=700x126
2026-12-02 13:24:09 UTC  CROP  P10 P10_c01.jpg scan_box=945,635,1435,755 size=700x171
2026-12-02 13:24:10 UTC  CROP  P11 P11_c01.jpg scan_box=606,802,733,876 size=700x408
2026-12-02 13:24:10 UTC  CROP  P13 P13_c01.jpg scan_box=607,845,934,955 size=700x235
2026-12-02 13:24:11 UTC  CROP  P14 P14_c01.jpg scan_box=1321,965,1618,1053 size=700x207
2026-12-02 13:24:40 UTC  CROP  P15 P15_c01.jpg scan_box=1029,1048,1281,1143 size=700x264
2026-12-02 13:24:40 UTC  CROP  P16 P16_c01.jpg scan_box=838,1159,1113,1238 size=700x201
2026-12-02 13:24:41 UTC  CROP  P18 P18_c01.jpg scan_box=1253,1149,1544,1225 size=700x183
2026-12-02 13:24:41 UTC  CROP  P19 P19_c01.jpg scan_box=1522,1146,1650,1233 size=700x476
2026-12-02 13:24:42 UTC  CROP  P20 P20_c01.jpg scan_box=456,1195,1066,1292 size=700x111
2026-12-02 13:24:42 UTC  CROP  P21 P21_c01.jpg scan_box=710,1350,846,1431 size=700x417
2026-12-02 13:24:43 UTC  CROP  P22 P22_c01.jpg scan_box=855,1345,1120,1436 size=700x240
2026-12-02 13:24:43 UTC  CROP  P23 P23_c01.jpg scan_box=530,1457,628,1551 size=700x671
2026-12-02 13:24:44 UTC  CROP  P25 P25_c01.jpg scan_box=278,1567,593,1663 size=700x213
2026-12-02 13:24:44 UTC  CROP  P26 P26_c01.jpg scan_box=805,1546,1260,1665 size=700x183
2026-12-02 13:24:45 UTC  CROP  P27 P27_c01.jpg scan_box=1307,1538,1463,1626 size=700x395
2026-12-02 13:24:45 UTC  CROP  P28 P28_c01.jpg scan_box=1147,1637,1370,1721 size=700x264
2026-12-02 13:24:47 UTC  CROP  P29 P29_c01.jpg scan_box=313,1733,592,1839 size=700x266
2026-12-02 13:24:47 UTC  CROP  P30 P30_c01.jpg scan_box=331,1827,543,1923 size=700x317
2026-12-02 13:24:48 UTC  CROP  P31 P31_c01.jpg scan_box=1361,1806,1484,1887 size=700x461
2026-12-02 13:24:49 UTC  CROP  P32 P32_c01.jpg scan_box=597,1895,1054,1995 size=700x153
2026-12-02 13:24:49 UTC  CROP  P33 P33_c01.jpg scan_box=677,2025,940,2098 size=700x194
2026-12-02 13:24:50 UTC  CROP  P35 P35_c01.jpg scan_box=507,2091,718,2164 size=700x242
2026-12-02 13:26:00 UTC  CROP  P36 P36_c01.jpg scan_box=22,866,323,1087 size=700x514
2026-12-02 13:26:00 UTC  CROP  P36 P36_c02.jpg scan_box=20,1247,364,1490 size=700x494
2026-12-02 13:28:45 UTC  READINGS  places=33 letters=65 seen_sha256=86bd65bdf2f6adb8a1a771693126a214a2f401458f152d6da4cee205186ec373
2026-12-02 13:30:06 UTC  CROP  X01 X01_c01.jpg scan_box=1337,1972,1501,2046 size=700x316 on=G04
2026-12-02 13:30:07 UTC  CROP  P13 P13_c02.jpg scan_box=690,859,860,907 size=700x198
2026-12-02 13:30:07 UTC  CROP  P36 P36_c03.jpg scan_box=22,967,315,1267 size=684x700
2026-12-02 13:35:31 UTC  CROP  X01 X01_c02.jpg scan_box=501,1655,578,1739 size=642x700 on=G04
2026-12-02 13:35:32 UTC  CROP  P27 P27_c02.jpg scan_box=1434,677,1524,749 size=700x560 on=G02
2026-12-02 13:38:38 UTC  APPLY  places=33 changed=9 page_sha256=b0f252411710e03774fd29db4b0d59e873ea6af4396fb637da7043f4af7a2fc1 answers_sha256=33402234ae6a6e11fbbba10b88a4a4400df40a162148403f8a276677a2beca2c unknown_commands=0
2026-12-02 13:38:38 UTC  DONE  all conditions hold
2026-12-02 13:40:55 UTC  DONE  all conditions hold
```
