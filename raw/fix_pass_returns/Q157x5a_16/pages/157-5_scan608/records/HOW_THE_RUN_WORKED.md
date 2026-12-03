# How the run worked: Q157x5a_16_157-5_608

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_16_157-5_608

Page: cote 157-5, scan 608. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:49 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=48
2026-12-03 15:27:14 UTC  CROP  P03 P03_c01.jpg scan_box=1381,87,1475,177 size=700x670
2026-12-03 15:27:15 UTC  CROP  P04 P04_c01.jpg scan_box=781,183,853,239 size=700x544
2026-12-03 15:27:15 UTC  CROP  P07 P07_c01.jpg scan_box=434,395,528,460 size=700x484
2026-12-03 15:27:15 UTC  CROP  P08 P08_c01.jpg scan_box=1136,362,1286,442 size=700x373
2026-12-03 15:27:15 UTC  CROP  P10 P10_c01.jpg scan_box=448,442,947,527 size=700x119
2026-12-03 15:27:16 UTC  CROP  P25 P25_c01.jpg scan_box=849,1191,940,1258 size=700x515
2026-12-03 15:27:16 UTC  CROP  P28 P28_c01.jpg scan_box=523,1368,720,1439 size=700x252
2026-12-03 15:27:16 UTC  CROP  P32 P32_c01.jpg scan_box=1030,1408,1151,1492 size=700x486
2026-12-03 15:27:17 UTC  CROP  P33 P33_c01.jpg scan_box=1170,1410,1306,1475 size=700x335
2026-12-03 15:27:17 UTC  CROP  P35 P35_c01.jpg scan_box=886,1622,1009,1705 size=700x472
2026-12-03 15:27:17 UTC  CROP  P36 P36_c01.jpg scan_box=1037,1583,1167,1681 size=700x528
2026-12-03 15:27:17 UTC  CROP  P38 P38_c01.jpg scan_box=884,1684,1168,1803 size=700x293
2026-12-03 15:27:18 UTC  CROP  P39 P39_c01.jpg scan_box=443,1824,647,1943 size=700x408
2026-12-03 15:27:18 UTC  CROP  P40 P40_c01.jpg scan_box=693,1806,838,1892 size=700x415
2026-12-03 15:27:18 UTC  CROP  P43 P43_c01.jpg scan_box=1084,1880,1254,1970 size=700x371
2026-12-03 15:27:19 UTC  CROP  P44 P44_c01.jpg scan_box=1390,1950,1552,2041 size=700x393
2026-12-03 15:27:19 UTC  CROP  P24 P24_c01.jpg scan_box=394,1217,563,1295 size=700x323 on=G04
2026-12-03 15:29:26 UTC  READINGS  places=16 letters=16 seen_sha256=d9c6bd080684a70e926c3ad2799bb46cf064eca36a2303557ad18ac06955a30c
2026-12-03 15:31:03 UTC  CROP  P38 P38_c02.jpg scan_box=950,1715,1001,1769 size=661x700
2026-12-03 15:31:03 UTC  CROP  X01 X01_c01.jpg scan_box=1321,906,1504,1004 size=700x375 on=G03
2026-12-03 15:34:04 UTC  APPLY  places=16 changed=14 page_sha256=45dcb53e66c93247d91c4208461f849aab1212558fe930dd871880c0148e421d answers_sha256=27c6fdd0030587013c6b01775bcc1f21265bfb9777e69a1842a15c4b852a7c1a unknown_commands=0
2026-12-03 15:34:04 UTC  DONE  all conditions hold
```
