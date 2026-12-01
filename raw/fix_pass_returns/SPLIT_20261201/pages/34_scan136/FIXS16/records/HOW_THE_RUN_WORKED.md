# How the run worked: FIXS16_34_136

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS16_34_136

Page: cote 34, scan 136. Written by tools/done.py from out/progress.log, 2026-12-01 15:26:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:06:33 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=0
2026-12-01 11:07:51 UTC  CROP  P01 P01_c01.jpg scan_box=401,36,623,141 size=700x331
2026-12-01 11:07:52 UTC  CROP  P02 P02_c01.jpg scan_box=736,75,1062,149 size=700x159
2026-12-01 11:07:52 UTC  CROP  P03 P03_c01.jpg scan_box=244,158,409,230 size=700x305
2026-12-01 11:07:54 UTC  CROP  P04 P04_c01.jpg scan_box=419,129,858,235 size=700x169
2026-12-01 11:07:58 UTC  CROP  P05 P05_c01.jpg scan_box=789,75,939,123 size=700x224 on=G01
2026-12-01 11:08:00 UTC  CROP  P06 P06_c01.jpg scan_box=588,233,770,304 size=700x273
2026-12-01 11:08:07 UTC  CROP  P07 P07_c01.jpg scan_box=892,230,1073,304 size=700x286
2026-12-01 11:08:10 UTC  CROP  P08 P08_c01.jpg scan_box=1101,230,1282,301 size=700x275
2026-12-01 11:08:11 UTC  CROP  P09 P09_c01.jpg scan_box=1406,250,1524,303 size=700x314
2026-12-01 11:08:12 UTC  CROP  P10 P10_c01.jpg scan_box=95,312,597,406 size=700x131
2026-12-01 11:08:13 UTC  CROP  P10 P10_c02.jpg scan_box=1104,302,1387,392 size=700x223
2026-12-01 11:08:14 UTC  CROP  P11 P11_c01.jpg scan_box=633,444,912,514 size=700x176
2026-12-01 11:08:15 UTC  CROP  P12 P12_c01.jpg scan_box=1336,409,1432,476 size=700x489
2026-12-01 11:08:22 UTC  CROP  P13 P13_c01.jpg scan_box=225,525,440,609 size=700x273
2026-12-01 11:08:23 UTC  CROP  P14 P14_c01.jpg scan_box=870,579,1060,665 size=700x317
2026-12-01 11:08:24 UTC  CROP  P15 P15_c01.jpg scan_box=1064,578,1160,651 size=700x532
2026-12-01 11:08:25 UTC  CROP  P18 P18_c01.jpg scan_box=533,838,1033,934 size=700x134
2026-12-01 11:08:26 UTC  CROP  P18 P18_c02.jpg scan_box=1026,824,1438,941 size=700x199
2026-12-01 11:08:35 UTC  CROP  P19 P19_c01.jpg scan_box=646,968,1094,1064 size=700x150
2026-12-01 11:08:41 UTC  CROP  P19 P19_c02.jpg scan_box=1057,959,1419,1073 size=700x220
2026-12-01 11:08:42 UTC  CROP  P19 P19_c03.jpg scan_box=1383,959,1639,1061 size=700x279
2026-12-01 11:08:44 UTC  CROP  P20 P20_c01.jpg scan_box=478,1494,1294,1667 size=700x148 on=page.jpg
2026-12-01 11:08:45 UTC  CROP  P21 P21_c01.jpg scan_box=1273,1286,1517,1365 size=700x227
2026-12-01 11:08:53 UTC  CROP  P22 P22_c01.jpg scan_box=554,1442,828,1545 size=700x263
2026-12-01 11:08:54 UTC  CROP  P22 P22_c02.jpg scan_box=1084,1426,1412,1521 size=700x203
2026-12-01 11:08:56 UTC  CROP  P23 P23_c01.jpg scan_box=857,1480,1618,1597 size=700x108
2026-12-01 11:08:57 UTC  CROP  P24 P24_c01.jpg scan_box=584,1601,797,1700 size=700x325
2026-12-01 11:08:58 UTC  CROP  P24 P24_c02.jpg scan_box=907,1562,1498,1651 size=700x105
2026-12-01 11:08:59 UTC  CROP  P25 P25_c01.jpg scan_box=677,1633,1334,1728 size=700x101
2026-12-01 11:09:01 UTC  CROP  P26 P26_c01.jpg scan_box=775,1703,1226,1828 size=700x194
2026-12-01 11:09:03 UTC  CROP  P26 P26_c02.jpg scan_box=1265,1703,1616,1782 size=700x158
2026-12-01 11:09:05 UTC  CROP  P27 P27_c01.jpg scan_box=1268,1757,1627,1832 size=700x146
2026-12-01 11:09:06 UTC  CROP  P28 P28_c01.jpg scan_box=256,1825,975,1939 size=700x111
2026-12-01 11:09:08 UTC  CROP  P29 P29_c01.jpg scan_box=508,1905,609,1963 size=700x402
2026-12-01 11:09:09 UTC  CROP  P30 P30_c01.jpg scan_box=865,1887,1039,1965 size=700x314
2026-12-01 11:09:10 UTC  CROP  P31 P31_c01.jpg scan_box=1206,1880,1451,1968 size=700x251
2026-12-01 11:09:12 UTC  CROP  P32 P32_c01.jpg scan_box=285,1999,453,2083 size=700x350
2026-12-01 11:09:13 UTC  CROP  P33 P33_c01.jpg scan_box=604,1965,918,2048 size=700x185
2026-12-01 11:09:15 UTC  CROP  P34 P34_c01.jpg scan_box=32,662,261,954 size=549x700 on=G03
2026-12-01 15:09:07 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-01 15:09:39 UTC  CROP  P01 P01_c01.jpg scan_box=415,40,623,137 size=700x326
2026-12-01 15:09:41 UTC  CROP  P05 P05_c01.jpg scan_box=806,129,948,182 size=700x261
2026-12-01 15:09:44 UTC  CROP  P09 P09_c01.jpg scan_box=1327,212,1643,301 size=700x197
2026-12-01 15:09:53 UTC  READINGS  places=3 letters=5 seen_sha256=aa913cb28feb0edf25f2c34f0f47b5e382b49e53b9f0f1104598408c0f9d67cb
2026-12-01 15:10:14 UTC  APPLY  places=3 changed=0 page_sha256=722bfbab1ecdb748831d944171a90daf2fe8ae8304be1b522984faf7ec8d8c6b answers_sha256=7d0d9315fa8bed5d6928407386a6c50f78b5ec6ba411b41812c5c94ece4b6da6 unknown_commands=0
2026-12-01 15:10:16 UTC  DONE  all conditions hold
2026-12-01 15:23:50 UTC  DONE  all conditions hold
2026-12-01 15:26:09 UTC  DONE  all conditions hold
```
