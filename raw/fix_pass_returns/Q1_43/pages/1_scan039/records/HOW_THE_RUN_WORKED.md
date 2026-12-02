# How the run worked: Q1_43_1_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_43_1_039

Page: cote 1, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 13 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 9 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 9 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 21 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:00 UTC  PLACES  places=33 pictures=6 his=13 placed_by_map=37
2026-12-02 08:19:18 UTC  CROP  P05 P05_c01.jpg scan_box=408,178,790,243 size=700x119
2026-12-02 08:19:18 UTC  CROP  P06 P06_c01.jpg scan_box=1083,344,1269,409 size=700x245
2026-12-02 08:19:18 UTC  CROP  P07 P07_c01.jpg scan_box=1194,356,1752,467 size=700x139
2026-12-02 08:19:19 UTC  CROP  P08 P08_c01.jpg scan_box=632,404,845,479 size=700x246
2026-12-02 08:19:19 UTC  CROP  P09 P09_c01.jpg scan_box=1034,428,1136,487 size=700x405
2026-12-02 08:19:19 UTC  CROP  P10 P10_c01.jpg scan_box=1265,438,1470,497 size=700x201
2026-12-02 08:19:19 UTC  CROP  P11 P11_c01.jpg scan_box=1434,452,1682,519 size=700x189
2026-12-02 08:19:19 UTC  CROP  P12 P12_c01.jpg scan_box=771,482,1056,564 size=700x201
2026-12-02 08:19:19 UTC  CROP  P13 P13_c01.jpg scan_box=1258,508,1496,587 size=700x232
2026-12-02 08:19:20 UTC  CROP  P14 P14_c01.jpg scan_box=861,587,1048,659 size=700x270
2026-12-02 08:19:20 UTC  CROP  P16 P16_c01.jpg scan_box=677,776,985,848 size=700x164
2026-12-02 08:19:20 UTC  CROP  P17 P17_c01.jpg scan_box=1134,785,1253,857 size=700x424
2026-12-02 08:19:20 UTC  CROP  P18 P18_c01.jpg scan_box=1390,895,1629,971 size=700x223
2026-12-02 08:19:20 UTC  CROP  P19 P19_c01.jpg scan_box=853,1033,1244,1169 size=700x243
2026-12-02 08:19:21 UTC  CROP  P19 P19_c02.jpg scan_box=1231,1059,1576,1185 size=700x256
2026-12-02 08:19:21 UTC  CROP  P20 P20_c01.jpg scan_box=506,1147,605,1219 size=700x509
2026-12-02 08:19:21 UTC  CROP  P21 P21_c01.jpg scan_box=592,1137,677,1188 size=700x420
2026-12-02 08:19:21 UTC  CROP  P22 P22_c01.jpg scan_box=942,1155,1509,1238 size=700x102
2026-12-02 08:19:21 UTC  CROP  P23 P23_c01.jpg scan_box=341,1186,899,1267 size=700x102
2026-12-02 08:19:22 UTC  CROP  P24 P24_c01.jpg scan_box=1221,1205,1693,1293 size=700x131
2026-12-02 08:19:22 UTC  CROP  P25 P25_c01.jpg scan_box=314,1236,930,1308 size=700x82
2026-12-02 08:19:22 UTC  CROP  P26 P26_c01.jpg scan_box=958,1285,1231,1362 size=700x197
2026-12-02 08:19:22 UTC  CROP  P26 P26_c02.jpg scan_box=1261,1325,1525,1413 size=700x233
2026-12-02 08:19:22 UTC  CROP  P27 P27_c01.jpg scan_box=861,1379,1408,1461 size=700x105
2026-12-02 08:19:22 UTC  CROP  P28 P28_c01.jpg scan_box=890,1438,1165,1503 size=700x165
2026-12-02 08:19:23 UTC  CROP  P29 P29_c01.jpg scan_box=875,1516,1198,1634 size=700x256
2026-12-02 08:19:23 UTC  CROP  P30 P30_c01.jpg scan_box=1403,1554,1608,1616 size=700x212
2026-12-02 08:19:23 UTC  CROP  P31 P31_c01.jpg scan_box=872,1744,1124,1867 size=700x342 on=G04
2026-12-02 08:19:23 UTC  CROP  P32 P32_c01.jpg scan_box=510,1859,829,1946 size=700x191
2026-12-02 08:19:23 UTC  CROP  P35 P35_c01.jpg scan_box=699,2334,1268,2458 size=700x153 on=G06
2026-12-02 08:19:23 UTC  CROP  P36 P36_c01.jpg scan_box=395,2466,987,2527 size=700x72
2026-12-02 08:19:23 UTC  CROP  P37 P37_c01.jpg scan_box=1060,2471,1368,2557 size=700x195
2026-12-02 08:19:24 UTC  CROP  P38 P38_c01.jpg scan_box=0,2477,133,2598 size=700x637
2026-12-02 08:19:24 UTC  CROP  P40 P40_c01.jpg scan_box=188,1116,322,1249 size=700x695
2026-12-02 08:20:45 UTC  READINGS  places=33 letters=65 seen_sha256=86b2abdffeaa65d4c4faf424730595761904f7194b89b90a7107a13e17e61bb8
2026-12-02 08:22:09 UTC  CROP  P07 P07_c02.jpg scan_box=1075,387,1474,464 size=700x135
2026-12-02 08:22:09 UTC  CROP  P28 P28_c02.jpg scan_box=1132,1464,1349,1579 size=700x371
2026-12-02 08:22:09 UTC  CROP  P29 P29_c02.jpg scan_box=1121,1503,1211,1576 size=700x568
2026-12-02 08:22:09 UTC  CROP  P37 P37_c02.jpg scan_box=1316,2464,1633,2559 size=700x210
2026-12-02 08:22:09 UTC  CROP  P38 P38_c02.jpg scan_box=238,389,344,541 size=488x700 on=G01
2026-12-02 08:22:10 UTC  CROP  X01 X01_c01.jpg scan_box=311,263,603,324 size=700x146 on=G01
2026-12-02 08:25:56 UTC  APPLY  places=33 changed=12 page_sha256=106a26d6c0bcbe09cd386e27c6fa76aec3bf24f4386d5002780f2ecbf0655c46 answers_sha256=c15e896cf160c68b212357427d187e43ac4d91f2e778a1bf5866415757faa25d unknown_commands=0
2026-12-02 08:25:56 UTC  DONE  all conditions hold
2026-12-02 08:58:33 UTC  APPLY  places=33 changed=12 page_sha256=17d91d62d9cd2e3b66f87fc87332c8873e87d158af91ba438c092f5b3de016ca answers_sha256=ed41112e26304808e092fbebf18312911a23db3a8be32e168a252f679c6d0e8d unknown_commands=0
2026-12-02 08:58:33 UTC  DONE  all conditions hold
2026-12-02 09:01:27 UTC  DONE  all conditions hold
```
