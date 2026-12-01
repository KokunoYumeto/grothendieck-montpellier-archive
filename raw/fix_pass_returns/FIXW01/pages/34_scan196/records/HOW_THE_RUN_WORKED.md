# How the run worked: FIXW01_34_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_196

Page: cote 34, scan 196. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 25 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-11-30 13:04:44 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=33
2026-11-30 13:04:56 UTC  CROP  P03 P03_c01.jpg scan_box=1009,141,1124,193 size=700x317
2026-11-30 13:04:56 UTC  CROP  P04 P04_c01.jpg scan_box=1368,142,1667,219 size=700x180
2026-11-30 13:04:57 UTC  CROP  P05 P05_c01.jpg scan_box=557,209,691,277 size=700x355
2026-11-30 13:04:57 UTC  CROP  P06 P06_c01.jpg scan_box=1073,218,1326,300 size=700x227
2026-11-30 13:04:57 UTC  CROP  P06 P06_c02.jpg scan_box=1326,221,1653,304 size=700x178
2026-11-30 13:04:57 UTC  CROP  P08 P08_c01.jpg scan_box=468,302,723,398 size=700x264
2026-11-30 13:04:57 UTC  CROP  P08 P08_c02.jpg scan_box=731,297,963,394 size=700x293
2026-11-30 13:04:57 UTC  CROP  P09 P09_c01.jpg scan_box=1427,326,1633,396 size=700x238
2026-11-30 13:05:06 UTC  CROP  P10 P10_c01.jpg scan_box=426,398,574,476 size=700x369
2026-11-30 13:05:06 UTC  CROP  P11 P11_c01.jpg scan_box=647,406,1226,480 size=700x89
2026-11-30 13:05:06 UTC  CROP  P13 P13_c01.jpg scan_box=301,599,446,686 size=700x420
2026-11-30 13:05:06 UTC  CROP  P14 P14_c01.jpg scan_box=756,594,898,664 size=700x345
2026-11-30 13:05:07 UTC  CROP  P15 P15_c01.jpg scan_box=985,591,1569,673 size=700x98
2026-11-30 13:05:07 UTC  CROP  P16 P16_c01.jpg scan_box=296,783,462,865 size=700x346
2026-11-30 13:05:07 UTC  CROP  P19 P19_c01.jpg scan_box=864,849,994,929 size=700x431
2026-11-30 13:05:07 UTC  CROP  P20 P20_c01.jpg scan_box=734,947,851,1024 size=700x461
2026-11-30 13:05:18 UTC  CROP  P21 P21_c01.jpg scan_box=1097,931,1291,1032 size=700x364
2026-11-30 13:05:18 UTC  CROP  P24 P24_c01.jpg scan_box=1390,1254,1526,1335 size=700x417
2026-11-30 13:05:18 UTC  CROP  P25 P25_c01.jpg scan_box=294,1383,746,1479 size=700x149
2026-11-30 13:05:18 UTC  CROP  P26 P26_c01.jpg scan_box=924,1465,1417,1548 size=700x118
2026-11-30 13:05:18 UTC  CROP  P27 P27_c01.jpg scan_box=324,1574,596,1645 size=700x183
2026-11-30 13:05:18 UTC  CROP  P28 P28_c01.jpg scan_box=324,1658,427,1723 size=700x442
2026-11-30 13:05:19 UTC  CROP  P29 P29_c01.jpg scan_box=589,1758,699,1836 size=700x496
2026-11-30 13:05:19 UTC  CROP  P31 P31_c01.jpg scan_box=626,1852,747,1933 size=700x469
2026-11-30 13:05:19 UTC  CROP  P30 P30_c01.jpg scan_box=764,1727,1585,1824 size=700x83
2026-11-30 13:05:31 UTC  CROP  P28 P28_c02.jpg scan_box=320,1692,422,1752 size=700x412
2026-11-30 13:05:31 UTC  CROP  P32 P32_c01.jpg scan_box=1347,1818,1622,1889 size=700x181
2026-11-30 13:05:31 UTC  CROP  P32 P32_c02.jpg scan_box=325,1930,865,2003 size=700x95
2026-11-30 13:05:31 UTC  CROP  P33 P33_c01.jpg scan_box=1208,1908,1396,1979 size=700x264
2026-11-30 13:05:32 UTC  CROP  P01 P01_c01.jpg scan_box=266,40,886,130 size=700x102
2026-11-30 13:05:32 UTC  CROP  P01 P01_c02.jpg scan_box=941,54,1504,134 size=700x99
2026-11-30 13:05:32 UTC  CROP  P03 P03_c02.jpg scan_box=1033,157,1092,187 size=700x356
2026-11-30 13:05:32 UTC  CROP  P22 P22_c01.jpg scan_box=1439,968,1621,1028 size=700x231
2026-11-30 13:06:02 UTC  READINGS  places=33 letters=52 seen_sha256=b657adb14374e13365cbd71e0f756e8247cc768746a5bd9a0f28cf12fdee8ba9
2026-11-30 13:06:11 UTC  CROP  P06 P06_c03.jpg scan_box=1267,234,1343,277 size=700x396
2026-11-30 13:06:11 UTC  CROP  P13 P13_c02.jpg scan_box=296,592,470,686 size=700x378
2026-11-30 13:06:11 UTC  CROP  P26 P26_c02.jpg scan_box=922,1464,1238,1541 size=700x171
2026-11-30 13:06:11 UTC  CROP  P27 P27_c02.jpg scan_box=315,1562,597,1647 size=700x211
2026-11-30 13:06:11 UTC  CROP  P30 P30_c02.jpg scan_box=1387,1726,1593,1805 size=700x268
2026-11-30 13:06:12 UTC  CROP  P30 P30_c03.jpg scan_box=309,1850,491,1923 size=700x281
2026-11-30 13:06:12 UTC  CROP  P01 P01_c03.jpg scan_box=274,51,348,110 size=700x558
2026-11-30 13:06:46 UTC  APPLY  places=33 changed=21 page_sha256=4fd5522e3fb782047e9b83f546cd5b3396ce8e9944873b35f2a5d6084f3e6f17 answers_sha256=77fb82987fdae369a606def909c2c7cae3860ab6f46a2385b4f666b98480dd2f unknown_commands=0
2026-11-30 13:06:46 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
