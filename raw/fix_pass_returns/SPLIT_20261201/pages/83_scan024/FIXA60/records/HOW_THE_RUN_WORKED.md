# How the run worked: FIXA60_83_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_024

Page: cote 83, scan 24. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:19:51 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=23
2026-12-01 15:20:28 UTC  CROP  P01 P01_c01.jpg scan_box=249,39,518,131 size=700x239
2026-12-01 15:20:28 UTC  CROP  P03 P03_c01.jpg scan_box=798,40,972,126 size=700x346
2026-12-01 15:20:28 UTC  CROP  P04 P04_c01.jpg scan_box=598,113,1051,238 size=700x193
2026-12-01 15:20:28 UTC  CROP  P05 P05_c01.jpg scan_box=550,215,758,362 size=700x495
2026-12-01 15:20:29 UTC  CROP  P06 P06_c01.jpg scan_box=1011,223,1493,328 size=700x152
2026-12-01 15:20:29 UTC  CROP  P07 P07_c01.jpg scan_box=359,346,755,445 size=700x175
2026-12-01 15:20:29 UTC  CROP  P08 P08_c01.jpg scan_box=987,315,1491,429 size=700x158
2026-12-01 15:20:29 UTC  CROP  P09 P09_c01.jpg scan_box=357,429,721,536 size=700x206
2026-12-01 15:20:29 UTC  CROP  P10 P10_c01.jpg scan_box=962,420,1380,535 size=700x193
2026-12-01 15:20:29 UTC  CROP  P11 P11_c01.jpg scan_box=348,529,785,634 size=700x168
2026-12-01 15:20:29 UTC  CROP  P12 P12_c01.jpg scan_box=468,596,804,714 size=700x246
2026-12-01 15:20:29 UTC  CROP  P13 P13_c01.jpg scan_box=991,521,1356,614 size=700x178
2026-12-01 15:20:29 UTC  CROP  P14 P14_c01.jpg scan_box=1154,622,1352,713 size=700x322
2026-12-01 15:20:29 UTC  CROP  P14 P14_c02.jpg scan_box=1044,960,1604,1079 size=700x149
2026-12-01 15:20:29 UTC  CROP  P15 P15_c01.jpg scan_box=116,859,336,1083 size=688x700
2026-12-01 15:20:29 UTC  CROP  P16 P16_c01.jpg scan_box=1117,1062,1516,1180 size=700x207
2026-12-01 15:20:29 UTC  CROP  P16 P16_c02.jpg scan_box=759,1178,1038,1317 size=700x349
2026-12-01 15:20:29 UTC  CROP  P17 P17_c01.jpg scan_box=138,1184,617,1411 size=700x332
2026-12-01 15:20:29 UTC  CROP  P18 P18_c01.jpg scan_box=348,1682,1161,1788 size=700x91
2026-12-01 15:20:29 UTC  CROP  P18 P18_c02.jpg scan_box=993,1419,1378,1548 size=700x235
2026-12-01 15:20:29 UTC  CROP  P19 P19_c01.jpg scan_box=304,1798,678,1874 size=700x142
2026-12-01 15:20:29 UTC  CROP  P20 P20_c01.jpg scan_box=689,1856,1038,1954 size=700x197
2026-12-01 15:20:30 UTC  CROP  P21 P21_c01.jpg scan_box=794,1943,1204,2079 size=700x232
2026-12-01 15:20:30 UTC  CROP  P21 P21_c02.jpg scan_box=1303,1929,1665,2050 size=700x234
2026-12-01 15:20:30 UTC  CROP  P22 P22_c01.jpg scan_box=704,2174,1213,2285 size=700x153
2026-12-01 15:20:30 UTC  CROP  P24 P24_c01.jpg scan_box=1006,2270,1335,2352 size=700x174
2026-12-01 15:20:30 UTC  CROP  P25 P25_c01.jpg scan_box=1401,2276,1660,2365 size=700x241
2026-12-01 15:21:16 UTC  READINGS  places=23 letters=42 seen_sha256=c7233e9dc8db3a36ca3d6435ac15625556c01401a09a85fc25dc39740307eac5
2026-12-01 15:21:31 UTC  CROP  P04 P04_c02.jpg scan_box=222,147,375,265 size=700x540
2026-12-01 15:21:31 UTC  CROP  P05 P05_c02.jpg scan_box=608,313,705,358 size=700x325
2026-12-01 15:21:31 UTC  CROP  P08 P08_c02.jpg scan_box=1228,301,1372,406 size=700x510
2026-12-01 15:21:31 UTC  CROP  P12 P12_c02.jpg scan_box=100,597,509,733 size=700x233
2026-12-01 15:21:31 UTC  CROP  P15 P15_c02.jpg scan_box=468,798,803,946 size=700x309
2026-12-01 15:21:31 UTC  CROP  P18 P18_c03.jpg scan_box=817,1682,1149,1776 size=700x198
2026-12-01 15:21:31 UTC  CROP  P22 P22_c02.jpg scan_box=755,2143,896,2251 size=700x536
2026-12-01 15:21:31 UTC  CROP  P25 P25_c02.jpg scan_box=1407,2311,1660,2365 size=700x149
2026-12-01 15:23:00 UTC  APPLY  places=23 changed=3 page_sha256=83e4eaac8c352cd954d27b95bf9e10837a99c402f5f60db14063daed8ef43045 answers_sha256=0960e7eebf9d0893cac8b1aeb4101500f371d2de77b853fa347d4f7fd33fc6d4 unknown_commands=1
2026-12-01 15:23:01 UTC  DONE  all conditions hold
2026-12-01 15:41:10 UTC  DONE  all conditions hold
2026-12-01 15:43:18 UTC  DONE  all conditions hold
```
