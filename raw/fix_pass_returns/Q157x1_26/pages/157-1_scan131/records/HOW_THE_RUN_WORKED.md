# How the run worked: Q157x1_26_157-1_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_26_157-1_131

Page: cote 157-1, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 56 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 55 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

56 places listed.

| by choice | places |
|---|---|
| mine | 23 |
| open | 33 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SKELETON | 23 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 14 |
| low | 25 |
| medium | 17 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 49 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:01:31 UTC  PLACES  places=56 pictures=6 his=0 placed_by_map=96
2026-12-03 15:03:52 UTC  CROP  P27 P27_c01.jpg scan_box=1024,2076,1143,2128 size=700x306 on=G05
2026-12-03 15:03:52 UTC  CROP  P28 P28_c01.jpg scan_box=933,2039,1034,2084 size=700x312 on=G05
2026-12-03 15:03:52 UTC  CROP  P29 P29_c01.jpg scan_box=873,2029,916,2089 size=502x700 on=G05
2026-12-03 15:03:53 UTC  CROP  P30 P30_c01.jpg scan_box=985,2008,1108,2034 size=700x148 on=G05
2026-12-03 15:03:53 UTC  CROP  P31 P31_c01.jpg scan_box=884,1997,982,2034 size=700x264 on=G05
2026-12-03 15:03:53 UTC  CROP  P32 P32_c01.jpg scan_box=1225,1954,1493,1999 size=700x118 on=G04
2026-12-03 15:03:53 UTC  CROP  P34 P34_c01.jpg scan_box=892,1932,1096,1974 size=700x144 on=G04
2026-12-03 15:03:53 UTC  CROP  P36 P36_c01.jpg scan_box=1143,1886,1359,1932 size=700x149 on=G04
2026-12-03 15:03:53 UTC  CROP  P37 P37_c01.jpg scan_box=1006,1890,1119,1936 size=700x285 on=G04
2026-12-03 15:03:54 UTC  CROP  P38 P38_c01.jpg scan_box=926,1902,1000,1941 size=700x369 on=G04
2026-12-03 15:03:54 UTC  CROP  P39 P39_c01.jpg scan_box=958,1859,1166,1911 size=700x175 on=G04
2026-12-03 15:05:03 UTC  CROP  P40 P40_c01.jpg scan_box=1402,1852,1480,1895 size=700x386 on=G04
2026-12-03 15:05:04 UTC  CROP  P42 P42_c01.jpg scan_box=972,1843,1034,1883 size=700x452 on=G04
2026-12-03 15:05:04 UTC  CROP  P43 P43_c01.jpg scan_box=857,1837,957,1899 size=700x434 on=G04
2026-12-03 15:05:04 UTC  CROP  P44 P44_c01.jpg scan_box=1361,1815,1476,1855 size=700x243 on=G04
2026-12-03 15:05:04 UTC  CROP  P45 P45_c01.jpg scan_box=1020,1811,1321,1856 size=700x105 on=G04
2026-12-03 15:05:04 UTC  CROP  P47 P47_c01.jpg scan_box=861,1804,1016,1849 size=700x203 on=G04
2026-12-03 15:05:05 UTC  CROP  P48 P48_c01.jpg scan_box=1396,1782,1472,1821 size=700x359 on=G04
2026-12-03 15:05:05 UTC  CROP  P49 P49_c01.jpg scan_box=1205,1782,1390,1829 size=700x178 on=G04
2026-12-03 15:05:05 UTC  CROP  P50 P50_c01.jpg scan_box=1045,1779,1134,1825 size=700x362 on=G04
2026-12-03 15:05:05 UTC  CROP  P51 P51_c01.jpg scan_box=938,1776,1040,1817 size=700x281 on=G04
2026-12-03 15:05:05 UTC  CROP  P54 P54_c01.jpg scan_box=931,1747,1092,1798 size=700x222 on=G04
2026-12-03 15:05:05 UTC  CROP  P55 P55_c01.jpg scan_box=1277,1701,1510,1746 size=700x135 on=G04
2026-12-03 15:05:06 UTC  CROP  P56 P56_c01.jpg scan_box=1001,1700,1075,1746 size=700x435 on=G04
2026-12-03 15:05:06 UTC  CROP  P57 P57_c01.jpg scan_box=857,1683,999,1748 size=700x320 on=G04
2026-12-03 15:06:39 UTC  CROP  P59 P59_c01.jpg scan_box=146,2081,295,2140 size=700x277 on=G05
2026-12-03 15:06:39 UTC  CROP  P60 P60_c01.jpg scan_box=563,2061,668,2098 size=700x247 on=G05
2026-12-03 15:06:39 UTC  CROP  P62 P62_c01.jpg scan_box=112,2015,295,2074 size=700x226 on=G05
2026-12-03 15:06:39 UTC  CROP  P64 P64_c01.jpg scan_box=128,1979,270,2032 size=700x261 on=G05
2026-12-03 15:06:39 UTC  CROP  P66 P66_c01.jpg scan_box=507,1960,711,2009 size=700x168 on=G05
2026-12-03 15:06:40 UTC  CROP  P67 P67_c01.jpg scan_box=59,1836,303,1997 size=700x462 on=page.jpg
2026-12-03 15:06:40 UTC  CROP  P68 P68_c01.jpg scan_box=609,1838,729,1872 size=700x198 on=G04
2026-12-03 15:06:40 UTC  CROP  P69 P69_c01.jpg scan_box=144,1842,256,1874 size=700x200 on=G04
2026-12-03 15:06:40 UTC  CROP  P70 P70_c01.jpg scan_box=614,1816,731,1845 size=700x174 on=G04
2026-12-03 15:06:40 UTC  CROP  P72 P72_c01.jpg scan_box=133,1802,258,1843 size=700x230 on=G04
2026-12-03 15:06:41 UTC  CROP  P75 P75_c01.jpg scan_box=126,1752,315,1808 size=700x207 on=G04
2026-12-03 15:06:41 UTC  CROP  P76 P76_c01.jpg scan_box=507,1729,736,1774 size=700x138 on=G04
2026-12-03 15:06:41 UTC  CROP  P77 P77_c01.jpg scan_box=140,1707,257,1753 size=700x275 on=G04
2026-12-03 15:06:41 UTC  CROP  P78 P78_c01.jpg scan_box=574,1700,708,1742 size=700x219 on=G04
2026-12-03 15:06:41 UTC  CROP  P80 P80_c01.jpg scan_box=558,1656,753,1704 size=700x172 on=G04
2026-12-03 15:06:41 UTC  CROP  P81 P81_c01.jpg scan_box=59,1597,327,1721 size=700x324 on=page.jpg
2026-12-03 15:06:41 UTC  CROP  P82 P82_c01.jpg scan_box=634,1623,709,1674 size=700x476 on=G04
2026-12-03 15:08:15 UTC  CROP  P83 P83_c01.jpg scan_box=525,1564,771,1634 size=700x199 on=G04
2026-12-03 15:08:15 UTC  CROP  P84 P84_c01.jpg scan_box=470,1479,691,1538 size=700x187 on=G03
2026-12-03 15:08:15 UTC  CROP  P85 P85_c01.jpg scan_box=131,1413,295,1557 size=700x615 on=page.jpg
2026-12-03 15:08:15 UTC  CROP  P87 P87_c01.jpg scan_box=488,1384,674,1425 size=700x154 on=G02
2026-12-03 15:08:15 UTC  CROP  P88 P88_c01.jpg scan_box=217,1355,362,1414 size=700x285 on=G02
2026-12-03 15:08:16 UTC  CROP  P89 P89_c01.jpg scan_box=477,1358,594,1399 size=700x245 on=G02
2026-12-03 15:08:16 UTC  CROP  P90 P90_c01.jpg scan_box=614,1335,715,1371 size=700x250 on=G02
2026-12-03 15:08:16 UTC  CROP  P91 P91_c01.jpg scan_box=241,1323,355,1368 size=700x276 on=G02
2026-12-03 15:08:16 UTC  CROP  P92 P92_c01.jpg scan_box=632,1269,758,1319 size=700x278 on=G02
2026-12-03 15:08:16 UTC  CROP  P93 P93_c01.jpg scan_box=219,1272,367,1323 size=700x241 on=G02
2026-12-03 15:08:16 UTC  CROP  P94 P94_c01.jpg scan_box=222,1234,785,1284 size=700x62 on=G02
2026-12-03 15:08:17 UTC  CROP  P95 P95_c01.jpg scan_box=638,1192,741,1247 size=700x374 on=G02
2026-12-03 15:08:17 UTC  CROP  P96 P96_c01.jpg scan_box=276,1200,432,1243 size=700x193 on=G02
2026-12-03 15:08:58 UTC  READINGS  places=56 letters=56 seen_sha256=6af08b12ce41f9d74def8e8feb2c5968535491ed990dde8640e5352311c1b979
2026-12-03 15:09:58 UTC  CROP  P08 P08_c01.jpg scan_box=911,975,964,1061 size=431x700 on=G01
2026-12-03 15:09:59 UTC  CROP  P38 P38_c02.jpg scan_box=858,1903,955,1943 size=700x289 on=G04
2026-12-03 15:09:59 UTC  CROP  X01 X01_c01.jpg scan_box=1199,1849,1254,1888 size=700x496 on=G04
2026-12-03 15:13:27 UTC  APPLY  places=56 changed=49 page_sha256=65b24ebbc3bb4bd359347bcf60ffb1184c6b3db1a0c9452ed6a927d04d0f904c answers_sha256=50e1a789055b4e490957907ecd6c85223c9962b7048e274643615e4709ecfa19 unknown_commands=0
2026-12-03 15:13:27 UTC  DONE  all conditions hold
2026-12-03 15:20:46 UTC  DONE  all conditions hold
```
