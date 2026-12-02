# How the run worked: Q93_25_93_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_25_93_087

Page: cote 93, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 43 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 54 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

43 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 10 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 25 |
| low | 3 |
| medium | 15 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:25 UTC  PLACES  places=43 pictures=7 his=0 placed_by_map=49
2026-12-02 09:10:04 UTC  CROP  P01 P01_c01.jpg scan_box=601,56,756,115 size=700x266
2026-12-02 09:10:04 UTC  CROP  P02 P02_c01.jpg scan_box=778,53,1015,118 size=700x192
2026-12-02 09:10:04 UTC  CROP  P03 P03_c01.jpg scan_box=1004,40,1260,302 size=684x700
2026-12-02 09:10:05 UTC  CROP  P04 P04_c01.jpg scan_box=524,537,822,641 size=700x244 on=G02
2026-12-02 09:10:05 UTC  CROP  P05 P05_c01.jpg scan_box=459,616,789,685 size=700x146 on=G02
2026-12-02 09:10:05 UTC  CROP  P07 P07_c01.jpg scan_box=1270,858,1441,949 size=700x373 on=G03
2026-12-02 09:10:05 UTC  CROP  P08 P08_c01.jpg scan_box=942,910,1102,993 size=700x363 on=G03
2026-12-02 09:10:05 UTC  CROP  P09 P09_c01.jpg scan_box=393,994,1154,1132 size=700x127 on=G03
2026-12-02 09:10:05 UTC  CROP  P10 P10_c01.jpg scan_box=113,1227,825,1330 size=700x101 on=G04
2026-12-02 09:10:06 UTC  CROP  P10 P10_c02.jpg scan_box=804,1209,1441,1327 size=700x130 on=G04
2026-12-02 09:10:06 UTC  CROP  P11 P11_c01.jpg scan_box=400,1288,632,1346 size=700x175 on=G04
2026-12-02 09:10:06 UTC  CROP  P12 P12_c01.jpg scan_box=621,1283,777,1349 size=700x296 on=G04
2026-12-02 09:10:06 UTC  CROP  P13 P13_c01.jpg scan_box=764,1282,1060,1351 size=700x163 on=G04
2026-12-02 09:10:06 UTC  CROP  P14 P14_c01.jpg scan_box=1187,1276,1429,1338 size=700x179 on=G04
2026-12-02 09:10:06 UTC  CROP  P17 P17_c01.jpg scan_box=407,1429,933,1613 size=700x245 on=G04
2026-12-02 09:10:07 UTC  CROP  P17 P17_c02.jpg scan_box=940,1466,1500,1583 size=700x146 on=G04
2026-12-02 09:10:42 UTC  CROP  P18 P18_c01.jpg scan_box=353,1585,1332,1648 size=700x45 on=G05
2026-12-02 09:10:43 UTC  CROP  P20 P20_c01.jpg scan_box=441,1618,1189,1706 size=700x82 on=G05
2026-12-02 09:10:43 UTC  CROP  P24 P24_c01.jpg scan_box=731,1790,1117,1856 size=700x120 on=G06
2026-12-02 09:10:43 UTC  CROP  P27 P27_c01.jpg scan_box=1138,1837,1380,1920 size=700x240 on=G06
2026-12-02 09:10:43 UTC  CROP  P28 P28_c01.jpg scan_box=629,1920,1209,2184 size=700x319 on=G06
2026-12-02 09:10:43 UTC  CROP  P29 P29_c01.jpg scan_box=2026,56,2466,157 size=700x161 on=G01
2026-12-02 09:10:44 UTC  CROP  P29 P29_c02.jpg scan_box=2318,46,2898,202 size=700x188 on=page.jpg
2026-12-02 09:10:44 UTC  CROP  P30 P30_c01.jpg scan_box=1900,359,2268,497 size=700x262 on=G02
2026-12-02 09:10:44 UTC  CROP  P31 P31_c01.jpg scan_box=2565,486,2874,561 size=700x170 on=G02
2026-12-02 09:10:44 UTC  CROP  P31 P31_c02.jpg scan_box=1793,569,2132,653 size=700x173 on=G02
2026-12-02 09:10:44 UTC  CROP  P33 P33_c01.jpg scan_box=1886,722,2113,786 size=700x197 on=G03
2026-12-02 09:10:45 UTC  CROP  P34 P34_c01.jpg scan_box=2082,708,2420,786 size=700x162 on=G03
2026-12-02 09:10:45 UTC  CROP  P35 P35_c01.jpg scan_box=2364,715,2508,783 size=700x331 on=G03
2026-12-02 09:10:45 UTC  CROP  P36 P36_c01.jpg scan_box=1867,764,2145,882 size=700x297 on=G03
2026-12-02 09:10:45 UTC  CROP  P37 P37_c01.jpg scan_box=2151,747,2850,875 size=700x128 on=G03
2026-12-02 09:10:45 UTC  CROP  P38 P38_c01.jpg scan_box=1661,1004,1821,1091 size=700x381 on=G03
2026-12-02 09:11:28 UTC  CROP  P40 P40_c01.jpg scan_box=2158,1165,2860,1268 size=700x103 on=G04
2026-12-02 09:11:28 UTC  CROP  P41 P41_c01.jpg scan_box=2466,1234,2924,1327 size=700x142 on=G04
2026-12-02 09:11:28 UTC  CROP  P42 P42_c01.jpg scan_box=1939,1384,2200,1444 size=700x161
2026-12-02 09:11:28 UTC  CROP  P43 P43_c01.jpg scan_box=1795,1574,2075,1662 size=700x220
2026-12-02 09:11:28 UTC  CROP  P44 P44_c01.jpg scan_box=1961,1672,2479,1751 size=700x107
2026-12-02 09:11:29 UTC  CROP  P45 P45_c01.jpg scan_box=2459,1655,2728,1736 size=700x211
2026-12-02 09:11:29 UTC  CROP  P46 P46_c01.jpg scan_box=1764,1756,2444,1857 size=700x104
2026-12-02 09:11:29 UTC  CROP  P48 P48_c01.jpg scan_box=2234,1906,2810,2007 size=700x123
2026-12-02 09:11:29 UTC  CROP  P49 P49_c01.jpg scan_box=2045,2032,2573,2098 size=700x88
2026-12-02 09:11:29 UTC  CROP  P50 P50_c01.jpg scan_box=314,316,537,453 size=700x430 on=G01
2026-12-02 09:11:29 UTC  CROP  P51 P51_c01.jpg scan_box=1426,576,1743,851 size=700x607 on=G02
2026-12-02 09:11:30 UTC  CROP  P52 P52_c01.jpg scan_box=84,1659,426,1770 size=700x227 on=G05
2026-12-02 09:11:30 UTC  CROP  P53 P53_c01.jpg scan_box=91,1901,520,2205 size=700x496 on=G06
2026-12-02 09:11:30 UTC  CROP  P54 P54_c01.jpg scan_box=2195,537,2885,675 size=700x140 on=G02
2026-12-02 09:11:30 UTC  CROP  P55 P55_c01.jpg scan_box=1412,631,1770,1026 size=634x700 on=G03
2026-12-02 09:11:30 UTC  CROP  X01 X01_c01.jpg scan_box=1523,1111,1770,1223 size=700x317 on=G04
2026-12-02 09:12:20 UTC  CROP  P10 P10_c03.jpg scan_box=276,1274,586,1329 size=700x124 on=G04
2026-12-02 09:12:20 UTC  CROP  P11 P11_c02.jpg scan_box=1101,1200,1441,1295 size=700x196 on=G04
2026-12-02 09:12:20 UTC  CROP  P17 P17_c03.jpg scan_box=572,1507,849,1568 size=700x154 on=G04
2026-12-02 09:12:20 UTC  CROP  P37 P37_c02.jpg scan_box=1842,863,2573,969 size=700x102 on=G03
2026-12-02 09:12:20 UTC  CROP  P40 P40_c02.jpg scan_box=2432,1119,2930,1222 size=700x145 on=G04
2026-12-02 09:12:20 UTC  CROP  P46 P46_c02.jpg scan_box=2363,1760,2979,1855 size=700x108 on=G05
2026-12-02 09:14:15 UTC  READINGS  places=43 letters=83 seen_sha256=048eb3d79841065cf41870b63ed4c7905e5c41a78883f3cde05d8d9cd0b47eb4
2026-12-02 09:16:35 UTC  CROP  P37 P37_c03.jpg scan_box=2725,846,2979,971 size=700x344 on=G03
2026-12-02 09:16:35 UTC  CROP  X02 X02_c01.jpg scan_box=523,1587,1074,1638 size=700x65 on=G05
2026-12-02 09:16:35 UTC  CROP  X03 X03_c01.jpg scan_box=2443,636,2622,699 size=700x246 on=G03
2026-12-02 09:30:05 UTC  APPLY  places=43 changed=24 page_sha256=9ac1ce0a958a90b5bead6a15093f9165a9f706fc8f0f4c0869a5e972494869b7 answers_sha256=0a3ee366bd091990386437a5a4a41ba0752194d711d2f0881af56aece8be0599 unknown_commands=0
2026-12-02 09:30:06 UTC  DONE  all conditions hold
2026-12-02 09:32:48 UTC  DONE  all conditions hold
```
