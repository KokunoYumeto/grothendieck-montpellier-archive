# How the run worked: Q85_14_85_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_14_85_078

Page: cote 85, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:30 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=47
2026-12-02 09:03:38 UTC  CROP  P01 P01_c01.jpg scan_box=212,44,387,112 size=700x272
2026-12-02 09:03:38 UTC  CROP  P02 P02_c01.jpg scan_box=690,16,813,94 size=700x444
2026-12-02 09:03:38 UTC  CROP  P03 P03_c01.jpg scan_box=445,96,892,162 size=700x103
2026-12-02 09:03:38 UTC  CROP  P03 P03_c02.jpg scan_box=891,68,1330,142 size=700x118
2026-12-02 09:03:38 UTC  CROP  P04 P04_c01.jpg scan_box=693,128,813,178 size=700x292
2026-12-02 09:03:38 UTC  CROP  P05 P05_c01.jpg scan_box=777,194,952,255 size=700x244
2026-12-02 09:03:39 UTC  CROP  P06 P06_c01.jpg scan_box=944,196,1197,259 size=700x174
2026-12-02 09:03:39 UTC  CROP  P08 P08_c01.jpg scan_box=1371,277,1462,343 size=700x508
2026-12-02 09:03:39 UTC  CROP  P09 P09_c01.jpg scan_box=1274,334,1396,422 size=700x505
2026-12-02 09:03:39 UTC  CROP  P10 P10_c01.jpg scan_box=268,613,472,678 size=700x223
2026-12-02 09:03:39 UTC  CROP  P11 P11_c01.jpg scan_box=564,618,681,675 size=700x341
2026-12-02 09:03:39 UTC  CROP  P12 P12_c01.jpg scan_box=901,606,1216,678 size=700x160
2026-12-02 09:03:40 UTC  CROP  P14 P14_c01.jpg scan_box=1049,696,1195,759 size=700x302
2026-12-02 09:03:40 UTC  CROP  P16 P16_c01.jpg scan_box=414,756,565,837 size=700x375
2026-12-02 09:03:40 UTC  CROP  P18 P18_c01.jpg scan_box=482,986,619,1074 size=700x450
2026-12-02 09:03:40 UTC  CROP  P20 P20_c01.jpg scan_box=851,1150,1123,1216 size=700x170
2026-12-02 09:03:40 UTC  CROP  P21 P21_c01.jpg scan_box=202,1252,278,1324 size=700x663
2026-12-02 09:03:40 UTC  CROP  P22 P22_c01.jpg scan_box=582,1252,807,1315 size=700x196
2026-12-02 09:03:41 UTC  CROP  P25 P25_c01.jpg scan_box=234,1359,378,1422 size=700x306
2026-12-02 09:03:41 UTC  CROP  P27 P27_c01.jpg scan_box=455,1349,542,1410 size=700x491
2026-12-02 09:03:42 UTC  CROP  P28 P28_c01.jpg scan_box=628,1398,978,1477 size=700x158
2026-12-02 09:03:42 UTC  CROP  P29 P29_c01.jpg scan_box=983,1385,1182,1486 size=700x355
2026-12-02 09:03:42 UTC  CROP  P30 P30_c01.jpg scan_box=235,1505,480,1594 size=700x254
2026-12-02 09:03:42 UTC  CROP  P32 P32_c01.jpg scan_box=1280,1512,1497,1583 size=700x229
2026-12-02 09:03:42 UTC  CROP  P34 P34_c01.jpg scan_box=527,1575,664,1679 size=700x531
2026-12-02 09:03:43 UTC  CROP  P36 P36_c01.jpg scan_box=747,1777,1106,1856 size=700x154
2026-12-02 09:03:43 UTC  CROP  P38 P38_c01.jpg scan_box=1085,1927,1349,2000 size=700x194
2026-12-02 09:03:43 UTC  CROP  P39 P39_c01.jpg scan_box=450,2016,703,2089 size=700x202
2026-12-02 09:03:43 UTC  CROP  P40 P40_c01.jpg scan_box=424,2098,652,2170 size=700x221
2026-12-02 09:03:44 UTC  CROP  P42 P42_c01.jpg scan_box=1329,2085,1521,2166 size=700x295
2026-12-02 09:03:44 UTC  CROP  P44 P44_c01.jpg scan_box=694,2165,768,2232 size=700x634
2026-12-02 09:03:44 UTC  CROP  P45 P45_c01.jpg scan_box=776,2158,991,2232 size=700x241
2026-12-02 09:03:44 UTC  CROP  P46 P46_c01.jpg scan_box=1373,2169,1568,2248 size=700x284
2026-12-02 09:03:44 UTC  CROP  P47 P47_c01.jpg scan_box=1487,2261,1645,2339 size=700x346
2026-12-02 09:04:45 UTC  CROP  X01 X01_c01.jpg scan_box=1224,201,1306,254 size=700x452 on=G01
2026-12-02 09:04:45 UTC  CROP  X02 X02_c01.jpg scan_box=769,273,849,328 size=700x481 on=G01
2026-12-02 09:04:45 UTC  CROP  P18 P18_c02.jpg scan_box=908,736,1479,796 size=700x74
2026-12-02 09:05:43 UTC  READINGS  places=33 letters=64 seen_sha256=d4f1a82076b7564fe19c753d411441e38e2310e37b2a8c1228e43abb6fe73dd2
2026-12-02 09:09:49 UTC  CROP  X03 X03_c01.jpg scan_box=1407,688,1540,755 size=700x353 on=G02
2026-12-02 09:09:50 UTC  CROP  X04 X04_c01.jpg scan_box=1123,1502,1232,1583 size=700x520 on=G04
2026-12-02 09:12:45 UTC  APPLY  places=33 changed=19 page_sha256=ae363b31ef76fea39a49b674d17fd875f80092d4424bfcee8c4edabd9e788402 answers_sha256=be83ca4867fc3f550f78c60c527a4ae934d575d8ef7522a73fcf25cdc98c3afa unknown_commands=0
2026-12-02 09:12:45 UTC  DONE  all conditions hold
2026-12-02 09:16:15 UTC  DONE  all conditions hold
```
