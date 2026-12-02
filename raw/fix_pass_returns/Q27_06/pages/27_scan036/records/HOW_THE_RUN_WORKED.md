# How the run worked: Q27_06_27_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_06_27_036

Page: cote 27, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 21 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:07 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=54
2026-12-02 09:02:15 UTC  CROP  P01 P01_c01.jpg scan_box=1038,85,1251,163 size=700x256
2026-12-02 09:02:16 UTC  CROP  P02 P02_c01.jpg scan_box=1323,21,1557,92 size=700x212
2026-12-02 09:02:16 UTC  CROP  P03 P03_c01.jpg scan_box=820,194,893,244 size=700x479
2026-12-02 09:02:16 UTC  CROP  P07 P07_c01.jpg scan_box=862,390,1311,473 size=700x129
2026-12-02 09:02:16 UTC  CROP  P08 P08_c01.jpg scan_box=1368,383,1562,455 size=700x260
2026-12-02 09:02:16 UTC  CROP  P10 P10_c01.jpg scan_box=467,536,575,609 size=700x473
2026-12-02 09:02:16 UTC  CROP  P13 P13_c01.jpg scan_box=929,705,1177,803 size=700x277
2026-12-02 09:02:17 UTC  CROP  P15 P15_c01.jpg scan_box=1231,696,1585,796 size=700x198
2026-12-02 09:02:17 UTC  CROP  P16 P16_c01.jpg scan_box=1011,826,1222,890 size=700x212
2026-12-02 09:02:17 UTC  CROP  P17 P17_c01.jpg scan_box=1323,816,1461,876 size=700x304 on=G03
2026-12-02 09:02:17 UTC  CROP  P18 P18_c01.jpg scan_box=351,962,465,1017 size=700x338 on=G03
2026-12-02 09:02:17 UTC  CROP  P20 P20_c01.jpg scan_box=1184,902,1548,969 size=700x129
2026-12-02 09:02:17 UTC  CROP  P21 P21_c01.jpg scan_box=1283,846,1669,928 size=700x149
2026-12-02 09:02:17 UTC  CROP  P22 P22_c01.jpg scan_box=347,995,680,1049 size=700x114
2026-12-02 09:02:18 UTC  CROP  P23 P23_c01.jpg scan_box=776,998,1291,1066 size=700x92
2026-12-02 09:02:18 UTC  CROP  P24 P24_c01.jpg scan_box=1028,1039,1192,1094 size=700x235
2026-12-02 09:02:18 UTC  CROP  P26 P26_c01.jpg scan_box=1320,998,1407,1051 size=700x426
2026-12-02 09:02:18 UTC  CROP  P27 P27_c01.jpg scan_box=1544,1001,1647,1053 size=700x353
2026-12-02 09:02:18 UTC  CROP  P28 P28_c01.jpg scan_box=611,1102,814,1167 size=700x224
2026-12-02 09:02:18 UTC  CROP  P30 P30_c01.jpg scan_box=536,1179,848,1243 size=700x144
2026-12-02 09:02:19 UTC  CROP  P31 P31_c01.jpg scan_box=1447,1121,1648,1191 size=700x244
2026-12-02 09:02:19 UTC  CROP  P36 P36_c01.jpg scan_box=497,1392,926,1479 size=700x142
2026-12-02 09:02:19 UTC  CROP  P37 P37_c01.jpg scan_box=1377,1459,1543,1532 size=700x308
2026-12-02 09:02:19 UTC  CROP  P40 P40_c01.jpg scan_box=907,1572,1047,1664 size=700x460
2026-12-02 09:02:19 UTC  CROP  P43 P43_c01.jpg scan_box=847,1670,1003,1757 size=700x390 on=G04
2026-12-02 09:02:19 UTC  CROP  P47 P47_c01.jpg scan_box=522,1971,1084,2052 size=700x101
2026-12-02 09:02:20 UTC  CROP  P48 P48_c01.jpg scan_box=1432,1872,1658,2019 size=700x455
2026-12-02 09:02:20 UTC  CROP  P49 P49_c01.jpg scan_box=373,2062,466,2123 size=700x459
2026-12-02 09:02:20 UTC  CROP  P50 P50_c01.jpg scan_box=449,2055,678,2114 size=700x180
2026-12-02 09:02:20 UTC  CROP  P55 P55_c01.jpg scan_box=148,1102,473,1388 size=700x616 on=page.jpg
2026-12-02 09:02:20 UTC  CROP  P56 P56_c01.jpg scan_box=57,424,341,548 size=700x306 on=G01
2026-12-02 09:02:21 UTC  CROP  P57 P57_c01.jpg scan_box=50,753,508,899 size=700x223
2026-12-02 09:04:52 UTC  READINGS  places=33 letters=65 seen_sha256=4c3822aa4b11a19789a121bbc0692222ebcf9001544b4390ae0324fe777cb2a2
2026-12-02 09:06:26 UTC  CROP  P40 P40_c02.jpg scan_box=853,926,1126,1006 size=700x205 on=G03
2026-12-02 09:06:26 UTC  CROP  P36 P36_c02.jpg scan_box=763,1394,1218,1466 size=700x111
2026-12-02 09:06:26 UTC  CROP  X01 X01_c01.jpg scan_box=709,2026,973,2112 size=700x228 on=G05
2026-12-02 09:09:46 UTC  APPLY  places=33 changed=11 page_sha256=b2209f4e77ae7c5eac0a32eba474fdeea5493823461d60756957e5a6eafd0dfe answers_sha256=6de42cfe69b270879c6c31a020dddd790f4ea7f309e78d16531bb21dd50fbbf6 unknown_commands=0
2026-12-02 09:09:46 UTC  DONE  all conditions hold
2026-12-02 09:24:35 UTC  DONE  all conditions hold
```
