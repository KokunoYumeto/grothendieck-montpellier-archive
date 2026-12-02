# How the run worked: Q91_02_91_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_02_91_013

Page: cote 91, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 14 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:00 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=38
2026-12-02 12:02:11 UTC  CROP  P01 P01_c01.jpg scan_box=900,63,995,139 size=700x560
2026-12-02 12:02:11 UTC  CROP  P04 P04_c01.jpg scan_box=986,369,1191,438 size=700x236
2026-12-02 12:02:11 UTC  CROP  P05 P05_c01.jpg scan_box=650,432,741,526 size=678x700
2026-12-02 12:02:11 UTC  CROP  P07 P07_c01.jpg scan_box=1059,463,1472,539 size=700x129
2026-12-02 12:02:11 UTC  CROP  P08 P08_c01.jpg scan_box=300,554,504,640 size=700x295
2026-12-02 12:02:12 UTC  CROP  P13 P13_c01.jpg scan_box=729,692,885,791 size=700x444
2026-12-02 12:02:12 UTC  CROP  P14 P14_c01.jpg scan_box=1057,807,1273,868 size=700x198
2026-12-02 12:02:12 UTC  CROP  P16 P16_c01.jpg scan_box=452,957,977,1053 size=700x128
2026-12-02 12:02:12 UTC  CROP  P17 P17_c01.jpg scan_box=1321,944,1516,1016 size=700x258
2026-12-02 12:02:13 UTC  CROP  P18 P18_c01.jpg scan_box=1520,942,1599,1006 size=700x567
2026-12-02 12:02:13 UTC  CROP  P20 P20_c01.jpg scan_box=1467,1046,1683,1141 size=700x308
2026-12-02 12:02:13 UTC  CROP  P21 P21_c01.jpg scan_box=899,1167,1131,1237 size=700x211
2026-12-02 12:02:13 UTC  CROP  P22 P22_c01.jpg scan_box=1222,1140,1346,1200 size=700x339
2026-12-02 12:02:13 UTC  CROP  P24 P24_c01.jpg scan_box=771,1259,869,1335 size=700x543
2026-12-02 12:02:13 UTC  CROP  P25 P25_c01.jpg scan_box=953,1198,1251,1291 size=700x218
2026-12-02 12:02:14 UTC  CROP  P26 P26_c01.jpg scan_box=1274,1209,1651,1307 size=700x182
2026-12-02 12:02:14 UTC  CROP  P27 P27_c01.jpg scan_box=427,1376,974,1462 size=700x110
2026-12-02 12:02:14 UTC  CROP  P28 P28_c01.jpg scan_box=882,1451,1080,1530 size=700x279
2026-12-02 12:02:14 UTC  CROP  P29 P29_c01.jpg scan_box=1288,1417,1673,1533 size=700x211
2026-12-02 12:02:14 UTC  CROP  P30 P30_c01.jpg scan_box=1362,1461,1489,1522 size=700x336
2026-12-02 12:02:15 UTC  CROP  P30 P30_c02.jpg scan_box=1053,1527,1200,1602 size=700x357
2026-12-02 12:02:15 UTC  CROP  P33 P33_c01.jpg scan_box=1127,1752,1382,1814 size=700x170 on=G05
2026-12-02 12:02:15 UTC  CROP  P35 P35_c01.jpg scan_box=863,1948,1031,2020 size=700x300
2026-12-02 12:02:15 UTC  CROP  P36 P36_c01.jpg scan_box=1203,1920,1327,2004 size=700x474
2026-12-02 12:02:15 UTC  CROP  P37 P37_c01.jpg scan_box=667,2022,1113,2116 size=700x148
2026-12-02 12:02:15 UTC  CROP  P38 P38_c01.jpg scan_box=999,2096,1315,2150 size=700x120
2026-12-02 12:04:27 UTC  CROP  P37 P37_c02.jpg scan_box=844,2034,941,2092 size=700x419
2026-12-02 12:05:32 UTC  READINGS  places=25 letters=48 seen_sha256=9195bd3395bfc02404f2a51a6300999bd934833a1812a5ce40720c1cc779b2ff
2026-12-02 12:14:22 UTC  CROP  P30 P30_c03.jpg scan_box=605,1577,801,1657 size=700x286
2026-12-02 12:25:00 UTC  APPLY  places=25 changed=16 page_sha256=ba7bc1026011fde1171decdfaac2ab0afecea7a54b0c2775b2f00bc9d6b63bbb answers_sha256=0a61a061e19effa0adb1d4b2f8440de113a1efecc3298a694134896461c3580a unknown_commands=0
2026-12-02 12:25:00 UTC  DONE  all conditions hold
2026-12-02 13:08:45 UTC  DONE  all conditions hold
```
