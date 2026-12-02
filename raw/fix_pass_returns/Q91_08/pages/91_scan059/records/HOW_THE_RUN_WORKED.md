# How the run worked: Q91_08_91_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_08_91_059

Page: cote 91, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:07 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=35
2026-12-02 11:59:31 UTC  CROP  P01 P01_c01.jpg scan_box=327,66,676,167 size=700x203
2026-12-02 11:59:31 UTC  CROP  P03 P03_c01.jpg scan_box=350,270,695,356 size=700x174
2026-12-02 11:59:31 UTC  CROP  P04 P04_c01.jpg scan_box=895,264,1517,364 size=700x113
2026-12-02 11:59:31 UTC  CROP  P05 P05_c01.jpg scan_box=531,326,767,499 size=700x513
2026-12-02 11:59:31 UTC  CROP  P05 P05_c02.jpg scan_box=858,387,1265,504 size=700x201
2026-12-02 11:59:31 UTC  CROP  P06 P06_c01.jpg scan_box=1295,430,1390,485 size=700x405
2026-12-02 11:59:32 UTC  CROP  P08 P08_c01.jpg scan_box=1099,497,1377,582 size=700x214
2026-12-02 11:59:32 UTC  CROP  P09 P09_c01.jpg scan_box=878,619,1210,687 size=700x143
2026-12-02 11:59:32 UTC  CROP  P10 P10_c01.jpg scan_box=651,694,1189,812 size=700x154
2026-12-02 11:59:32 UTC  CROP  P11 P11_c01.jpg scan_box=1129,742,1580,841 size=700x154
2026-12-02 11:59:32 UTC  CROP  P12 P12_c01.jpg scan_box=393,857,742,942 size=700x170
2026-12-02 11:59:32 UTC  CROP  P13 P13_c01.jpg scan_box=1175,845,1376,921 size=700x265
2026-12-02 11:59:33 UTC  CROP  P15 P15_c01.jpg scan_box=396,962,784,1047 size=700x153
2026-12-02 11:59:33 UTC  CROP  P18 P18_c01.jpg scan_box=874,1121,1216,1217 size=700x196 on=G03
2026-12-02 11:59:33 UTC  CROP  P19 P19_c01.jpg scan_box=1285,1123,1488,1215 size=700x317
2026-12-02 11:59:33 UTC  CROP  P22 P22_c01.jpg scan_box=765,1455,926,1580 size=700x543
2026-12-02 11:59:33 UTC  CROP  P24 P24_c01.jpg scan_box=1221,1502,1339,1566 size=700x380
2026-12-02 11:59:33 UTC  CROP  P25 P25_c01.jpg scan_box=876,1592,1179,1703 size=700x256 on=G03
2026-12-02 11:59:34 UTC  CROP  P27 P27_c01.jpg scan_box=473,1825,742,1904 size=700x206
2026-12-02 11:59:34 UTC  CROP  P28 P28_c01.jpg scan_box=734,1825,808,1901 size=682x700
2026-12-02 11:59:34 UTC  CROP  P29 P29_c01.jpg scan_box=1004,1809,1344,1883 size=700x152
2026-12-02 11:59:34 UTC  CROP  P30 P30_c01.jpg scan_box=1367,1799,1613,1880 size=700x230
2026-12-02 11:59:34 UTC  CROP  P31 P31_c01.jpg scan_box=998,1896,1123,1972 size=700x426
2026-12-02 11:59:34 UTC  CROP  P33 P33_c01.jpg scan_box=456,1987,893,2069 size=700x131
2026-12-02 11:59:34 UTC  CROP  P34 P34_c01.jpg scan_box=941,1980,1241,2089 size=700x254
2026-12-02 11:59:35 UTC  CROP  P34 P34_c02.jpg scan_box=1244,1988,1588,2093 size=700x214
2026-12-02 11:59:35 UTC  CROP  P35 P35_c01.jpg scan_box=470,2065,924,2143 size=700x120
2026-12-02 12:02:01 UTC  READINGS  places=25 letters=50 seen_sha256=462edcf9ee73a2e990ee8c2ab56fe209aa8205efa90d40bc49a6ecd37ca6f65a
2026-12-02 12:02:57 UTC  CROP  X01 X01_c01.jpg scan_box=1062,1131,1376,1218 size=700x194 on=G03
2026-12-02 12:02:57 UTC  CROP  P28 P28_c02.jpg scan_box=471,1810,942,1903 size=700x138
2026-12-02 12:10:45 UTC  CROP  X04 X04_c01.jpg scan_box=1371,1802,1482,1870 size=700x429 on=G04
2026-12-02 12:12:20 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:13:32 UTC  APPLY  places=25 changed=25 page_sha256=040da1289419fc13c800643d72bf198c5883cabb9172c62f5d8c207c8c799293 answers_sha256=d056ee6dbd207c4c2094815fbbc9be020fef9ad6b4d59b44723fbeeb3a650598 unknown_commands=0
2026-12-02 12:13:32 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:13:49 UTC  CROP  X05 X05_c01.jpg scan_box=1358,1861,1586,1986 size=700x384 on=G04
2026-12-02 12:14:10 UTC  APPLY  places=25 changed=25 page_sha256=040da1289419fc13c800643d72bf198c5883cabb9172c62f5d8c207c8c799293 answers_sha256=d056ee6dbd207c4c2094815fbbc9be020fef9ad6b4d59b44723fbeeb3a650598 unknown_commands=0
2026-12-02 12:14:10 UTC  DONE  all conditions hold
2026-12-02 12:14:56 UTC  DONE  all conditions hold
2026-12-02 12:16:12 UTC  APPLY  places=25 changed=25 page_sha256=040da1289419fc13c800643d72bf198c5883cabb9172c62f5d8c207c8c799293 answers_sha256=bd13ce1219cedfc9772bc97d7bf1094f1770f62ffa222e1c5d7d8652905f8f52 unknown_commands=0
2026-12-02 12:16:12 UTC  DONE  all conditions hold
2026-12-02 12:16:13 UTC  DONE  all conditions hold
```
