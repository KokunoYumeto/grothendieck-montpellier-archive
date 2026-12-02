# How the run worked: P79_30_79_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_30_79_270

Page: cote 79, scan 270. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 22 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:03:25 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=52
2026-12-02 08:06:01 UTC  CROP  P01 P01_c01.jpg scan_box=743,34,1117,122 size=700x165
2026-12-02 08:06:01 UTC  CROP  P02 P02_c01.jpg scan_box=644,119,878,203 size=700x251
2026-12-02 08:06:01 UTC  CROP  P03 P03_c01.jpg scan_box=747,169,897,270 size=700x471
2026-12-02 08:06:01 UTC  CROP  P04 P04_c01.jpg scan_box=1032,143,1246,224 size=700x265
2026-12-02 08:06:01 UTC  CROP  P05 P05_c01.jpg scan_box=1440,142,1542,232 size=700x618
2026-12-02 08:06:01 UTC  CROP  P09 P09_c01.jpg scan_box=640,320,786,389 size=700x331
2026-12-02 08:06:02 UTC  CROP  P12 P12_c01.jpg scan_box=992,243,1618,346 size=700x115
2026-12-02 08:06:02 UTC  CROP  P15 P15_c01.jpg scan_box=630,570,719,633 size=700x496
2026-12-02 08:06:02 UTC  CROP  P18 P18_c01.jpg scan_box=1081,588,1276,663 size=700x269
2026-12-02 08:06:02 UTC  CROP  P20 P20_c01.jpg scan_box=633,665,886,757 size=700x255
2026-12-02 08:06:02 UTC  CROP  P22 P22_c01.jpg scan_box=1155,654,1284,721 size=700x364
2026-12-02 08:06:02 UTC  CROP  P26 P26_c01.jpg scan_box=1306,707,1600,807 size=700x238
2026-12-02 08:06:02 UTC  CROP  P27 P27_c01.jpg scan_box=882,803,1055,899 size=700x388
2026-12-02 08:06:03 UTC  CROP  P29 P29_c01.jpg scan_box=1257,800,1396,875 size=700x378
2026-12-02 08:06:03 UTC  CROP  P31 P31_c01.jpg scan_box=784,907,1301,1011 size=700x141
2026-12-02 08:06:03 UTC  CROP  P32 P32_c01.jpg scan_box=871,990,1123,1065 size=700x208
2026-12-02 08:06:03 UTC  CROP  P33 P33_c01.jpg scan_box=1233,932,1374,1003 size=700x352
2026-12-02 08:06:03 UTC  CROP  P34 P34_c01.jpg scan_box=1228,1665,1475,1741 size=700x215
2026-12-02 08:06:03 UTC  CROP  P36 P36_c01.jpg scan_box=598,1052,924,1152 size=700x215
2026-12-02 08:06:04 UTC  CROP  P38 P38_c01.jpg scan_box=663,1249,951,1372 size=700x299
2026-12-02 08:06:04 UTC  CROP  P39 P39_c01.jpg scan_box=255,1381,550,1546 size=700x392
2026-12-02 08:06:04 UTC  CROP  P43 P43_c01.jpg scan_box=465,1487,577,1571 size=700x525
2026-12-02 08:06:04 UTC  CROP  P45 P45_c01.jpg scan_box=256,1567,487,1664 size=700x294
2026-12-02 08:06:04 UTC  CROP  P46 P46_c01.jpg scan_box=657,1560,773,1654 size=700x567
2026-12-02 08:06:04 UTC  CROP  P47 P47_c01.jpg scan_box=687,1604,925,1712 size=700x318
2026-12-02 08:06:04 UTC  CROP  P48 P48_c01.jpg scan_box=811,1647,1244,1784 size=700x221
2026-12-02 08:06:05 UTC  CROP  P49 P49_c01.jpg scan_box=305,1766,611,1893 size=700x291 on=G04
2026-12-02 08:06:05 UTC  CROP  P50 P50_c01.jpg scan_box=682,1704,1085,1811 size=700x186 on=G04
2026-12-02 08:06:05 UTC  CROP  P50 P50_c02.jpg scan_box=1204,1638,1640,1761 size=700x197 on=G04
2026-12-02 08:06:05 UTC  CROP  P51 P51_c01.jpg scan_box=667,2053,1241,2165 size=700x137
2026-12-02 08:06:05 UTC  CROP  P52 P52_c01.jpg scan_box=1146,2117,1516,2236 size=700x225
2026-12-02 08:06:05 UTC  CROP  P52 P52_c02.jpg scan_box=473,2228,909,2337 size=700x175
2026-12-02 08:06:05 UTC  CROP  P52 P52_c03.jpg scan_box=1231,2221,1656,2345 size=700x204
2026-12-02 08:06:06 UTC  CROP  P53 P53_c01.jpg scan_box=9,1086,598,1679 size=695x700
2026-12-02 08:06:06 UTC  CROP  P53 P53_c02.jpg scan_box=2,1483,584,1963 size=700x577
2026-12-02 08:06:06 UTC  CROP  P53 P53_c03.jpg scan_box=6,1768,393,2088 size=700x579
2026-12-02 08:08:14 UTC  CROP  P34 P34_c02.jpg scan_box=1201,998,1381,1065 size=700x261 on=G02
2026-12-02 08:08:14 UTC  CROP  P28 P28_c01.jpg scan_box=1108,824,1197,882 size=700x456
2026-12-02 08:10:26 UTC  READINGS  places=34 letters=67 seen_sha256=abccfa59840f9ee8fd97dbfa02d848aec777ffaed5df249a55c2bebd32dbd910
2026-12-02 08:13:25 UTC  CROP  P53 P53_c04.jpg scan_box=44,1432,245,1556 size=700x432
2026-12-02 08:16:51 UTC  APPLY  places=34 changed=9 page_sha256=62f0eae8e9e9436044b5c95400183caac88d964b0237065a861e6bfdf8d978d4 answers_sha256=cb1dc4b7368a7e505c881816a0f3672d2f728d76780954cb9c275393071f8683 unknown_commands=0
2026-12-02 08:16:51 UTC  DONE  all conditions hold
2026-12-02 08:31:02 UTC  DONE  all conditions hold
```
