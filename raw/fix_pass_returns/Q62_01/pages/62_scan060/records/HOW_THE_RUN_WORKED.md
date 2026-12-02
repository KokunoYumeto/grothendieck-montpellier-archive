# How the run worked: Q62_01_62_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_01_62_060

Page: cote 62, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 24 |
| medium | 6 |

Flags (out/flags.tsv): 12.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:41 UTC  PLACES  places=30 pictures=3 his=0 placed_by_map=37
2026-12-02 11:57:26 UTC  CROP  P01 P01_c01.jpg scan_box=1269,178,1505,256 size=700x231
2026-12-02 11:57:27 UTC  CROP  P04 P04_c01.jpg scan_box=91,214,182,282 size=700x523
2026-12-02 11:57:27 UTC  CROP  P07 P07_c01.jpg scan_box=1421,325,1670,429 size=700x292
2026-12-02 11:57:27 UTC  CROP  P08 P08_c01.jpg scan_box=165,348,875,431 size=700x82
2026-12-02 11:57:27 UTC  CROP  P08 P08_c02.jpg scan_box=876,354,1508,441 size=700x96
2026-12-02 11:57:27 UTC  CROP  P09 P09_c01.jpg scan_box=117,468,867,564 size=700x90
2026-12-02 11:57:28 UTC  CROP  P12 P12_c01.jpg scan_box=947,549,1240,637 size=700x210
2026-12-02 11:57:28 UTC  CROP  P13 P13_c01.jpg scan_box=475,630,847,738 size=700x203
2026-12-02 11:57:28 UTC  CROP  P14 P14_c01.jpg scan_box=322,721,644,815 size=700x204
2026-12-02 11:57:28 UTC  CROP  P15 P15_c01.jpg scan_box=761,732,1071,840 size=700x244
2026-12-02 11:57:29 UTC  CROP  P16 P16_c01.jpg scan_box=1150,763,1322,853 size=700x366
2026-12-02 11:57:29 UTC  CROP  P18 P18_c01.jpg scan_box=1193,826,1568,969 size=700x267
2026-12-02 11:57:29 UTC  CROP  P19 P19_c01.jpg scan_box=533,904,758,1016 size=700x348
2026-12-02 11:57:29 UTC  CROP  P20 P20_c01.jpg scan_box=1320,966,1652,1069 size=700x217
2026-12-02 11:57:30 UTC  CROP  P21 P21_c01.jpg scan_box=411,991,520,1076 size=700x546
2026-12-02 11:57:30 UTC  CROP  P22 P22_c01.jpg scan_box=705,1006,824,1081 size=700x441
2026-12-02 11:57:30 UTC  CROP  P23 P23_c01.jpg scan_box=1569,1057,1673,1173 size=628x700
2026-12-02 11:57:30 UTC  CROP  P23 P23_c02.jpg scan_box=98,1039,791,1117 size=700x79
2026-12-02 11:57:30 UTC  CROP  P24 P24_c01.jpg scan_box=917,1126,1259,1205 size=700x162
2026-12-02 11:57:31 UTC  CROP  P25 P25_c01.jpg scan_box=1451,1159,1606,1246 size=700x393
2026-12-02 11:57:31 UTC  CROP  P26 P26_c01.jpg scan_box=912,1195,1033,1278 size=700x480
2026-12-02 11:57:31 UTC  CROP  P27 P27_c01.jpg scan_box=795,1362,1241,1491 size=700x202
2026-12-02 11:57:31 UTC  CROP  P28 P28_c01.jpg scan_box=118,1432,237,1536 size=700x612
2026-12-02 11:57:32 UTC  CROP  P29 P29_c01.jpg scan_box=936,1478,1088,1551 size=700x336
2026-12-02 11:57:32 UTC  CROP  P29 P29_c02.jpg scan_box=202,1499,820,1598 size=700x112
2026-12-02 11:57:32 UTC  CROP  P30 P30_c01.jpg scan_box=1429,1617,1677,1713 size=700x271
2026-12-02 11:57:32 UTC  CROP  P31 P31_c01.jpg scan_box=1408,1681,1653,1780 size=700x283
2026-12-02 11:57:33 UTC  CROP  P32 P32_c01.jpg scan_box=1347,1763,1662,1849 size=700x191
2026-12-02 11:57:33 UTC  CROP  P33 P33_c01.jpg scan_box=479,1871,632,1970 size=700x453
2026-12-02 11:57:33 UTC  CROP  P34 P34_c01.jpg scan_box=291,1938,458,2022 size=700x352
2026-12-02 11:57:33 UTC  CROP  P35 P35_c01.jpg scan_box=450,1939,612,2023 size=700x363
2026-12-02 11:57:34 UTC  CROP  P36 P36_c01.jpg scan_box=1314,1964,1513,2049 size=700x299
2026-12-02 11:57:34 UTC  CROP  P37 P37_c01.jpg scan_box=716,2023,868,2091 size=700x313
2026-12-02 12:01:57 UTC  READINGS  places=30 letters=58 seen_sha256=bc0b85c6dda60ad81755358e640f0139c60181ef0acd58ee74ca1bbb8af43e0a
2026-12-02 12:05:32 UTC  CROP  X01 X01_c01.jpg scan_box=843,1384,916,1478 size=544x700 on=G02
2026-12-02 12:08:47 UTC  APPLY  places=30 changed=19 page_sha256=26e310fe10f8d7bfe59755fe7a95a623e652b6898bf905223a80bd1fb2c4686b answers_sha256=73cda5e89b3efdcfc4f5fb18c45dcbbcb97a11be2374524af647c64cc7a18e9f unknown_commands=0
2026-12-02 12:08:47 UTC  DONE  all conditions hold
2026-12-02 12:16:22 UTC  DONE  all conditions hold
```
