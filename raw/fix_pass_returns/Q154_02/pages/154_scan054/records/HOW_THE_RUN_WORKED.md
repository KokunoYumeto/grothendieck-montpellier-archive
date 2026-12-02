# How the run worked: Q154_02_154_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_02_154_054

Page: cote 154, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 46 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

46 places listed.

| by choice | places |
|---|---|
| a letter | 33 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 35 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 29 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:09 UTC  PLACES  places=46 pictures=5 his=0 placed_by_map=41
2026-12-02 08:50:46 UTC  CROP  P01 P01_c01.jpg scan_box=132,39,322,143 size=700x383
2026-12-02 08:50:46 UTC  CROP  P03 P03_c01.jpg scan_box=457,217,682,313 size=700x299
2026-12-02 08:50:46 UTC  CROP  P04 P04_c01.jpg scan_box=124,310,382,391 size=700x220
2026-12-02 08:50:46 UTC  CROP  P05 P05_c01.jpg scan_box=418,315,612,398 size=700x299
2026-12-02 08:50:46 UTC  CROP  P06 P06_c01.jpg scan_box=527,557,822,665 size=700x256 on=G03
2026-12-02 08:50:47 UTC  CROP  P07 P07_c01.jpg scan_box=265,908,569,1020 size=700x258 on=G04
2026-12-02 08:50:47 UTC  CROP  P08 P08_c01.jpg scan_box=1341,834,1587,957 size=700x350 on=G03
2026-12-02 08:50:47 UTC  CROP  P09 P09_c01.jpg scan_box=793,972,1036,1084 size=700x323 on=G04
2026-12-02 08:50:47 UTC  CROP  P12 P12_c01.jpg scan_box=809,1240,936,1331 size=700x502
2026-12-02 08:50:47 UTC  CROP  P20 P20_c01.jpg scan_box=237,1743,492,1838 size=700x261 on=G05
2026-12-02 08:50:47 UTC  CROP  P21 P21_c01.jpg scan_box=196,1826,841,1926 size=700x109 on=G05
2026-12-02 08:50:48 UTC  CROP  P23 P23_c01.jpg scan_box=1158,1745,1675,1873 size=700x173 on=G05
2026-12-02 08:50:48 UTC  CROP  P24 P24_c01.jpg scan_box=240,1881,866,1997 size=700x130 on=G05
2026-12-02 08:50:48 UTC  CROP  P27 P27_c01.jpg scan_box=1364,1919,1674,2007 size=700x199 on=G05
2026-12-02 08:50:48 UTC  CROP  P31 P31_c01.jpg scan_box=2226,175,2361,246 size=700x368 on=G01
2026-12-02 08:50:48 UTC  CROP  P32 P32_c01.jpg scan_box=2440,215,2569,303 size=700x478 on=G01
2026-12-02 08:50:48 UTC  CROP  P33 P33_c01.jpg scan_box=1714,352,1893,445 size=700x364 on=G02
2026-12-02 08:50:49 UTC  CROP  P34 P34_c01.jpg scan_box=2488,298,2890,388 size=700x157 on=G01
2026-12-02 08:50:49 UTC  CROP  P35 P35_c01.jpg scan_box=1712,456,1900,549 size=700x346 on=G02
2026-12-02 08:50:49 UTC  CROP  P37 P37_c01.jpg scan_box=2183,565,2553,661 size=700x182 on=G03
2026-12-02 08:50:49 UTC  CROP  P38 P38_c01.jpg scan_box=1790,644,2061,772 size=700x331 on=G03
2026-12-02 08:50:49 UTC  CROP  P41 P41_c01.jpg scan_box=2054,958,2430,1181 size=700x415 on=G04
2026-12-02 08:52:30 UTC  CROP  P06 P06_c02.jpg scan_box=165,729,553,845 size=700x209 on=G03
2026-12-02 08:52:30 UTC  CROP  P14 P14_c01.jpg scan_box=1238,1315,1735,1413 size=700x138 on=G04
2026-12-02 08:52:30 UTC  CROP  P15 P15_c01.jpg scan_box=1250,1399,1748,1500 size=700x142 on=G04
2026-12-02 08:52:30 UTC  CROP  P25 P25_c01.jpg scan_box=1190,1866,1376,1939 size=700x275 on=G05
2026-12-02 08:52:31 UTC  CROP  P39 P39_c01.jpg scan_box=2462,633,2911,754 size=700x189 on=G03
2026-12-02 08:52:31 UTC  CROP  P42 P42_c01.jpg scan_box=2296,1369,2434,1508 size=695x700 on=G04
2026-12-02 08:52:31 UTC  CROP  P43 P43_c01.jpg scan_box=2413,1421,2563,1556 size=700x630 on=G04
2026-12-02 08:52:31 UTC  CROP  P44 P44_c01.jpg scan_box=2532,1401,2692,1536 size=700x591 on=G04
2026-12-02 08:52:31 UTC  CROP  P45 P45_c01.jpg scan_box=2642,1361,2845,1559 size=700x683 on=page.jpg
2026-12-02 08:52:31 UTC  CROP  P46 P46_c01.jpg scan_box=2445,1290,2632,1415 size=700x468 on=G04
2026-12-02 08:52:32 UTC  CROP  P47 P47_c01.jpg scan_box=1996,1528,2266,1618 size=700x233
2026-12-02 08:52:32 UTC  CROP  P50 P50_c01.jpg scan_box=1858,1629,1991,1752 size=700x647
2026-12-02 08:52:32 UTC  CROP  P51 P51_c01.jpg scan_box=1989,1689,2091,1805 size=616x700
2026-12-02 08:52:32 UTC  CROP  P52 P52_c01.jpg scan_box=2189,1690,2287,1795 size=653x700
2026-12-02 08:52:32 UTC  CROP  P53 P53_c01.jpg scan_box=2302,1616,2425,1750 size=643x700
2026-12-02 08:52:33 UTC  CROP  P54 P54_c01.jpg scan_box=1888,1911,2004,2022 size=700x670
2026-12-02 08:52:33 UTC  CROP  P55 P55_c01.jpg scan_box=2006,1987,2115,2095 size=700x694
2026-12-02 08:52:33 UTC  CROP  P56 P56_c01.jpg scan_box=2203,1975,2324,2101 size=672x700
2026-12-02 08:52:33 UTC  CROP  P57 P57_c01.jpg scan_box=2332,1907,2435,2022 size=627x700
2026-12-02 08:52:33 UTC  CROP  P58 P58_c01.jpg scan_box=2080,1831,2324,2000 size=700x485
2026-12-02 08:53:47 UTC  CROP  P23 P23_c02.jpg scan_box=1508,1748,1659,1863 size=700x533 on=G05
2026-12-02 08:53:47 UTC  CROP  P48 P48_c01.jpg scan_box=2148,1612,2249,1694 size=700x568
2026-12-02 08:53:47 UTC  CROP  P49 P49_c01.jpg scan_box=2146,1612,2248,1699 size=700x597
2026-12-02 08:53:48 UTC  CROP  P57 P57_c02.jpg scan_box=2346,1932,2487,2063 size=700x650 on=page.jpg
2026-12-02 08:55:02 UTC  READINGS  places=46 letters=90 seen_sha256=01696b02a346e1f5deeb8c1e08b1c113d092628a66bbbd2656aff0b197ccfc96
2026-12-02 08:57:30 UTC  CROP  P23 P23_c03.jpg scan_box=717,1718,932,1827 size=700x355 on=G05
2026-12-02 08:57:30 UTC  CROP  P06 P06_c03.jpg scan_box=1152,382,1472,489 size=700x234 on=G02
2026-12-02 08:57:31 UTC  CROP  P28 P28_c01.jpg scan_box=742,2050,881,2146 size=700x483 on=G05
2026-12-02 08:57:31 UTC  CROP  X01 X01_c01.jpg scan_box=1009,854,1587,973 size=700x144 on=G03
2026-12-02 08:57:31 UTC  CROP  X02 X02_c01.jpg scan_box=1085,992,1526,1090 size=700x156 on=G04
2026-12-02 08:57:31 UTC  CROP  X03 X03_c01.jpg scan_box=1079,1049,1502,1143 size=700x156 on=G04
2026-12-02 09:03:09 UTC  APPLY  places=46 changed=18 page_sha256=01af661aed6b95abd6197557a3ca32e16892e62b9349b8b5eb307a64cf3a12de answers_sha256=b3af4cd8c96106fbb4abde0b29df5f9864d210993bd93da9f6cbaee4fbe10ec4 unknown_commands=0
2026-12-02 09:03:10 UTC  DONE  all conditions hold
2026-12-02 09:12:49 UTC  DONE  all conditions hold
```
