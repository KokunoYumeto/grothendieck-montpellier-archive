# How the run worked: FIXA35_79_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_057

Page: cote 79, scan 57. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:12:12 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=20
2026-12-01 15:12:40 UTC  CROP  P01 P01_c01.jpg scan_box=1242,65,1462,126 size=700x194
2026-12-01 15:12:40 UTC  CROP  P02 P02_c01.jpg scan_box=469,119,535,162 size=700x456
2026-12-01 15:12:40 UTC  CROP  P02 P02_c02.jpg scan_box=1054,101,1387,179 size=700x164
2026-12-01 15:12:40 UTC  CROP  P02 P02_c03.jpg scan_box=1011,154,1390,218 size=700x118
2026-12-01 15:12:41 UTC  CROP  P03 P03_c01.jpg scan_box=1025,620,1117,672 size=700x396
2026-12-01 15:12:41 UTC  CROP  P04 P04_c01.jpg scan_box=675,714,1002,820 size=700x227
2026-12-01 15:12:41 UTC  CROP  P04 P04_c02.jpg scan_box=1077,689,1390,786 size=700x217
2026-12-01 15:12:41 UTC  CROP  P04 P04_c03.jpg scan_box=631,820,874,917 size=700x279
2026-12-01 15:12:41 UTC  CROP  P05 P05_c01.jpg scan_box=579,959,1058,1068 size=700x159
2026-12-01 15:12:41 UTC  CROP  P06 P06_c01.jpg scan_box=822,1129,1097,1264 size=700x344
2026-12-01 15:12:41 UTC  CROP  P06 P06_c02.jpg scan_box=1156,1125,1661,1230 size=700x146
2026-12-01 15:12:41 UTC  CROP  P08 P08_c01.jpg scan_box=932,1336,1010,1444 size=506x700
2026-12-01 15:12:41 UTC  CROP  P09 P09_c01.jpg scan_box=1227,1223,1573,1437 size=700x433
2026-12-01 15:12:41 UTC  CROP  P09 P09_c02.jpg scan_box=273,1523,478,1626 size=700x352
2026-12-01 15:12:41 UTC  CROP  P11 P11_c01.jpg scan_box=282,1645,400,1739 size=700x558
2026-12-01 15:12:41 UTC  CROP  P12 P12_c01.jpg scan_box=1069,1561,1357,1661 size=700x243
2026-12-01 15:12:41 UTC  CROP  P13 P13_c01.jpg scan_box=1464,1525,1570,1618 size=700x614
2026-12-01 15:12:41 UTC  CROP  P14 P14_c01.jpg scan_box=284,1715,449,1797 size=700x348
2026-12-01 15:12:42 UTC  CROP  P16 P16_c01.jpg scan_box=287,1814,389,1909 size=700x652
2026-12-01 15:12:42 UTC  CROP  P17 P17_c01.jpg scan_box=465,1795,558,1891 size=678x700
2026-12-01 15:12:42 UTC  CROP  P18 P18_c01.jpg scan_box=711,1667,847,1792 size=700x643
2026-12-01 15:12:42 UTC  CROP  P19 P19_c01.jpg scan_box=612,1854,1036,1987 size=700x220
2026-12-01 15:12:42 UTC  CROP  P19 P19_c02.jpg scan_box=797,1959,1121,2067 size=700x233
2026-12-01 15:12:42 UTC  CROP  P19 P19_c03.jpg scan_box=1200,1927,1495,2030 size=700x244
2026-12-01 15:12:42 UTC  CROP  P19 P19_c04.jpg scan_box=1539,1935,1671,2021 size=700x456
2026-12-01 15:12:42 UTC  CROP  P20 P20_c01.jpg scan_box=295,2073,913,2191 size=700x134
2026-12-01 15:12:42 UTC  CROP  P21 P21_c01.jpg scan_box=1036,2041,1215,2155 size=700x446
2026-12-01 15:12:42 UTC  CROP  P22 P22_c01.jpg scan_box=1352,2049,1500,2148 size=700x468
2026-12-01 15:12:42 UTC  CROP  P24 P24_c01.jpg scan_box=422,2235,941,2356 size=700x163
2026-12-01 15:12:42 UTC  CROP  P24 P24_c02.jpg scan_box=1004,2188,1209,2285 size=700x331
2026-12-01 15:12:43 UTC  CROP  P24 P24_c03.jpg scan_box=1372,2217,1644,2325 size=700x278
2026-12-01 15:12:43 UTC  CROP  P25 P25_c01.jpg scan_box=0,2042,625,2349 size=700x344 on=page.jpg
2026-12-01 15:13:01 UTC  CROP  P25 P25_c02.jpg scan_box=12,2085,238,2177 size=700x285 on=G04
2026-12-01 15:13:01 UTC  CROP  P25 P25_c03.jpg scan_box=150,1984,430,2136 size=700x380 on=G04
2026-12-01 15:13:01 UTC  CROP  P25 P25_c04.jpg scan_box=8,2159,237,2315 size=700x477 on=G04
2026-12-01 15:13:01 UTC  CROP  P24 P24_c04.jpg scan_box=1008,2282,1385,2338 size=700x104
2026-12-01 15:13:01 UTC  CROP  P06 P06_c03.jpg scan_box=1127,1130,1307,1242 size=700x436
2026-12-01 15:13:32 UTC  READINGS  places=21 letters=34 seen_sha256=8f5bd6dccd1a56cbfdf56bd95c3d057bded9f6ac205fa724e9f65e05eac06823
2026-12-01 15:13:53 UTC  CROP  P02 P02_c04.jpg scan_box=601,111,1016,165 size=700x91
2026-12-01 15:13:53 UTC  CROP  P06 P06_c04.jpg scan_box=1455,1119,1656,1215 size=700x334
2026-12-01 15:13:53 UTC  CROP  P19 P19_c05.jpg scan_box=1058,1921,1215,2048 size=700x566
2026-12-01 15:13:53 UTC  CROP  P25 P25_c05.jpg scan_box=12,2015,431,2171 size=700x261 on=G04
2026-12-01 15:13:53 UTC  CROP  P24 P24_c05.jpg scan_box=997,2228,1222,2340 size=700x348
2026-12-01 15:15:17 UTC  APPLY  places=21 changed=8 page_sha256=9869658a8d7a4d951790136d5e930fd6fd8a18a1828eefec7c9d77407ce09b21 answers_sha256=39a110e287d700f9467390e0f6b746e67d76239d27a92253eaeb63f6cf485f86 unknown_commands=0
2026-12-01 15:15:18 UTC  DONE  all conditions hold
2026-12-01 15:37:00 UTC  DONE  all conditions hold
```
