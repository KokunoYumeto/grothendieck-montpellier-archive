# How the run worked: Q148s_05_148_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_05_148_067

Page: cote 148, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 44 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 18 |
| open | 19 |

| decided by | places |
|---|---|
| INK | 30 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 20 |
| low | 7 |
| medium | 13 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 27 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:04 UTC  PLACES  places=40 pictures=4 his=0 placed_by_map=16
2026-12-02 15:54:33 UTC  CROP  X01 X01_c01.jpg scan_box=497,323,1000,477 size=700x214 on=G01
2026-12-02 15:54:33 UTC  CROP  P03 P03_c01.jpg scan_box=1346,17,1768,160 size=700x237
2026-12-02 15:54:33 UTC  CROP  P05 P05_c01.jpg scan_box=1907,131,2125,221 size=700x289
2026-12-02 15:54:33 UTC  CROP  P06 P06_c01.jpg scan_box=1795,194,2429,514 size=700x353 on=G01
2026-12-02 15:54:33 UTC  CROP  P20 P20_c01.jpg scan_box=879,865,960,965 size=567x700
2026-12-02 15:54:34 UTC  CROP  P21 P21_c01.jpg scan_box=899,964,974,1055 size=577x700
2026-12-02 15:54:34 UTC  CROP  P22 P22_c01.jpg scan_box=863,1052,942,1122 size=700x620
2026-12-02 15:54:34 UTC  CROP  P23 P23_c01.jpg scan_box=795,1083,884,1165 size=700x645
2026-12-02 15:54:34 UTC  CROP  P24 P24_c01.jpg scan_box=1068,849,1134,944 size=486x700
2026-12-02 15:54:34 UTC  CROP  P25 P25_c01.jpg scan_box=991,966,1073,1057 size=631x700
2026-12-02 15:54:34 UTC  CROP  P26 P26_c01.jpg scan_box=998,1056,1064,1143 size=531x700
2026-12-02 15:54:35 UTC  CROP  P27 P27_c01.jpg scan_box=1054,1099,1141,1194 size=641x700
2026-12-02 15:54:35 UTC  CROP  P33 P33_c01.jpg scan_box=1512,554,1770,719 size=700x448
2026-12-02 15:55:43 UTC  CROP  P37 P37_c01.jpg scan_box=1857,525,2178,726 size=700x438 on=G02
2026-12-02 15:55:43 UTC  CROP  P38 P38_c01.jpg scan_box=1481,705,2196,908 size=700x199 on=G02
2026-12-02 15:55:43 UTC  CROP  P39 P39_c01.jpg scan_box=1490,901,2254,1048 size=700x135 on=G02
2026-12-02 15:55:43 UTC  CROP  P40 P40_c01.jpg scan_box=322,1669,543,1766 size=700x307 on=G04
2026-12-02 15:55:43 UTC  CROP  P41 P41_c01.jpg scan_box=1760,1014,1909,1120 size=700x498
2026-12-02 15:55:43 UTC  CROP  P42 P42_c01.jpg scan_box=1936,1059,2063,1158 size=700x546
2026-12-02 15:55:44 UTC  CROP  P43 P43_c01.jpg scan_box=2116,1052,2263,1161 size=700x519
2026-12-02 15:55:44 UTC  CROP  P44 P44_c01.jpg scan_box=2288,1043,2446,1167 size=700x549
2026-12-02 15:55:44 UTC  CROP  P45 P45_c01.jpg scan_box=2682,955,2849,1068 size=700x474
2026-12-02 15:55:44 UTC  CROP  P52 P52_c01.jpg scan_box=1244,1521,1687,1738 size=700x343
2026-12-02 15:55:44 UTC  CROP  P67 P67_c01.jpg scan_box=1398,2079,1524,2168 size=700x494 on=G04
2026-12-02 15:55:44 UTC  CROP  P77 P77_c01.jpg scan_box=1900,1759,2016,1838 size=700x477 on=G03
2026-12-02 15:56:53 UTC  CROP  P78 P78_c01.jpg scan_box=1637,1514,2030,1839 size=700x579
2026-12-02 15:56:53 UTC  CROP  P92 P92_c01.jpg scan_box=2286,1267,2578,1372 size=700x252
2026-12-02 15:56:53 UTC  CROP  P93 P93_c01.jpg scan_box=2567,1254,2982,1378 size=700x209
2026-12-02 15:56:53 UTC  CROP  P94 P94_c01.jpg scan_box=2124,1363,2727,1822 size=700x533
2026-12-02 15:56:54 UTC  CROP  P95 P95_c01.jpg scan_box=2006,1822,2942,1926 size=700x78
2026-12-02 15:56:54 UTC  CROP  P96 P96_c01.jpg scan_box=1991,1888,2388,2024 size=700x240
2026-12-02 15:56:54 UTC  CROP  P97 P97_c01.jpg scan_box=2336,1989,2942,2158 size=700x195
2026-12-02 15:56:54 UTC  CROP  P33 P33_c02.jpg scan_box=1677,556,1772,672 size=573x700 on=G02
2026-12-02 15:57:52 UTC  CROP  P79 P79_c01.jpg scan_box=1941,1622,2016,1704 size=640x700
2026-12-02 15:57:52 UTC  CROP  P82 P82_c01.jpg scan_box=1763,1587,1831,1651 size=700x659
2026-12-02 15:57:52 UTC  CROP  P84 P84_c01.jpg scan_box=1736,1663,1806,1719 size=700x560
2026-12-02 15:57:52 UTC  CROP  P86 P86_c01.jpg scan_box=1939,1658,2013,1703 size=700x426
2026-12-02 15:57:53 UTC  CROP  P87 P87_c01.jpg scan_box=1939,1700,2007,1760 size=700x618
2026-12-02 15:57:53 UTC  CROP  P88 P88_c01.jpg scan_box=1761,1727,1817,1791 size=612x700
2026-12-02 15:57:53 UTC  CROP  P89 P89_c01.jpg scan_box=1816,1741,1865,1802 size=562x700
2026-12-02 15:57:53 UTC  CROP  P90 P90_c01.jpg scan_box=1856,1747,1902,1813 size=488x700
2026-12-02 15:57:53 UTC  CROP  P91 P91_c01.jpg scan_box=1895,1752,1957,1822 size=620x700
2026-12-02 15:57:53 UTC  CROP  P95 P95_c02.jpg scan_box=2381,1824,2950,1918 size=700x116
2026-12-02 15:57:54 UTC  CROP  P97 P97_c02.jpg scan_box=1943,1979,2392,2150 size=700x267
2026-12-02 15:59:54 UTC  READINGS  places=40 letters=45 seen_sha256=e468970cf5f86d9aa737702dfb5d59621e1114bb3dc0fb313fafb759fec7013f
2026-12-02 16:01:53 UTC  CROP  P41 P41_c02.jpg scan_box=1631,1276,2199,1564 size=700x355 on=G03
2026-12-02 16:01:53 UTC  CROP  P97 P97_c03.jpg scan_box=2440,1931,2589,2025 size=700x442 on=G04
2026-12-02 16:03:36 UTC  CROP  P51 P51_c01.jpg scan_box=1646,1414,2109,1552 size=700x209 on=G03
2026-12-02 16:07:16 UTC  CROP  P34 P34_c01.jpg scan_box=1656,633,1747,701 size=700x523 on=G02
2026-12-02 16:27:01 UTC  APPLY  places=40 changed=27 page_sha256=50b05b5b5852ec08f46154a14f1e79a63bdbef8a8321826cad0f793fd6770e45 answers_sha256=0b11b9f30081860e19df36c7008ff2e684a336ecf9a5433c81bd4ebc7536a118 unknown_commands=0
2026-12-02 16:27:01 UTC  DONE  all conditions hold
2026-12-02 16:28:15 UTC  DONE  all conditions hold
```
