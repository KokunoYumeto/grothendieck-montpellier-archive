# How the run worked: Q93_29_93_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_29_93_109

Page: cote 93, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:12 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=44
2026-12-02 09:07:07 UTC  CROP  P01 P01_c01.jpg scan_box=286,98,539,158 size=700x166
2026-12-02 09:07:07 UTC  CROP  P02 P02_c01.jpg scan_box=32,170,98,258 size=525x700
2026-12-02 09:07:08 UTC  CROP  P04 P04_c01.jpg scan_box=122,175,266,248 size=700x355
2026-12-02 09:07:08 UTC  CROP  P05 P05_c01.jpg scan_box=279,230,432,300 size=700x320
2026-12-02 09:07:08 UTC  CROP  P06 P06_c01.jpg scan_box=442,233,693,316 size=700x231
2026-12-02 09:07:08 UTC  CROP  P07 P07_c01.jpg scan_box=137,370,270,442 size=700x379
2026-12-02 09:07:08 UTC  CROP  P08 P08_c01.jpg scan_box=284,381,367,443 size=700x523
2026-12-02 09:07:08 UTC  CROP  P10 P10_c01.jpg scan_box=151,465,312,539 size=700x322
2026-12-02 09:07:09 UTC  CROP  P11 P11_c01.jpg scan_box=606,452,724,527 size=700x445
2026-12-02 09:07:09 UTC  CROP  P12 P12_c01.jpg scan_box=171,537,453,611 size=700x184
2026-12-02 09:07:09 UTC  CROP  P12 P12_c02.jpg scan_box=431,526,905,614 size=700x130
2026-12-02 09:07:09 UTC  CROP  P13 P13_c01.jpg scan_box=600,598,932,689 size=700x192
2026-12-02 09:07:09 UTC  CROP  P14 P14_c01.jpg scan_box=123,662,262,720 size=700x292
2026-12-02 09:07:09 UTC  CROP  P15 P15_c01.jpg scan_box=296,652,566,712 size=700x156
2026-12-02 09:07:09 UTC  CROP  P16 P16_c01.jpg scan_box=131,722,424,783 size=700x146
2026-12-02 09:07:10 UTC  CROP  P18 P18_c01.jpg scan_box=562,852,683,904 size=700x301
2026-12-02 09:07:10 UTC  CROP  P19 P19_c01.jpg scan_box=275,901,449,966 size=700x261
2026-12-02 09:07:10 UTC  CROP  P19 P19_c02.jpg scan_box=490,892,903,961 size=700x117
2026-12-02 09:07:10 UTC  CROP  P20 P20_c01.jpg scan_box=802,954,922,1034 size=700x467
2026-12-02 09:07:10 UTC  CROP  P21 P21_c01.jpg scan_box=562,979,828,1065 size=700x226
2026-12-02 09:07:10 UTC  CROP  P22 P22_c01.jpg scan_box=648,1019,1021,1090 size=700x133
2026-12-02 09:07:10 UTC  CROP  P22 P22_c02.jpg scan_box=338,1091,651,1163 size=700x161
2026-12-02 09:07:11 UTC  CROP  P24 P24_c01.jpg scan_box=301,1152,731,1222 size=700x114
2026-12-02 09:07:11 UTC  CROP  P24 P24_c02.jpg scan_box=743,1150,1066,1223 size=700x158
2026-12-02 09:07:11 UTC  CROP  P25 P25_c01.jpg scan_box=147,1300,536,1387 size=700x157
2026-12-02 09:07:11 UTC  CROP  P26 P26_c01.jpg scan_box=561,1287,905,1369 size=700x167
2026-12-02 09:07:11 UTC  CROP  P29 P29_c01.jpg scan_box=160,1483,307,1555 size=700x343
2026-12-02 09:07:11 UTC  CROP  P32 P32_c01.jpg scan_box=206,1558,466,1627 size=700x186
2026-12-02 09:07:11 UTC  CROP  P35 P35_c01.jpg scan_box=303,1727,658,1818 size=700x179
2026-12-02 09:07:12 UTC  CROP  P37 P37_c01.jpg scan_box=953,1702,1141,1772 size=700x261
2026-12-02 09:07:12 UTC  CROP  P39 P39_c01.jpg scan_box=834,1846,1095,1901 size=700x148 on=G06
2026-12-02 09:07:12 UTC  CROP  P40 P40_c01.jpg scan_box=325,1929,471,2011 size=700x393
2026-12-02 09:07:12 UTC  CROP  P42 P42_c01.jpg scan_box=895,1919,1118,1994 size=700x235
2026-12-02 09:07:12 UTC  CROP  P43 P43_c01.jpg scan_box=676,1979,1063,2050 size=700x128
2026-12-02 09:07:12 UTC  CROP  P45 P45_c01.jpg scan_box=516,2059,642,2118 size=700x328
2026-12-02 09:10:06 UTC  CROP  P20 P20_c02.jpg scan_box=41,1027,133,1103 size=700x578
2026-12-02 09:10:06 UTC  CROP  P40 P40_c02.jpg scan_box=409,1949,476,2027 size=601x700
2026-12-02 09:10:57 UTC  READINGS  places=31 letters=59 seen_sha256=04048ad33662b96e362f309c8a4044fdeff0088fa8d8c5009f457d1a1ffc7e76
2026-12-02 09:14:44 UTC  CROP  P24 P24_c03.jpg scan_box=671,1138,831,1223 size=700x372
2026-12-02 09:17:34 UTC  APPLY  places=31 changed=18 page_sha256=6a07b9079cbc430126aac84d046e12240bd187a405ce61ca1f32eb603906e39b answers_sha256=44c5e7b55fd1d5bccac5bcd63b67b73a09f55d9399d4874d2d249f78c09958b7 unknown_commands=0
2026-12-02 09:17:34 UTC  DONE  all conditions hold
2026-12-02 09:34:42 UTC  APPLY  places=31 changed=17 page_sha256=0d85a0f34da6492097544687f2c192bdf465e88a6d63cdcdd2c153792b75819c answers_sha256=07a6946be3908de4714d241333fe8f94ae1d41b0b18e07f8b7fa5a66e788b450 unknown_commands=0
2026-12-02 09:34:42 UTC  DONE  all conditions hold
2026-12-02 09:48:11 UTC  DONE  all conditions hold
```
