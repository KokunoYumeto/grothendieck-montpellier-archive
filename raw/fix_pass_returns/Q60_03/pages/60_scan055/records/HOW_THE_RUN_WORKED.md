# How the run worked: Q60_03_60_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_03_60_055

Page: cote 60, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:38 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=13
2026-12-02 12:43:01 UTC  CROP  P01 P01_c01.jpg scan_box=176,217,369,328 size=700x403
2026-12-02 12:43:02 UTC  CROP  P03 P03_c01.jpg scan_box=471,339,659,492 size=700x570
2026-12-02 12:43:02 UTC  CROP  P04 P04_c01.jpg scan_box=517,425,875,596 size=700x334
2026-12-02 12:43:02 UTC  CROP  P05 P05_c01.jpg scan_box=1090,368,1429,477 size=700x225 on=G01
2026-12-02 12:43:02 UTC  CROP  P05 P05_c02.jpg scan_box=1353,470,1668,577 size=700x238 on=G01
2026-12-02 12:43:02 UTC  CROP  P06 P06_c01.jpg scan_box=1021,589,1299,679 size=700x227
2026-12-02 12:43:03 UTC  CROP  P07 P07_c01.jpg scan_box=141,665,474,786 size=700x254
2026-12-02 12:43:03 UTC  CROP  P08 P08_c01.jpg scan_box=114,816,641,938 size=700x162
2026-12-02 12:43:03 UTC  CROP  P09 P09_c01.jpg scan_box=637,964,802,1039 size=700x318
2026-12-02 12:43:03 UTC  CROP  P10 P10_c01.jpg scan_box=860,950,1099,1070 size=700x351 on=G03
2026-12-02 12:43:03 UTC  CROP  P11 P11_c01.jpg scan_box=1100,959,1183,1018 size=700x498
2026-12-02 12:43:03 UTC  CROP  P12 P12_c01.jpg scan_box=1328,923,1585,998 size=700x204
2026-12-02 12:43:04 UTC  CROP  P13 P13_c01.jpg scan_box=1325,1192,1600,1313 size=700x308
2026-12-02 12:43:04 UTC  CROP  P14 P14_c01.jpg scan_box=491,1606,680,1675 size=700x256
2026-12-02 12:43:04 UTC  CROP  P15 P15_c01.jpg scan_box=721,1599,1136,1675 size=700x128
2026-12-02 12:43:04 UTC  CROP  P17 P17_c01.jpg scan_box=337,1690,579,1764 size=700x214
2026-12-02 12:43:04 UTC  CROP  P18 P18_c01.jpg scan_box=1319,1816,1654,1957 size=700x295
2026-12-02 12:43:05 UTC  CROP  P18 P18_c02.jpg scan_box=318,1973,836,2057 size=700x114
2026-12-02 12:43:05 UTC  CROP  P18 P18_c03.jpg scan_box=1088,1961,1295,2111 size=700x507
2026-12-02 12:43:55 UTC  CROP  P13 P13_c02.jpg scan_box=132,1355,653,1484 size=700x173 on=page.jpg
2026-12-02 12:43:56 UTC  CROP  P18 P18_c04.jpg scan_box=660,1765,1375,1860 size=700x93 on=G06
2026-12-02 12:45:01 UTC  READINGS  places=17 letters=28 seen_sha256=ac0bd1c5d198cf1b93dde74c32ede7039e4b5fc7cde1f61f44c25839c9a7d6dc
2026-12-02 12:46:24 UTC  CROP  X01 X01_c01.jpg scan_box=159,1381,569,1461 size=700x137 on=page.jpg
2026-12-02 12:46:25 UTC  CROP  P18 P18_c05.jpg scan_box=1337,1854,1651,1970 size=700x259
2026-12-02 12:48:33 UTC  APPLY  places=17 changed=13 page_sha256=a148925fa90835099b2cd95bb3aa4403068a7cd31ccbcd4cd35bb18c07432011 answers_sha256=ad167968f189169dcaf4adbc3642c25797518fbd2eefaea1927a1a773bcfb26a unknown_commands=0
2026-12-02 12:48:34 UTC  DONE  all conditions hold
2026-12-02 12:57:44 UTC  DONE  all conditions hold
```
