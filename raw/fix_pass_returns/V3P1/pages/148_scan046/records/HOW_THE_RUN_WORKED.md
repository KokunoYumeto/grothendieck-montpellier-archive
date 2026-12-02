# How the run worked: V3P1_148_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run V3P1_148_046

Page: cote 148, scan 46. Written by tools/done.py from out/progress.log, 2026-12-01 17:28:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 6 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:08:31 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=26
2026-12-01 17:09:11 UTC  CROP  P01 P01_c01.jpg scan_box=643,17,903,134 size=700x315
2026-12-01 17:09:12 UTC  CROP  P02 P02_c01.jpg scan_box=949,63,1071,134 size=700x407
2026-12-01 17:09:13 UTC  CROP  P04 P04_c01.jpg scan_box=525,230,887,305 size=700x145
2026-12-01 17:09:14 UTC  CROP  P05 P05_c01.jpg scan_box=1154,224,1329,310 size=700x344
2026-12-01 17:09:15 UTC  CROP  P07 P07_c01.jpg scan_box=419,301,565,379 size=700x374
2026-12-01 17:09:16 UTC  CROP  P08 P08_c01.jpg scan_box=558,297,748,380 size=700x306
2026-12-01 17:09:16 UTC  CROP  P09 P09_c01.jpg scan_box=276,506,547,601 size=700x245
2026-12-01 17:09:17 UTC  CROP  P10 P10_c01.jpg scan_box=560,513,836,583 size=700x178
2026-12-01 17:09:17 UTC  CROP  P11 P11_c01.jpg scan_box=803,512,953,572 size=700x280
2026-12-01 17:09:17 UTC  CROP  P12 P12_c01.jpg scan_box=1305,470,1491,569 size=700x373
2026-12-01 17:09:18 UTC  CROP  P13 P13_c01.jpg scan_box=525,536,1312,607 size=700x63
2026-12-01 17:09:18 UTC  CROP  P14 P14_c01.jpg scan_box=1200,550,1369,653 size=700x427
2026-12-01 17:09:18 UTC  CROP  P15 P15_c01.jpg scan_box=243,726,548,797 size=700x163
2026-12-01 17:09:18 UTC  CROP  P16 P16_c01.jpg scan_box=528,645,1202,775 size=700x135
2026-12-01 17:09:19 UTC  CROP  P17 P17_c01.jpg scan_box=1099,677,1671,743 size=700x81
2026-12-01 17:09:19 UTC  CROP  P17 P17_c02.jpg scan_box=241,801,992,878 size=700x72
2026-12-01 17:09:19 UTC  CROP  P18 P18_c01.jpg scan_box=553,878,831,967 size=700x224
2026-12-01 17:09:20 UTC  CROP  P19 P19_c01.jpg scan_box=711,992,961,1132 size=700x392
2026-12-01 17:09:20 UTC  CROP  P20 P20_c01.jpg scan_box=523,1217,717,1334 size=700x422
2026-12-01 17:09:20 UTC  CROP  P20 P20_c02.jpg scan_box=710,1205,1097,1321 size=700x210
2026-12-01 17:09:21 UTC  CROP  P20 P20_c03.jpg scan_box=1087,1198,1386,1294 size=700x225
2026-12-01 17:09:46 UTC  CROP  P21 P21_c01.jpg scan_box=268,1362,750,1446 size=700x122
2026-12-01 17:09:47 UTC  CROP  P22 P22_c01.jpg scan_box=346,1569,587,1703 size=700x389
2026-12-01 17:09:47 UTC  CROP  P22 P22_c02.jpg scan_box=348,1708,629,1838 size=700x324
2026-12-01 17:09:48 UTC  CROP  P22 P22_c03.jpg scan_box=350,1833,546,1940 size=700x382
2026-12-01 17:09:49 UTC  CROP  P22 P22_c04.jpg scan_box=653,1580,1046,1714 size=700x239
2026-12-01 17:09:50 UTC  CROP  P22 P22_c05.jpg scan_box=629,1700,1073,1811 size=700x175
2026-12-01 17:09:51 UTC  CROP  P22 P22_c06.jpg scan_box=647,1816,1105,1952 size=700x208
2026-12-01 17:09:51 UTC  CROP  P22 P22_c07.jpg scan_box=1177,1668,1649,1880 size=700x314
2026-12-01 17:09:52 UTC  CROP  P23 P23_c01.jpg scan_box=1319,1890,1652,1984 size=700x198
2026-12-01 17:09:52 UTC  CROP  P24 P24_c01.jpg scan_box=269,2105,363,2179 size=700x551
2026-12-01 17:09:52 UTC  CROP  P25 P25_c01.jpg scan_box=832,2061,1139,2176 size=700x262
2026-12-01 17:09:53 UTC  CROP  P25 P25_c02.jpg scan_box=1266,2049,1580,2170 size=700x270
2026-12-01 17:09:53 UTC  CROP  P26 P26_c01.jpg scan_box=1345,2186,1661,2262 size=700x168
2026-12-01 17:09:53 UTC  CROP  P27 P27_c01.jpg scan_box=1479,95,1671,203 size=700x394 on=page.jpg
2026-12-01 17:09:54 UTC  CROP  P28 P28_c01.jpg scan_box=27,235,451,666 size=689x700 on=page.jpg
2026-12-01 17:09:54 UTC  CROP  P29 P29_c01.jpg scan_box=15,1838,363,2225 size=629x700 on=page.jpg
2026-12-01 17:10:20 UTC  CROP  P10 P10_c02.jpg scan_box=560,497,1265,576 size=700x78
2026-12-01 17:10:21 UTC  CROP  P13 P13_c02.jpg scan_box=524,522,1048,605 size=700x111
2026-12-01 17:10:21 UTC  CROP  P16 P16_c02.jpg scan_box=784,646,1179,765 size=700x211
2026-12-01 17:11:39 UTC  READINGS  places=25 letters=48 seen_sha256=f0835adad0b905c3279202b01b9c66b4c23acd699f393028c5dc9577f4f300ce
2026-12-01 17:15:13 UTC  APPLY  places=25 changed=19 page_sha256=e6a2d8cb59c984083454a60a952fc12e6212f2e67f99ca364d4be2d62e0958ec answers_sha256=399237277371a34f9ac67724d327438a04fc6fe95ace59645eed58fa12144804 unknown_commands=0
2026-12-01 17:15:17 UTC  DONE  all conditions hold
2026-12-01 17:28:25 UTC  DONE  all conditions hold
```
