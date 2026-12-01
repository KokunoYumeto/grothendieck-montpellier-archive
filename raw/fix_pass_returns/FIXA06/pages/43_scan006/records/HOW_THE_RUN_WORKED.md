# How the run worked: FIXA06_43_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA06_43_006

Page: cote 43, scan 6. Written by tools/done.py from out/progress.log, 2026-12-01 10:39:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 13 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 23 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:09:16 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=0
2026-12-01 10:09:53 UTC  CROP  P01 P01_c01.jpg scan_box=187,306,873,538 size=700x237 on=page.jpg
2026-12-01 10:09:53 UTC  CROP  P01 P01_c02.jpg scan_box=892,318,1295,530 size=700x368 on=page.jpg
2026-12-01 10:09:53 UTC  CROP  P01 P01_c03.jpg scan_box=1278,362,1737,542 size=700x275 on=page.jpg
2026-12-01 10:09:53 UTC  CROP  P02 P02_c01.jpg scan_box=435,542,617,618 size=700x292
2026-12-01 10:09:53 UTC  CROP  P04 P04_c01.jpg scan_box=1089,618,1323,694 size=700x227
2026-12-01 10:09:54 UTC  CROP  P06 P06_c01.jpg scan_box=473,659,677,766 size=700x367
2026-12-01 10:10:05 UTC  CROP  P08 P08_c01.jpg scan_box=238,868,462,934 size=700x206
2026-12-01 10:10:05 UTC  CROP  P10 P10_c01.jpg scan_box=589,927,729,1007 size=700x400
2026-12-01 10:10:05 UTC  CROP  P11 P11_c01.jpg scan_box=1630,956,1742,1027 size=700x444
2026-12-01 10:10:05 UTC  CROP  P12 P12_c01.jpg scan_box=748,1036,862,1107 size=700x436
2026-12-01 10:10:06 UTC  CROP  P13 P13_c01.jpg scan_box=242,1127,379,1182 size=700x281
2026-12-01 10:10:06 UTC  CROP  P14 P14_c01.jpg scan_box=1192,1140,1334,1199 size=700x291 on=G03
2026-12-01 10:10:06 UTC  CROP  P15 P15_c01.jpg scan_box=684,1195,861,1251 size=700x221
2026-12-01 10:10:20 UTC  CROP  P17 P17_c01.jpg scan_box=903,1259,1046,1319 size=700x294
2026-12-01 10:10:20 UTC  CROP  P18 P18_c01.jpg scan_box=504,1308,627,1363 size=700x313
2026-12-01 10:10:21 UTC  CROP  P19 P19_c01.jpg scan_box=1597,1323,1718,1396 size=700x422
2026-12-01 10:10:21 UTC  CROP  P20 P20_c01.jpg scan_box=275,1412,398,1483 size=700x404
2026-12-01 10:10:21 UTC  CROP  P21 P21_c01.jpg scan_box=569,1417,758,1483 size=700x244
2026-12-01 10:10:21 UTC  CROP  P23 P23_c01.jpg scan_box=419,1487,606,1545 size=700x217
2026-12-01 10:10:21 UTC  CROP  P24 P24_c01.jpg scan_box=1597,1453,1735,1533 size=700x406
2026-12-01 10:10:32 UTC  CROP  P25 P25_c01.jpg scan_box=1232,1657,1432,1795 size=700x483 on=G04
2026-12-01 10:10:32 UTC  CROP  P25 P25_c02.jpg scan_box=1565,1760,1663,1817 size=700x407 on=G04
2026-12-01 10:10:32 UTC  CROP  P26 P26_c01.jpg scan_box=266,1971,570,2067 size=700x221 on=page.jpg
2026-12-01 10:10:33 UTC  CROP  P27 P27_c01.jpg scan_box=711,1967,855,2037 size=700x340 on=G04
2026-12-01 10:10:33 UTC  CROP  P28 P28_c01.jpg scan_box=625,2118,869,2169 size=700x146
2026-12-01 10:10:33 UTC  CROP  P31 P31_c01.jpg scan_box=930,2159,1326,2216 size=700x101
2026-12-01 10:10:33 UTC  CROP  P05 P05_c01.jpg scan_box=201,590,365,645 size=700x235
2026-12-01 10:11:16 UTC  READINGS  places=33 letters=52 seen_sha256=2cbeab900b2fb1dfde677585bdeb26761de222e216f84ce8267270cb5815b291
2026-12-01 10:11:26 UTC  CROP  P29 P29_c01.jpg scan_box=845,2120,1088,2167 size=700x135
2026-12-01 10:11:27 UTC  CROP  P30 P30_c01.jpg scan_box=1304,2108,1533,2163 size=700x168
2026-12-01 10:11:27 UTC  CROP  P32 P32_c01.jpg scan_box=868,310,996,398 size=700x481 on=page.jpg
2026-12-01 10:11:27 UTC  CROP  P33 P33_c01.jpg scan_box=1426,1091,1741,1187 size=700x213 on=page.jpg
2026-12-01 10:11:27 UTC  CROP  P16 P16_c01.jpg scan_box=248,1246,432,1294 size=700x183
2026-12-01 10:11:28 UTC  CROP  P25 P25_c03.jpg scan_box=960,1793,1159,1851 size=700x204 on=G04
2026-12-01 10:12:20 UTC  APPLY  places=33 changed=15 page_sha256=6d6a31e3243a815f2259cbd3248f76a4989b4d110adc03b431e83376095b8380 answers_sha256=7f3ff73c2ed0a40c46379c176fdd74c05cda87e08022d66654943311fa3255ee unknown_commands=0
2026-12-01 10:12:46 UTC  APPLY  places=33 changed=15 page_sha256=2259fd7a75ad41318402d893b636371971a6cf8f40917c3a6dae9c0c706724fb answers_sha256=16382fb9352a168dcc94c9bb01fff0a51e7bc4ffd07a440612ad6987ecdfd4e6 unknown_commands=0
2026-12-01 10:12:48 UTC  DONE  all conditions hold
2026-12-01 10:39:50 UTC  DONE  all conditions hold
```
