# How the run worked: Q119_12_119_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_12_119_160

Page: cote 119, scan 160. Written by tools/done.py from out/progress.log, 2026-12-02 20:16:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 20:04:33 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=40
2026-12-02 20:06:14 UTC  CROP  P01 P01_c01.jpg scan_box=945,108,1051,171 size=700x416
2026-12-02 20:06:14 UTC  CROP  P03 P03_c01.jpg scan_box=1158,186,1417,256 size=700x189
2026-12-02 20:06:14 UTC  CROP  P03 P03_c02.jpg scan_box=794,214,960,313 size=700x417
2026-12-02 20:06:14 UTC  CROP  P04 P04_c01.jpg scan_box=995,303,1182,391 size=700x329
2026-12-02 20:06:15 UTC  CROP  P06 P06_c01.jpg scan_box=1056,424,1232,484 size=700x239
2026-12-02 20:06:15 UTC  CROP  P09 P09_c01.jpg scan_box=1404,555,1584,626 size=700x276
2026-12-02 20:06:15 UTC  CROP  P12 P12_c01.jpg scan_box=870,686,1202,803 size=700x247
2026-12-02 20:06:15 UTC  CROP  P14 P14_c01.jpg scan_box=1467,720,1666,841 size=700x426
2026-12-02 20:06:15 UTC  CROP  P14 P14_c02.jpg scan_box=1503,811,1666,884 size=700x313
2026-12-02 20:06:16 UTC  CROP  P15 P15_c01.jpg scan_box=442,755,579,842 size=700x445
2026-12-02 20:06:16 UTC  CROP  P17 P17_c01.jpg scan_box=1220,789,1439,872 size=700x265
2026-12-02 20:06:16 UTC  CROP  P17 P17_c02.jpg scan_box=278,827,535,892 size=700x177
2026-12-02 20:06:16 UTC  CROP  P18 P18_c01.jpg scan_box=930,856,1354,948 size=700x152
2026-12-02 20:06:16 UTC  CROP  P18 P18_c02.jpg scan_box=1342,858,1519,943 size=700x336
2026-12-02 20:06:16 UTC  CROP  P19 P19_c01.jpg scan_box=638,901,1160,985 size=700x113 on=G03
2026-12-02 20:06:17 UTC  CROP  P20 P20_c01.jpg scan_box=907,961,1191,1043 size=700x202 on=G03
2026-12-02 20:06:17 UTC  CROP  P20 P20_c02.jpg scan_box=1432,945,1637,1045 size=700x341 on=G03
2026-12-02 20:06:17 UTC  CROP  P24 P24_c01.jpg scan_box=998,1079,1379,1162 size=700x152
2026-12-02 20:06:17 UTC  CROP  P25 P25_c01.jpg scan_box=863,1169,1125,1256 size=700x232
2026-12-02 20:06:17 UTC  CROP  P25 P25_c02.jpg scan_box=1144,1168,1361,1253 size=700x274
2026-12-02 20:06:18 UTC  CROP  P26 P26_c01.jpg scan_box=882,1244,1318,1334 size=700x144
2026-12-02 20:06:18 UTC  CROP  P26 P26_c02.jpg scan_box=1330,1244,1490,1347 size=700x451
2026-12-02 20:06:18 UTC  CROP  P28 P28_c01.jpg scan_box=971,1431,1262,1516 size=700x204
2026-12-02 20:06:18 UTC  CROP  P30 P30_c01.jpg scan_box=946,1482,1368,1568 size=700x143
2026-12-02 20:06:19 UTC  CROP  P31 P31_c01.jpg scan_box=606,1594,871,1698 size=700x275
2026-12-02 20:06:19 UTC  CROP  P31 P31_c02.jpg scan_box=630,1696,866,1781 size=700x252
2026-12-02 20:06:19 UTC  CROP  P31 P31_c03.jpg scan_box=1152,1610,1364,1695 size=700x281
2026-12-02 20:06:19 UTC  CROP  P33 P33_c01.jpg scan_box=345,1902,747,1957 size=700x96
2026-12-02 20:06:19 UTC  CROP  P34 P34_c01.jpg scan_box=367,1940,746,2017 size=700x142
2026-12-02 20:06:20 UTC  CROP  P35 P35_c01.jpg scan_box=359,2053,467,2106 size=700x344
2026-12-02 20:06:20 UTC  CROP  P36 P36_c01.jpg scan_box=410,2040,710,2111 size=700x166
2026-12-02 20:06:20 UTC  CROP  P39 P39_c01.jpg scan_box=340,2253,731,2328 size=700x134
2026-12-02 20:06:20 UTC  CROP  P40 P40_c01.jpg scan_box=1275,2245,1469,2330 size=700x307
2026-12-02 20:09:36 UTC  CROP  P06 P06_c02.jpg scan_box=1115,415,1295,507 size=700x358 on=G01
2026-12-02 20:10:08 UTC  READINGS  places=26 letters=49 seen_sha256=19bdb52f15d417dcfa9c49d79ac375b568a8d0265b443e82df34a39778a22758
2026-12-02 20:10:27 UTC  CROP  P41 P41_c01.jpg scan_box=827,224,978,320 size=700x445 on=G01
2026-12-02 20:10:27 UTC  CROP  P42 P42_c01.jpg scan_box=843,1944,1021,2023 size=700x311 on=G05
2026-12-02 20:10:27 UTC  CROP  P26 P26_c03.jpg scan_box=1300,1279,1674,1573 size=700x550 on=G03
2026-12-02 20:10:28 UTC  CROP  P42 P42_c02.jpg scan_box=1040,1952,1470,2021 size=700x112 on=G05
2026-12-02 20:14:32 UTC  APPLY  places=26 changed=18 page_sha256=73f50ff0275e1382e9d3930223eb8a549c5a53e9722470488b3e6111f76768c4 answers_sha256=272dfa0a80453bfba5476d8e13972deb77236d8645b23a45d5d6dab76fa8f695 unknown_commands=0
2026-12-02 20:14:32 UTC  DONE  all conditions hold
2026-12-02 20:15:28 UTC  APPLY  places=26 changed=18 page_sha256=73f50ff0275e1382e9d3930223eb8a549c5a53e9722470488b3e6111f76768c4 answers_sha256=bd74f661c53a554e38fb80ed9d3d05c2a9ee738b9cfcf478a5a668d5ab26d2d9 unknown_commands=0
2026-12-02 20:15:28 UTC  DONE  all conditions hold
2026-12-02 20:16:17 UTC  DONE  all conditions hold
```
