# How the run worked: Q31_04_31_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_04_31_076

Page: cote 31, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 19 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:22 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=37
2026-12-02 09:08:58 UTC  CROP  P02 P02_c01.jpg scan_box=564,150,878,222 size=700x161
2026-12-02 09:08:58 UTC  CROP  P03 P03_c01.jpg scan_box=760,253,1265,343 size=700x125
2026-12-02 09:08:59 UTC  CROP  P04 P04_c01.jpg scan_box=237,342,577,451 size=700x224
2026-12-02 09:08:59 UTC  CROP  P04 P04_c02.jpg scan_box=705,332,1202,420 size=700x124
2026-12-02 09:08:59 UTC  CROP  P06 P06_c01.jpg scan_box=1338,470,1626,552 size=700x199
2026-12-02 09:08:59 UTC  CROP  P07 P07_c01.jpg scan_box=513,552,1197,627 size=700x77
2026-12-02 09:09:00 UTC  CROP  P08 P08_c01.jpg scan_box=558,647,776,729 size=700x263
2026-12-02 09:09:00 UTC  CROP  P09 P09_c01.jpg scan_box=859,633,1038,713 size=700x313
2026-12-02 09:09:00 UTC  CROP  P11 P11_c01.jpg scan_box=1281,632,1625,712 size=700x163
2026-12-02 09:09:00 UTC  CROP  P12 P12_c01.jpg scan_box=127,584,320,820 size=572x700
2026-12-02 09:09:00 UTC  CROP  P13 P13_c01.jpg scan_box=539,745,1023,831 size=700x124
2026-12-02 09:09:00 UTC  CROP  P14 P14_c01.jpg scan_box=108,925,394,1092 size=700x409 on=page.jpg
2026-12-02 09:09:01 UTC  CROP  P15 P15_c01.jpg scan_box=569,972,1024,1064 size=700x142
2026-12-02 09:09:01 UTC  CROP  P16 P16_c01.jpg scan_box=1103,970,1580,1049 size=700x116
2026-12-02 09:09:01 UTC  CROP  P17 P17_c01.jpg scan_box=957,1058,1586,1130 size=700x80
2026-12-02 09:09:01 UTC  CROP  P18 P18_c01.jpg scan_box=588,1127,1216,1211 size=700x94
2026-12-02 09:09:01 UTC  CROP  P19 P19_c01.jpg scan_box=1441,1131,1632,1201 size=700x257
2026-12-02 09:09:01 UTC  CROP  P21 P21_c01.jpg scan_box=1015,1267,1218,1363 size=700x331
2026-12-02 09:09:02 UTC  CROP  P22 P22_c01.jpg scan_box=1002,1354,1350,1441 size=700x175
2026-12-02 09:09:02 UTC  CROP  P23 P23_c01.jpg scan_box=702,1451,1184,1525 size=700x107
2026-12-02 09:09:02 UTC  CROP  P24 P24_c01.jpg scan_box=1179,1418,1371,1507 size=700x324
2026-12-02 09:09:02 UTC  CROP  P25 P25_c01.jpg scan_box=259,1558,803,1640 size=700x106
2026-12-02 09:09:02 UTC  CROP  P28 P28_c01.jpg scan_box=679,1716,949,1802 size=700x223
2026-12-02 09:09:03 UTC  CROP  P30 P30_c01.jpg scan_box=1214,1715,1439,1794 size=700x246
2026-12-02 09:09:03 UTC  CROP  P31 P31_c01.jpg scan_box=731,1815,844,1894 size=700x489
2026-12-02 09:09:03 UTC  CROP  P34 P34_c01.jpg scan_box=449,1898,627,1983 size=700x334
2026-12-02 09:09:03 UTC  CROP  P35 P35_c01.jpg scan_box=1017,1890,1493,1962 size=700x106
2026-12-02 09:09:03 UTC  CROP  P36 P36_c01.jpg scan_box=517,2016,674,2083 size=700x299
2026-12-02 09:09:04 UTC  CROP  P37 P37_c01.jpg scan_box=1290,1999,1549,2081 size=700x222
2026-12-02 09:09:04 UTC  CROP  P39 P39_c01.jpg scan_box=34,1986,394,2198 size=700x412 on=page.jpg
2026-12-02 09:10:24 UTC  CROP  P04 P04_c03.jpg scan_box=706,349,831,423 size=700x414
2026-12-02 09:10:24 UTC  CROP  P15 P15_c02.jpg scan_box=569,978,787,1050 size=700x231
2026-12-02 09:10:25 UTC  CROP  P39 P39_c02.jpg scan_box=57,2082,324,2191 size=700x286 on=page.jpg
2026-12-02 09:11:24 UTC  READINGS  places=31 letters=62 seen_sha256=e30fcd64966b9786a984532bf67d1b0a6d0f617de8c5d3045af3cbd18f5611c7
2026-12-02 09:13:25 UTC  CROP  X01 X01_c01.jpg scan_box=1336,1201,1479,1267 size=700x323 on=G03
2026-12-02 09:13:26 UTC  CROP  X02 X02_c01.jpg scan_box=966,1696,1158,1847 size=700x551 on=G04
2026-12-02 09:16:36 UTC  APPLY  places=31 changed=12 page_sha256=16a4ab2a0d09e9cf20ffde1f6ccbe471428987da26ce7757699c4392153a1223 answers_sha256=c64f0027c836aad4cd60aaa042aa6520e0f79864762e2cc91cc147aad2852373 unknown_commands=0
2026-12-02 09:16:36 UTC  DONE  all conditions hold
2026-12-02 09:18:19 UTC  DONE  all conditions hold
```
