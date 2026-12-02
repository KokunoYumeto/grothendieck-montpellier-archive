# How the run worked: Q135_06_135_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_06_135_040

Page: cote 135, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |
| low | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:58:12 UTC  PLACES  places=27 pictures=8 his=0 placed_by_map=33
2026-12-02 08:59:43 UTC  CROP  P01 P01_c01.jpg scan_box=407,139,517,205 size=700x420
2026-12-02 08:59:43 UTC  CROP  P02 P02_c01.jpg scan_box=1440,588,1653,646 size=700x191
2026-12-02 08:59:44 UTC  CROP  P03 P03_c01.jpg scan_box=1258,645,1504,702 size=700x162
2026-12-02 08:59:44 UTC  CROP  P04 P04_c01.jpg scan_box=1512,644,1672,702 size=700x254
2026-12-02 08:59:44 UTC  CROP  P05 P05_c01.jpg scan_box=1168,828,1666,908 size=700x112
2026-12-02 08:59:44 UTC  CROP  P09 P09_c01.jpg scan_box=266,1084,517,1140 size=700x156
2026-12-02 08:59:44 UTC  CROP  P10 P10_c01.jpg scan_box=1031,1068,1394,1139 size=700x137
2026-12-02 08:59:44 UTC  CROP  P11 P11_c01.jpg scan_box=419,1138,580,1188 size=700x217
2026-12-02 08:59:44 UTC  CROP  P12 P12_c01.jpg scan_box=459,1297,513,1350 size=700x687
2026-12-02 08:59:45 UTC  CROP  P13 P13_c01.jpg scan_box=849,1404,912,1458 size=700x600
2026-12-02 08:59:45 UTC  CROP  P14 P14_c01.jpg scan_box=887,1462,958,1512 size=700x493
2026-12-02 08:59:45 UTC  CROP  P15 P15_c01.jpg scan_box=610,1509,682,1563 size=700x525
2026-12-02 08:59:45 UTC  CROP  P16 P16_c01.jpg scan_box=905,1513,969,1561 size=700x525
2026-12-02 08:59:45 UTC  CROP  P17 P17_c01.jpg scan_box=1181,1547,1668,1614 size=700x96
2026-12-02 08:59:45 UTC  CROP  P19 P19_c01.jpg scan_box=874,1593,1054,1659 size=700x257
2026-12-02 08:59:45 UTC  CROP  P20 P20_c01.jpg scan_box=1078,1773,1181,1827 size=700x367
2026-12-02 08:59:46 UTC  CROP  P21 P21_c01.jpg scan_box=1252,1791,1471,1883 size=700x294
2026-12-02 08:59:46 UTC  CROP  P22 P22_c01.jpg scan_box=1405,1831,1528,1884 size=700x302
2026-12-02 08:59:46 UTC  CROP  P26 P26_c01.jpg scan_box=1436,1893,1527,1994 size=631x700
2026-12-02 08:59:46 UTC  CROP  P27 P27_c01.jpg scan_box=264,1983,456,2046 size=700x230
2026-12-02 08:59:46 UTC  CROP  P28 P28_c01.jpg scan_box=1505,1984,1655,2050 size=700x308
2026-12-02 08:59:46 UTC  CROP  P29 P29_c01.jpg scan_box=1109,2036,1326,2097 size=700x197
2026-12-02 08:59:46 UTC  CROP  P30 P30_c01.jpg scan_box=268,2098,430,2150 size=700x225
2026-12-02 08:59:47 UTC  CROP  P31 P31_c01.jpg scan_box=996,2068,1343,2147 size=700x159
2026-12-02 08:59:47 UTC  CROP  P32 P32_c01.jpg scan_box=714,2204,810,2256 size=700x379
2026-12-02 08:59:47 UTC  CROP  P33 P33_c01.jpg scan_box=1525,2193,1623,2274 size=700x579
2026-12-02 08:59:47 UTC  CROP  P34 P34_c01.jpg scan_box=18,1192,270,1519 size=539x700 on=G05
2026-12-02 08:59:47 UTC  CROP  P34 P34_c02.jpg scan_box=49,1369,222,1415 size=700x186 on=G05
2026-12-02 09:01:22 UTC  READINGS  places=27 letters=54 seen_sha256=707c7d088da2181e0c167ada1b3b9ecb775fb69fae8b11361188b1330955c781
2026-12-02 09:04:09 UTC  APPLY  places=27 changed=10 page_sha256=f3fd4856ddae62623237db8d1cfd769a1f71510b60575cffa5dec91128e6f91e answers_sha256=aec10d4c1a52594abc1e3b4abc03526880a54436d5a31264636fa03c9bb77708 unknown_commands=0
2026-12-02 09:04:10 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
