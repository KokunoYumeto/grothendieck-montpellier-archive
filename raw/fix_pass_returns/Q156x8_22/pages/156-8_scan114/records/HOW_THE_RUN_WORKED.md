# How the run worked: Q156x8_22_156-8_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_22_156-8_114

Page: cote 156-8, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 13:22:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 16 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:03:20 UTC  PLACES  places=34 pictures=7 his=0 placed_by_map=43
2026-12-03 13:05:25 UTC  CROP  P01 P01_c01.jpg scan_box=397,246,792,407 size=700x285
2026-12-03 13:05:25 UTC  CROP  P04 P04_c01.jpg scan_box=841,481,965,550 size=700x390
2026-12-03 13:05:26 UTC  CROP  P05 P05_c01.jpg scan_box=1217,379,1581,485 size=700x204
2026-12-03 13:05:26 UTC  CROP  P06 P06_c01.jpg scan_box=1263,486,1526,553 size=700x178
2026-12-03 13:05:26 UTC  CROP  P08 P08_c01.jpg scan_box=495,706,686,777 size=700x260
2026-12-03 13:05:26 UTC  CROP  P09 P09_c01.jpg scan_box=1188,651,1431,742 size=700x262
2026-12-03 13:05:26 UTC  CROP  P12 P12_c01.jpg scan_box=341,882,693,988 size=700x211
2026-12-03 13:05:26 UTC  CROP  P13 P13_c01.jpg scan_box=721,823,1157,900 size=700x124
2026-12-03 13:05:26 UTC  CROP  P16 P16_c01.jpg scan_box=421,1059,691,1134 size=700x194
2026-12-03 13:05:27 UTC  CROP  P17 P17_c01.jpg scan_box=748,1036,1022,1126 size=700x230
2026-12-03 13:05:27 UTC  CROP  P18 P18_c01.jpg scan_box=1171,1016,1289,1104 size=700x522
2026-12-03 13:05:27 UTC  CROP  P19 P19_c01.jpg scan_box=771,1120,1182,1253 size=700x227
2026-12-03 13:05:27 UTC  CROP  P20 P20_c01.jpg scan_box=642,1287,884,1383 size=700x278
2026-12-03 13:05:27 UTC  CROP  P21 P21_c01.jpg scan_box=326,1505,438,1606 size=700x631
2026-12-03 13:05:27 UTC  CROP  P23 P23_c01.jpg scan_box=1414,1487,1551,1611 size=700x634
2026-12-03 13:05:28 UTC  CROP  P27 P27_c01.jpg scan_box=1482,1591,1628,1659 size=700x326
2026-12-03 13:05:28 UTC  CROP  P28 P28_c01.jpg scan_box=755,1677,1374,1785 size=700x122
2026-12-03 13:05:28 UTC  CROP  P30 P30_c01.jpg scan_box=352,1821,625,1921 size=700x256
2026-12-03 13:05:28 UTC  CROP  P31 P31_c01.jpg scan_box=940,1787,1159,1864 size=700x246
2026-12-03 13:05:28 UTC  CROP  P32 P32_c01.jpg scan_box=499,1897,629,2019 size=700x657
2026-12-03 13:05:28 UTC  CROP  P33 P33_c01.jpg scan_box=653,1898,871,1990 size=700x295
2026-12-03 13:05:28 UTC  CROP  P34 P34_c01.jpg scan_box=1286,1856,1608,1958 size=700x222
2026-12-03 13:05:29 UTC  CROP  P37 P37_c01.jpg scan_box=790,2052,1175,2148 size=700x175
2026-12-03 13:05:29 UTC  CROP  P38 P38_c01.jpg scan_box=710,2143,970,2255 size=700x302
2026-12-03 13:05:29 UTC  CROP  P39 P39_c01.jpg scan_box=1127,2104,1369,2228 size=700x359
2026-12-03 13:05:29 UTC  CROP  P40 P40_c01.jpg scan_box=347,2230,600,2344 size=700x315 on=G05
2026-12-03 13:05:29 UTC  CROP  P41 P41_c01.jpg scan_box=938,2223,1176,2330 size=700x315
2026-12-03 13:05:29 UTC  CROP  P42 P42_c01.jpg scan_box=1347,2191,1545,2291 size=700x354
2026-12-03 13:05:29 UTC  CROP  P43 P43_c01.jpg scan_box=1319,2285,1453,2343 size=700x303
2026-12-03 13:05:30 UTC  CROP  P44 P44_c01.jpg scan_box=11,1627,379,1906 size=700x531 on=page.jpg
2026-12-03 13:05:30 UTC  CROP  P44 P44_c02.jpg scan_box=15,1846,335,2150 size=700x665 on=page.jpg
2026-12-03 13:05:30 UTC  CROP  P45 P45_c01.jpg scan_box=7,1966,411,2273 size=700x532 on=page.jpg
2026-12-03 13:05:30 UTC  CROP  P45 P45_c02.jpg scan_box=3,2157,435,2353 size=700x318 on=page.jpg
2026-12-03 13:08:29 UTC  CROP  P16 P16_c02.jpg scan_box=411,1043,693,1155 size=700x278
2026-12-03 13:08:29 UTC  CROP  P44 P44_c03.jpg scan_box=175,1702,319,1847 size=695x700 on=page.jpg
2026-12-03 13:08:29 UTC  CROP  P45 P45_c03.jpg scan_box=79,2197,319,2349 size=700x443 on=page.jpg
2026-12-03 13:10:28 UTC  READINGS  places=34 letters=66 seen_sha256=caf26ce908c7642836db82df2cca6d5ce0e359c0afcaad863e8b0f97db4ecbe6
2026-12-03 13:14:36 UTC  CROP  P03 P03_c01.jpg scan_box=1119,426,1434,499 size=700x162
2026-12-03 13:14:36 UTC  CROP  X01 X01_c01.jpg scan_box=644,1040,785,1124 size=700x417 on=G03
2026-12-03 13:14:36 UTC  CROP  P44 P44_c04.jpg scan_box=127,1858,331,1982 size=700x425 on=page.jpg
2026-12-03 13:19:04 UTC  APPLY  places=34 changed=24 page_sha256=1a8beec38d7059c66e3c6c741d6944cb7cbe08c591681da9f9f4a0832dd6b267 answers_sha256=d11f2c4d1acea54bcdfa73a8453d240a696bf0d7b1928b1c7909501676d5e14f unknown_commands=0
2026-12-03 13:19:04 UTC  DONE  all conditions hold
2026-12-03 13:20:07 UTC  APPLY  places=34 changed=24 page_sha256=1a8beec38d7059c66e3c6c741d6944cb7cbe08c591681da9f9f4a0832dd6b267 answers_sha256=d9e0f92717434c3280d912836a85fe45d028ec3ddedfa8b7801bc80d97301adc unknown_commands=0
2026-12-03 13:20:07 UTC  DONE  all conditions hold
2026-12-03 13:22:03 UTC  DONE  all conditions hold
```
