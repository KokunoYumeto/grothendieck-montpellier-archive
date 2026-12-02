# How the run worked: Q50_01_50_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q50_01_50_008

Page: cote 50, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:27 UTC  PLACES  places=31 pictures=7 his=0 placed_by_map=34
2026-12-02 11:59:57 UTC  CROP  P01 P01_c01.jpg scan_box=730,65,877,155 size=700x429
2026-12-02 11:59:57 UTC  CROP  P02 P02_c01.jpg scan_box=1275,38,1680,171 size=700x230
2026-12-02 11:59:57 UTC  CROP  P03 P03_c01.jpg scan_box=375,236,929,338 size=700x129
2026-12-02 11:59:57 UTC  CROP  P03 P03_c02.jpg scan_box=986,236,1205,326 size=700x288
2026-12-02 11:59:57 UTC  CROP  P04 P04_c01.jpg scan_box=689,341,792,408 size=700x455
2026-12-02 11:59:57 UTC  CROP  P05 P05_c01.jpg scan_box=1072,329,1199,400 size=700x391
2026-12-02 11:59:58 UTC  CROP  P06 P06_c01.jpg scan_box=1314,310,1649,411 size=700x211
2026-12-02 11:59:58 UTC  CROP  P08 P08_c01.jpg scan_box=1070,398,1359,472 size=700x179
2026-12-02 11:59:58 UTC  CROP  P09 P09_c01.jpg scan_box=665,497,1157,653 size=700x222
2026-12-02 11:59:58 UTC  CROP  P10 P10_c01.jpg scan_box=826,648,932,737 size=700x588
2026-12-02 11:59:58 UTC  CROP  P11 P11_c01.jpg scan_box=1444,648,1551,720 size=700x471
2026-12-02 11:59:59 UTC  CROP  P12 P12_c01.jpg scan_box=1538,636,1660,723 size=700x499
2026-12-02 11:59:59 UTC  CROP  P13 P13_c01.jpg scan_box=534,799,841,901 size=700x233
2026-12-02 11:59:59 UTC  CROP  P13 P13_c02.jpg scan_box=872,785,1477,899 size=700x132
2026-12-02 11:59:59 UTC  CROP  P14 P14_c01.jpg scan_box=514,903,598,974 size=700x592
2026-12-02 11:59:59 UTC  CROP  P16 P16_c01.jpg scan_box=1479,927,1667,998 size=700x264
2026-12-02 12:00:00 UTC  CROP  P17 P17_c01.jpg scan_box=929,941,1430,1033 size=700x129
2026-12-02 12:00:00 UTC  CROP  P18 P18_c01.jpg scan_box=96,1005,335,1098 size=700x272
2026-12-02 12:00:00 UTC  CROP  P19 P19_c01.jpg scan_box=1416,951,1668,1077 size=700x350 on=page.jpg
2026-12-02 12:00:00 UTC  CROP  P21 P21_c01.jpg scan_box=1111,1048,1357,1132 size=700x239
2026-12-02 12:00:00 UTC  CROP  P22 P22_c01.jpg scan_box=338,1151,553,1239 size=700x287
2026-12-02 12:00:01 UTC  CROP  P23 P23_c01.jpg scan_box=546,1149,709,1235 size=700x369
2026-12-02 12:00:01 UTC  CROP  P24 P24_c01.jpg scan_box=1029,1147,1117,1246 size=622x700
2026-12-02 12:00:01 UTC  CROP  P25 P25_c01.jpg scan_box=692,1256,911,1332 size=700x243
2026-12-02 12:00:01 UTC  CROP  P26 P26_c01.jpg scan_box=1063,1267,1160,1321 size=700x390
2026-12-02 12:00:01 UTC  CROP  P27 P27_c01.jpg scan_box=374,1331,772,1415 size=700x148
2026-12-02 12:00:02 UTC  CROP  P28 P28_c01.jpg scan_box=785,1332,1076,1399 size=700x161
2026-12-02 12:00:02 UTC  CROP  P30 P30_c01.jpg scan_box=1172,1468,1623,1540 size=700x112
2026-12-02 12:00:02 UTC  CROP  P32 P32_c01.jpg scan_box=662,1731,863,1821 size=700x313
2026-12-02 12:00:02 UTC  CROP  P32 P32_c02.jpg scan_box=1028,1728,1282,1824 size=700x265
2026-12-02 12:00:02 UTC  CROP  P36 P36_c01.jpg scan_box=28,482,288,951 size=388x700
2026-12-02 12:02:42 UTC  CROP  P03 P03_c03.jpg scan_box=407,268,535,336 size=700x372 on=G02
2026-12-02 12:02:43 UTC  CROP  P16 P16_c02.jpg scan_box=1467,883,1670,950 size=700x231 on=G03
2026-12-02 12:02:43 UTC  CROP  P36 P36_c02.jpg scan_box=34,273,280,488 size=700x612 on=M01
2026-12-02 12:04:00 UTC  READINGS  places=31 letters=59 seen_sha256=dd9277d7c0417a48b6260314de363495133e90a096c0698a12e4205c6856cdf3
2026-12-02 12:06:47 UTC  CROP  X01 X01_c01.jpg scan_box=1354,1237,1584,1318 size=700x247 on=G04
2026-12-02 12:10:29 UTC  APPLY  places=31 changed=14 page_sha256=6d9d81e599536a93cce041bae321d321e64337e3d0bd499c33a3a75f246b3a6a answers_sha256=1807694eded236fe6b15656b197aa85592cc573be7dd6292ac023c4503ecebb8 unknown_commands=0
2026-12-02 12:10:29 UTC  DONE  all conditions hold
2026-12-02 12:21:35 UTC  DONE  all conditions hold
```
