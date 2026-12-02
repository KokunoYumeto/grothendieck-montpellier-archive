# How the run worked: Q88_01_88_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_01_88_003

Page: cote 88, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:31 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=32
2026-12-02 11:26:13 UTC  CROP  P01 P01_c01.jpg scan_box=846,20,952,137 size=634x700
2026-12-02 11:26:13 UTC  CROP  P02 P02_c01.jpg scan_box=1205,141,1308,231 size=700x612
2026-12-02 11:26:13 UTC  CROP  P03 P03_c01.jpg scan_box=1427,221,1655,332 size=700x341
2026-12-02 11:26:13 UTC  CROP  P04 P04_c01.jpg scan_box=1318,310,1432,388 size=700x479
2026-12-02 11:26:13 UTC  CROP  P05 P05_c01.jpg scan_box=1493,439,1633,517 size=700x390
2026-12-02 11:26:14 UTC  CROP  P06 P06_c01.jpg scan_box=1147,712,1293,804 size=700x441
2026-12-02 11:26:14 UTC  CROP  P07 P07_c01.jpg scan_box=1123,853,1280,948 size=700x424
2026-12-02 11:26:14 UTC  CROP  P07 P07_c02.jpg scan_box=1302,900,1428,983 size=700x461
2026-12-02 11:26:14 UTC  CROP  P10 P10_c01.jpg scan_box=1338,1202,1418,1277 size=700x656
2026-12-02 11:26:14 UTC  CROP  P13 P13_c01.jpg scan_box=1313,1386,1407,1456 size=700x521 on=G03
2026-12-02 11:26:14 UTC  CROP  P16 P16_c01.jpg scan_box=1075,1526,1416,1600 size=700x152 on=G03
2026-12-02 11:26:15 UTC  CROP  P17 P17_c01.jpg scan_box=118,462,220,542 size=700x549
2026-12-02 11:26:15 UTC  CROP  P18 P18_c01.jpg scan_box=128,540,288,635 size=700x416
2026-12-02 11:26:15 UTC  CROP  P19 P19_c01.jpg scan_box=392,738,636,830 size=700x264
2026-12-02 11:26:15 UTC  CROP  P20 P20_c01.jpg scan_box=625,742,798,830 size=700x356
2026-12-02 11:26:15 UTC  CROP  P21 P21_c01.jpg scan_box=757,731,962,820 size=700x304
2026-12-02 11:26:15 UTC  CROP  P22 P22_c01.jpg scan_box=400,890,576,975 size=700x338 on=G02
2026-12-02 11:26:15 UTC  CROP  P23 P23_c01.jpg scan_box=560,843,709,934 size=700x428 on=G02
2026-12-02 11:26:16 UTC  CROP  P24 P24_c01.jpg scan_box=300,957,612,1056 size=700x222 on=G02
2026-12-02 11:26:16 UTC  CROP  P25 P25_c01.jpg scan_box=267,1422,496,1512 size=700x275
2026-12-02 11:26:16 UTC  CROP  P27 P27_c01.jpg scan_box=283,1709,606,1782 size=700x158
2026-12-02 11:26:16 UTC  CROP  P28 P28_c01.jpg scan_box=1196,1883,1306,1947 size=700x407
2026-12-02 11:26:16 UTC  CROP  P29 P29_c01.jpg scan_box=1342,1872,1497,1943 size=700x321
2026-12-02 11:26:16 UTC  CROP  P30 P30_c01.jpg scan_box=807,2043,972,2162 size=700x505
2026-12-02 11:26:17 UTC  CROP  P32 P32_c01.jpg scan_box=564,2266,679,2341 size=700x457
2026-12-02 11:26:17 UTC  CROP  P33 P33_c01.jpg scan_box=840,2274,952,2335 size=700x381
2026-12-02 11:28:17 UTC  READINGS  places=25 letters=49 seen_sha256=3e29389aa094d4f9f9e23f32512f641ecd1a956ed42fa4f5c0ba18290cb9792d
2026-12-02 11:29:35 UTC  CROP  P21 P21_c02.jpg scan_box=268,832,426,907 size=700x332
2026-12-02 11:29:35 UTC  CROP  P08 P08_c01.jpg scan_box=1315,994,1564,1113 size=700x335
2026-12-02 11:29:35 UTC  CROP  P29 P29_c02.jpg scan_box=1184,430,1464,505 size=700x188 on=G01
2026-12-02 11:32:50 UTC  APPLY  places=25 changed=7 page_sha256=0fcba4b53f11e8f6be4898e14dd2ab0986640d2b4a211005d673dd55e7b1f36e answers_sha256=7ee164cc94ea23c7072b7a61dd4c3bdf0833cff5c94fa8f15bbeec9e3f728b8d unknown_commands=0
2026-12-02 11:32:51 UTC  DONE  all conditions hold
2026-12-02 12:00:17 UTC  APPLY  places=25 changed=8 page_sha256=870a4e100a3d3c389c72ff069f0eb2af029f3789c335afafbce95530d87a250c answers_sha256=e1e8658bc8127a4d3fc5efdd3d422d525fc2483f78d005ede9f9c1a93a4cfbfc unknown_commands=0
2026-12-02 12:00:17 UTC  DONE  all conditions hold
2026-12-02 12:00:52 UTC  DONE  all conditions hold
```
