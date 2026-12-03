# How the run worked: Q134x2_29_134-2_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_29_134-2_128

Page: cote 134-2, scan 128. Written by tools/done.py from out/progress.log, 2026-12-03 15:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 57 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 59 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

57 places listed.

| by choice | places |
|---|---|
| mine | 47 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 15 |
| SKELETON | 7 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 35 |
| low | 8 |
| medium | 14 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 52 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:56:11 UTC  PLACES  places=57 pictures=1 his=0 placed_by_map=0
2026-12-03 14:57:01 UTC  CROP  P01 P01_c01.jpg scan_box=1365,977,1529,1259 size=407x700 on=page.jpg
2026-12-03 14:57:01 UTC  CROP  P04 P04_c01.jpg scan_box=168,1227,555,1720 size=549x700 on=page.jpg
2026-12-03 14:57:01 UTC  CROP  P29 P29_c01.jpg scan_box=58,938,618,1243 size=700x381 on=page.jpg
2026-12-03 14:57:02 UTC  CROP  P58 P58_c01.jpg scan_box=1169,2153,1553,2275 size=700x222 on=page.jpg
2026-12-03 14:57:02 UTC  CROP  P05 P05_c01.jpg scan_box=629,957,1201,1247 size=700x355 on=page.jpg
2026-12-03 14:59:06 UTC  CROP  P02 P02_c01.jpg scan_box=1443,1035,1490,1071 size=700x536 on=page.jpg
2026-12-03 14:59:06 UTC  CROP  P03 P03_c01.jpg scan_box=1459,1204,1494,1231 size=700x540 on=page.jpg
2026-12-03 14:59:07 UTC  CROP  P06 P06_c01.jpg scan_box=46,1239,254,1720 size=303x700 on=page.jpg
2026-12-03 14:59:07 UTC  CROP  P30 P30_c01.jpg scan_box=179,1168,387,1228 size=700x202 on=page.jpg
2026-12-03 14:59:07 UTC  CROP  P31 P31_c01.jpg scan_box=398,1161,544,1212 size=700x245 on=page.jpg
2026-12-03 14:59:07 UTC  CROP  P32 P32_c01.jpg scan_box=915,1129,990,1177 size=700x448 on=page.jpg
2026-12-03 14:59:07 UTC  CROP  P33 P33_c01.jpg scan_box=1134,1102,1271,1161 size=700x301 on=page.jpg
2026-12-03 15:00:11 UTC  CROP  P05 P05_c02.jpg scan_box=262,1637,497,1693 size=700x167 on=page.jpg
2026-12-03 15:00:11 UTC  CROP  P07 P07_c01.jpg scan_box=246,1602,520,1661 size=700x151 on=page.jpg
2026-12-03 15:00:12 UTC  CROP  P34 P34_c01.jpg scan_box=46,1157,188,1228 size=700x350 on=page.jpg
2026-12-03 15:01:47 UTC  CROP  P04 P04_c02.jpg scan_box=66,1665,254,1712 size=700x175 on=page.jpg
2026-12-03 15:01:47 UTC  CROP  P06 P06_c02.jpg scan_box=66,1630,254,1677 size=700x175 on=page.jpg
2026-12-03 15:01:47 UTC  CROP  P08 P08_c01.jpg scan_box=78,1598,137,1642 size=700x522 on=page.jpg
2026-12-03 15:01:47 UTC  CROP  P09 P09_c01.jpg scan_box=254,1559,516,1626 size=700x179 on=page.jpg
2026-12-03 15:01:48 UTC  CROP  P10 P10_c01.jpg scan_box=74,1567,137,1611 size=700x489 on=page.jpg
2026-12-03 15:01:48 UTC  CROP  P11 P11_c01.jpg scan_box=246,1540,317,1591 size=700x503 on=page.jpg
2026-12-03 15:01:48 UTC  CROP  P12 P12_c01.jpg scan_box=70,1532,137,1575 size=700x449 on=page.jpg
2026-12-03 15:01:48 UTC  CROP  P13 P13_c01.jpg scan_box=250,1508,313,1556 size=700x533 on=page.jpg
2026-12-03 15:01:48 UTC  CROP  P14 P14_c01.jpg scan_box=70,1493,133,1548 size=700x611 on=page.jpg
2026-12-03 15:01:49 UTC  CROP  P15 P15_c01.jpg scan_box=250,1458,446,1525 size=700x239 on=page.jpg
2026-12-03 15:01:49 UTC  CROP  P16 P16_c01.jpg scan_box=66,1462,133,1517 size=700x575 on=page.jpg
2026-12-03 15:01:49 UTC  CROP  P17 P17_c01.jpg scan_box=262,1434,481,1489 size=700x176 on=page.jpg
2026-12-03 15:03:02 UTC  CROP  P18 P18_c01.jpg scan_box=66,1426,133,1482 size=700x585 on=page.jpg
2026-12-03 15:03:02 UTC  CROP  P19 P19_c01.jpg scan_box=418,1395,493,1450 size=700x513 on=page.jpg
2026-12-03 15:03:02 UTC  CROP  P20 P20_c01.jpg scan_box=62,1395,129,1446 size=700x533 on=page.jpg
2026-12-03 15:03:03 UTC  CROP  P21 P21_c01.jpg scan_box=430,1360,497,1411 size=700x533 on=page.jpg
2026-12-03 15:03:03 UTC  CROP  P22 P22_c01.jpg scan_box=62,1356,129,1411 size=700x575 on=page.jpg
2026-12-03 15:03:03 UTC  CROP  P23 P23_c01.jpg scan_box=426,1325,493,1376 size=700x533 on=page.jpg
2026-12-03 15:03:03 UTC  CROP  P24 P24_c01.jpg scan_box=62,1325,125,1376 size=700x567 on=page.jpg
2026-12-03 15:03:03 UTC  CROP  P25 P25_c01.jpg scan_box=222,1254,505,1360 size=700x262 on=page.jpg
2026-12-03 15:03:04 UTC  CROP  P26 P26_c01.jpg scan_box=58,1290,125,1345 size=700x575 on=page.jpg
2026-12-03 15:04:10 UTC  CROP  P35 P35_c01.jpg scan_box=312,1137,383,1188 size=700x503 on=page.jpg
2026-12-03 15:04:10 UTC  CROP  P36 P36_c01.jpg scan_box=391,1125,544,1185 size=700x275 on=page.jpg
2026-12-03 15:04:11 UTC  CROP  P37 P37_c01.jpg scan_box=1126,1075,1260,1130 size=700x287 on=page.jpg
2026-12-03 15:04:11 UTC  CROP  P38 P38_c01.jpg scan_box=43,1125,184,1181 size=700x278 on=page.jpg
2026-12-03 15:04:11 UTC  CROP  P39 P39_c01.jpg scan_box=172,1106,387,1165 size=700x192 on=page.jpg
2026-12-03 15:04:11 UTC  CROP  P40 P40_c01.jpg scan_box=387,1090,540,1153 size=700x288 on=page.jpg
2026-12-03 15:04:12 UTC  CROP  P41 P41_c01.jpg scan_box=786,1063,888,1118 size=700x377 on=page.jpg
2026-12-03 15:04:12 UTC  CROP  P42 P42_c01.jpg scan_box=899,1059,986,1114 size=700x443 on=page.jpg
2026-12-03 15:04:12 UTC  CROP  P43 P43_c01.jpg scan_box=1122,1039,1256,1095 size=700x293 on=page.jpg
2026-12-03 15:04:12 UTC  CROP  P44 P44_c01.jpg scan_box=39,1090,180,1145 size=700x273 on=page.jpg
2026-12-03 15:04:13 UTC  CROP  P45 P45_c01.jpg scan_box=168,1071,383,1130 size=700x192 on=page.jpg
2026-12-03 15:04:13 UTC  CROP  P46 P46_c01.jpg scan_box=383,1059,536,1118 size=700x270 on=page.jpg
2026-12-03 15:04:43 UTC  CROP  P47 P47_c01.jpg scan_box=559,1039,790,1106 size=700x203 on=page.jpg
2026-12-03 15:04:43 UTC  CROP  P48 P48_c01.jpg scan_box=887,1016,1111,1087 size=700x222 on=page.jpg
2026-12-03 15:04:43 UTC  CROP  P49 P49_c01.jpg scan_box=1001,996,1256,1079 size=700x228 on=page.jpg
2026-12-03 15:04:43 UTC  CROP  P50 P50_c01.jpg scan_box=35,1059,176,1110 size=700x253 on=page.jpg
2026-12-03 15:04:43 UTC  CROP  P51 P51_c01.jpg scan_box=164,1035,379,1102 size=700x218 on=page.jpg
2026-12-03 15:04:44 UTC  CROP  P52 P52_c01.jpg scan_box=383,1024,536,1083 size=700x270 on=page.jpg
2026-12-03 15:04:44 UTC  CROP  P53 P53_c01.jpg scan_box=1114,973,1252,1028 size=700x279 on=page.jpg
2026-12-03 15:04:44 UTC  CROP  P54 P54_c01.jpg scan_box=35,1024,176,1083 size=700x293 on=page.jpg
2026-12-03 15:04:44 UTC  CROP  P55 P55_c01.jpg scan_box=160,1000,376,1063 size=700x204 on=page.jpg
2026-12-03 15:04:44 UTC  CROP  P56 P56_c01.jpg scan_box=379,989,532,1052 size=700x288 on=page.jpg
2026-12-03 15:04:45 UTC  CROP  P57 P57_c01.jpg scan_box=1110,938,1248,997 size=700x299 on=page.jpg
2026-12-03 15:10:25 UTC  READINGS  places=57 letters=57 seen_sha256=4d00be9b0bec63230cad58ffe6ca27cb7be26560e5eab6fbe040edf552c5a9a5
2026-12-03 15:14:24 UTC  APPLY  places=57 changed=52 page_sha256=3925a175f673136dc16fa9ce6312550e0694a0515d6f3c8c815d382d9bd34f36 answers_sha256=77e5edaea2f22ca51c3ca24a2202568be3c4d0434b296e9c7bcc15043a5647dc unknown_commands=0
2026-12-03 15:14:24 UTC  DONE  all conditions hold
2026-12-03 15:18:41 UTC  DONE  all conditions hold
```
