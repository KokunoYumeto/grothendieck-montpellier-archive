# How the run worked: Q80_09_80_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_09_80_052

Page: cote 80, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:14 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=25
2026-12-02 11:43:19 UTC  CROP  P02 P02_c01.jpg scan_box=1019,52,1133,171 size=671x700
2026-12-02 11:43:19 UTC  CROP  P03 P03_c01.jpg scan_box=270,276,414,389 size=700x549
2026-12-02 11:43:19 UTC  CROP  P06 P06_c01.jpg scan_box=203,700,339,851 size=630x700 on=page.jpg
2026-12-02 11:43:19 UTC  CROP  P08 P08_c01.jpg scan_box=1237,1373,1377,1431 size=700x290
2026-12-02 11:43:20 UTC  CROP  P09 P09_c01.jpg scan_box=704,1437,796,1531 size=685x700
2026-12-02 11:43:20 UTC  CROP  P18 P18_c01.jpg scan_box=492,1358,581,1448 size=692x700
2026-12-02 11:43:20 UTC  CROP  P19 P19_c01.jpg scan_box=143,1432,251,1520 size=700x570 on=page.jpg
2026-12-02 11:43:20 UTC  CROP  P20 P20_c01.jpg scan_box=407,1698,487,1772 size=700x648
2026-12-02 11:43:20 UTC  CROP  P21 P21_c01.jpg scan_box=380,1517,434,1568 size=700x661
2026-12-02 11:43:21 UTC  CROP  P22 P22_c01.jpg scan_box=293,1537,354,1586 size=700x562
2026-12-02 11:43:21 UTC  CROP  P23 P23_c01.jpg scan_box=333,1466,393,1522 size=700x653
2026-12-02 11:43:21 UTC  CROP  P25 P25_c01.jpg scan_box=663,1811,983,1889 size=700x171
2026-12-02 11:43:21 UTC  CROP  P26 P26_c01.jpg scan_box=1168,1772,1279,1875 size=700x650 on=G05
2026-12-02 11:43:22 UTC  CROP  P27 P27_c01.jpg scan_box=1326,1773,1449,1887 size=700x649
2026-12-02 11:43:22 UTC  CROP  P28 P28_c01.jpg scan_box=378,1923,568,2003 size=700x295
2026-12-02 11:43:22 UTC  CROP  P29 P29_c01.jpg scan_box=719,1904,781,1990 size=505x700
2026-12-02 11:43:22 UTC  CROP  P30 P30_c01.jpg scan_box=1143,1967,1438,2043 size=700x180
2026-12-02 11:43:23 UTC  CROP  P32 P32_c01.jpg scan_box=1160,2024,1307,2093 size=700x329
2026-12-02 11:43:23 UTC  CROP  P33 P33_c01.jpg scan_box=52,438,338,677 size=700x585
2026-12-02 11:44:07 UTC  CROP  P32 P32_c02.jpg scan_box=1325,2014,1641,2110 size=700x213
2026-12-02 11:44:08 UTC  CROP  P33 P33_c02.jpg scan_box=12,511,239,902 size=406x700
2026-12-02 11:44:50 UTC  READINGS  places=19 letters=38 seen_sha256=3d00b0bd64da28df570633e00d189f00786d46c59535fa5e788708c1af6c5ae7
2026-12-02 11:46:10 UTC  CROP  P33 P33_c03.jpg scan_box=176,378,435,634 size=700x692
2026-12-02 11:48:25 UTC  APPLY  places=19 changed=5 page_sha256=2030b36b4f7dd1c808ac45807f58d9159caf2f1881ec176e7fa5ad14c5ab2098 answers_sha256=863f25f5390bdb52bd371bd0d01f4129290be2025ee963935aa5ea681d94c867 unknown_commands=0
2026-12-02 11:48:25 UTC  DONE  all conditions hold
2026-12-02 12:12:56 UTC  DONE  all conditions hold
```
