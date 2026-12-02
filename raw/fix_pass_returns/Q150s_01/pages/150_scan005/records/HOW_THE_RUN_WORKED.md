# How the run worked: Q150s_01_150_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150s_01_150_005

Page: cote 150, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 16:04:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 45 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

45 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 16 |
| open | 26 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 14 |
| medium | 13 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 26 |
| changed, without a close-up | 2 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: P31 (none (G03 x0.51)), P71 (none (G04 x0.61)).

## The log

```
2026-12-02 15:55:51 UTC  PLACES  places=45 pictures=4 his=0 placed_by_map=90
2026-12-02 15:56:44 UTC  CROP  P02 P02_c01.jpg scan_box=120,125,533,183 size=700x98 on=G01
2026-12-02 15:56:44 UTC  CROP  P02 P02_c02.jpg scan_box=416,114,683,194 size=700x210 on=G01
2026-12-02 15:56:44 UTC  CROP  P03 P03_c01.jpg scan_box=317,184,776,247 size=700x96 on=G01
2026-12-02 15:56:44 UTC  CROP  P06 P06_c01.jpg scan_box=672,302,1188,369 size=700x91 on=G01
2026-12-02 15:56:45 UTC  CROP  P07 P07_c01.jpg scan_box=605,364,890,463 size=700x243 on=G01
2026-12-02 15:56:45 UTC  CROP  P08 P08_c01.jpg scan_box=355,476,588,552 size=700x228 on=G02
2026-12-02 15:56:45 UTC  CROP  P09 P09_c01.jpg scan_box=858,470,1257,547 size=700x135 on=G02
2026-12-02 15:56:45 UTC  CROP  P11 P11_c01.jpg scan_box=953,551,1036,620 size=700x582 on=G02
2026-12-02 15:56:45 UTC  CROP  P12 P12_c01.jpg scan_box=1023,549,1110,612 size=700x507 on=G02
2026-12-02 15:56:45 UTC  CROP  P13 P13_c01.jpg scan_box=149,740,718,815 size=700x92 on=G03
2026-12-02 15:56:46 UTC  CROP  P14 P14_c01.jpg scan_box=454,867,1263,987 size=700x104 on=G03
2026-12-02 15:56:46 UTC  CROP  P15 P15_c01.jpg scan_box=452,985,800,1063 size=700x157 on=G03
2026-12-02 15:56:46 UTC  CROP  P18 P18_c01.jpg scan_box=148,1124,852,1214 size=700x89 on=G04
2026-12-02 15:56:46 UTC  CROP  P20 P20_c01.jpg scan_box=499,1269,780,1325 size=700x140 on=G04
2026-12-02 15:56:46 UTC  CROP  P27 P27_c01.jpg scan_box=796,1440,982,1526 size=700x324 on=G04
2026-12-02 15:56:46 UTC  CROP  P28 P28_c01.jpg scan_box=320,1512,583,1581 size=700x184 on=G04
2026-12-02 15:56:47 UTC  CROP  P30 P30_c01.jpg scan_box=667,1502,832,1578 size=700x322 on=G04
2026-12-02 15:56:47 UTC  CROP  P34 P34_c01.jpg scan_box=1312,41,1820,203 size=700x223 on=G01
2026-12-02 15:56:47 UTC  CROP  P34 P34_c02.jpg scan_box=1382,198,1841,319 size=700x185 on=G02
2026-12-02 15:56:47 UTC  CROP  P37 P37_c01.jpg scan_box=1747,407,2259,456 size=700x67 on=G02
2026-12-02 15:56:47 UTC  CROP  P39 P39_c01.jpg scan_box=2267,408,2494,471 size=700x194 on=G02
2026-12-02 15:57:39 UTC  CROP  P14 P14_c02.jpg scan_box=142,983,404,1052 size=700x184 on=G03
2026-12-02 15:57:39 UTC  CROP  P18 P18_c02.jpg scan_box=809,1123,1262,1221 size=700x151 on=G04
2026-12-02 15:57:39 UTC  CROP  P29 P29_c01.jpg scan_box=656,1511,778,1558 size=700x270 on=G04
2026-12-02 15:57:40 UTC  CROP  P30 P30_c02.jpg scan_box=624,1539,927,1624 size=700x196 on=G03
2026-12-02 15:57:40 UTC  CROP  P37 P37_c02.jpg scan_box=2137,350,2448,407 size=700x128 on=G02
2026-12-02 15:57:40 UTC  CROP  P45 P45_c01.jpg scan_box=1717,581,1835,656 size=700x445 on=G02
2026-12-02 15:57:40 UTC  CROP  P46 P46_c01.jpg scan_box=1805,577,2325,688 size=700x149 on=G02
2026-12-02 15:57:40 UTC  CROP  P49 P49_c01.jpg scan_box=2136,687,2207,751 size=700x631 on=G02
2026-12-02 15:57:41 UTC  CROP  P53 P53_c01.jpg scan_box=1944,740,2253,819 size=700x179 on=G03
2026-12-02 15:57:41 UTC  CROP  P54 P54_c01.jpg scan_box=1381,805,1716,887 size=700x171 on=G03
2026-12-02 15:57:41 UTC  CROP  P55 P55_c01.jpg scan_box=2365,809,2518,887 size=700x357 on=G03
2026-12-02 15:57:41 UTC  CROP  P56 P56_c01.jpg scan_box=1311,883,1731,975 size=700x153 on=G03
2026-12-02 15:57:41 UTC  CROP  P62 P62_c01.jpg scan_box=1641,1128,1894,1195 size=700x185 on=G04
2026-12-02 15:57:41 UTC  CROP  P65 P65_c01.jpg scan_box=2017,1170,2128,1245 size=700x473 on=G04
2026-12-02 15:57:42 UTC  CROP  P68 P68_c01.jpg scan_box=1400,1219,1557,1283 size=700x285 on=G04
2026-12-02 15:57:42 UTC  CROP  P72 P72_c01.jpg scan_box=1415,1268,2044,1348 size=700x89 on=G04
2026-12-02 15:57:42 UTC  CROP  P73 P73_c01.jpg scan_box=2123,1269,2339,1333 size=700x207 on=G04
2026-12-02 15:57:42 UTC  CROP  P74 P74_c01.jpg scan_box=1734,1331,1852,1399 size=700x403 on=G04
2026-12-02 15:57:42 UTC  CROP  P77 P77_c01.jpg scan_box=1732,1419,1977,1496 size=700x220 on=G04
2026-12-02 15:57:42 UTC  CROP  P80 P80_c01.jpg scan_box=2369,1408,2513,1465 size=700x277 on=G04
2026-12-02 15:57:43 UTC  CROP  P82 P82_c01.jpg scan_box=1382,1493,2052,1575 size=700x86 on=G04
2026-12-02 15:57:43 UTC  CROP  P87 P87_c01.jpg scan_box=1941,1714,2169,1780 size=700x203 on=G04
2026-12-02 15:59:36 UTC  READINGS  places=45 letters=49 seen_sha256=f03cafc06a81f99e9f9f21c40bdb838f723183caaf49804427035ee3f9303b1b
2026-12-02 16:00:13 UTC  CROP  P35 P35_c01.jpg scan_box=2368,281,2512,351 size=700x340 on=G02
2026-12-02 16:00:13 UTC  CROP  P41 P41_c01.jpg scan_box=1623,471,1811,536 size=700x242 on=G02
2026-12-02 16:00:14 UTC  CROP  P42 P42_c01.jpg scan_box=2292,463,2513,522 size=700x187 on=G02
2026-12-02 16:00:14 UTC  CROP  P56 P56_c02.jpg scan_box=1666,877,2089,981 size=700x172 on=G03
2026-12-02 16:00:14 UTC  CROP  P74 P74_c02.jpg scan_box=1594,1333,1759,1389 size=700x238 on=G04
2026-12-02 16:00:14 UTC  CROP  P92 P92_c01.jpg scan_box=120,1832,279,1894 size=700x273 on=G04
2026-12-02 16:03:53 UTC  APPLY  places=45 changed=29 page_sha256=5aec3eb9305c8307789dc69e021a0034830599b52db39609e87e2b4f07fcb205 answers_sha256=f655ac9e7afe10a44ae004675382bf385b1b969a53acd75940d6b257795ada0e unknown_commands=0
2026-12-02 16:03:53 UTC  DONE-NOT-YET  1 missing
2026-12-02 16:04:13 UTC  CROP  P94 P94_c01.jpg scan_box=4,1824,127,1899 size=700x427 on=page.jpg
2026-12-02 16:04:42 UTC  APPLY  places=45 changed=28 page_sha256=4a6a5e476e68039c513030045849097aaa999638b4b315f595dbb27f697f84d5 answers_sha256=53d5a414d100821a8fc8fe9ba48320ce70f12b410f4c260f4d3295d505ad5b64 unknown_commands=0
2026-12-02 16:04:42 UTC  DONE  all conditions hold
```
