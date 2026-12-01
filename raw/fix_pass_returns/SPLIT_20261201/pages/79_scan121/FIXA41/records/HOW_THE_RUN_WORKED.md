# How the run worked: FIXA41_79_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_121

Page: cote 79, scan 121. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:36:07 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=18
2026-12-01 15:36:36 UTC  CROP  P01 P01_c01.jpg scan_box=449,148,537,226 size=700x620 on=G01
2026-12-01 15:36:36 UTC  CROP  P02 P02_c01.jpg scan_box=1203,135,1302,215 size=700x566 on=G01
2026-12-01 15:36:36 UTC  CROP  P04 P04_c01.jpg scan_box=1496,225,1591,309 size=700x619 on=G01
2026-12-01 15:36:36 UTC  CROP  P08 P08_c01.jpg scan_box=295,742,541,866 size=700x353 on=G02
2026-12-01 15:36:36 UTC  CROP  P08 P08_c02.jpg scan_box=536,745,835,855 size=700x258 on=G02
2026-12-01 15:36:36 UTC  CROP  P09 P09_c01.jpg scan_box=700,835,802,951 size=616x700 on=G02
2026-12-01 15:36:37 UTC  CROP  P10 P10_c01.jpg scan_box=290,983,398,1112 size=586x700 on=G02
2026-12-01 15:36:37 UTC  CROP  P11 P11_c01.jpg scan_box=964,912,1166,1009 size=700x336 on=G02
2026-12-01 15:36:37 UTC  CROP  P11 P11_c02.jpg scan_box=1152,886,1355,997 size=700x383 on=G02
2026-12-01 15:36:37 UTC  CROP  P12 P12_c01.jpg scan_box=1371,858,1606,985 size=700x378 on=G02
2026-12-01 15:36:37 UTC  CROP  P14 P14_c01.jpg scan_box=1067,1010,1242,1117 size=700x428 on=G02
2026-12-01 15:36:37 UTC  CROP  P15 P15_c01.jpg scan_box=809,1274,949,1383 size=700x545 on=G03
2026-12-01 15:36:37 UTC  CROP  P16 P16_c01.jpg scan_box=935,1234,1160,1316 size=700x255 on=G03
2026-12-01 15:36:37 UTC  CROP  P16 P16_c02.jpg scan_box=1012,1250,1421,1352 size=700x175 on=G03
2026-12-01 15:36:37 UTC  CROP  P18 P18_c01.jpg scan_box=987,1454,1215,1567 size=700x347 on=G03
2026-12-01 15:36:37 UTC  CROP  P19 P19_c01.jpg scan_box=1256,1427,1502,1556 size=700x367 on=G03
2026-12-01 15:37:02 UTC  CROP  P21 P21_c01.jpg scan_box=848,1744,1254,1890 size=700x252 on=G04
2026-12-01 15:37:02 UTC  CROP  P21 P21_c02.jpg scan_box=1250,1709,1659,1849 size=700x240 on=G04
2026-12-01 15:37:02 UTC  CROP  P22 P22_c01.jpg scan_box=1069,1802,1264,1900 size=700x352 on=G04
2026-12-01 15:37:02 UTC  CROP  P22 P22_c02.jpg scan_box=1080,1797,1157,1895 size=550x700 on=G04
2026-12-01 15:37:02 UTC  CROP  P22 P22_c03.jpg scan_box=1170,1798,1249,1889 size=608x700 on=G04
2026-12-01 15:37:02 UTC  CROP  P23 P23_c01.jpg scan_box=858,1909,1291,2031 size=700x197 on=G04
2026-12-01 15:37:02 UTC  CROP  P23 P23_c02.jpg scan_box=1278,1869,1501,2007 size=700x433 on=G04
2026-12-01 15:37:02 UTC  CROP  P25 P25_c01.jpg scan_box=1138,2003,1457,2121 size=700x259 on=G04
2026-12-01 15:37:02 UTC  CROP  P26 P26_c01.jpg scan_box=837,2139,1195,2243 size=700x203 on=G04
2026-12-01 15:37:02 UTC  CROP  P09 P09_c02.jpg scan_box=692,837,798,951 size=651x700 on=G02
2026-12-01 15:37:02 UTC  CROP  P11 P11_c03.jpg scan_box=805,904,1358,1025 size=700x153 on=G02
2026-12-01 15:37:03 UTC  CROP  P19 P19_c02.jpg scan_box=1363,1446,1444,1540 size=603x700 on=G03
2026-12-01 15:37:29 UTC  READINGS  places=18 letters=26 seen_sha256=b48a9f5916bf2f413ceca818e3943d1245e89ef9f86182816efd3fddc04bdd15
2026-12-01 15:38:01 UTC  CROP  P09 P09_c03.jpg scan_box=432,647,665,775 size=700x385 on=G02
2026-12-01 15:38:01 UTC  CROP  P11 P11_c04.jpg scan_box=1016,913,1088,1012 size=509x700 on=G02
2026-12-01 15:38:01 UTC  CROP  P12 P12_c02.jpg scan_box=17,1065,548,1272 size=700x273 on=G02
2026-12-01 15:38:01 UTC  CROP  P12 P12_c03.jpg scan_box=1523,864,1603,983 size=471x700 on=G02
2026-12-01 15:38:01 UTC  CROP  P14 P14_c02.jpg scan_box=861,1010,1174,1136 size=700x282 on=G02
2026-12-01 15:38:01 UTC  CROP  P21 P21_c03.jpg scan_box=1400,1694,1658,1819 size=700x339 on=G04
2026-12-01 15:39:03 UTC  APPLY  places=18 changed=7 page_sha256=b540a32c6a1aacc297d66cbe82f3c7389a9394ac405cd8d9e303f3c6a834f3b2 answers_sha256=f0d21fd48ebce38050dc93d6017ca2f7a19a1942b003ad9bf28d810b1a9500da unknown_commands=0
2026-12-01 15:39:14 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
```
