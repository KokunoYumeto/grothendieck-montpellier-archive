# How the run worked: Q134x2_11_134-2_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_11_134-2_037

Page: cote 134-2, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:19 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=19
2026-12-02 12:32:37 UTC  CROP  P01 P01_c01.jpg scan_box=220,95,391,184 size=700x364
2026-12-02 12:32:38 UTC  CROP  P02 P02_c01.jpg scan_box=1202,125,1300,189 size=700x457
2026-12-02 12:32:38 UTC  CROP  P03 P03_c01.jpg scan_box=673,178,736,253 size=588x700
2026-12-02 12:32:38 UTC  CROP  P04 P04_c01.jpg scan_box=771,177,838,251 size=634x700
2026-12-02 12:32:38 UTC  CROP  P05 P05_c01.jpg scan_box=464,422,641,471 size=700x194
2026-12-02 12:32:38 UTC  CROP  P06 P06_c01.jpg scan_box=793,589,1144,677 size=700x175
2026-12-02 12:32:38 UTC  CROP  P08 P08_c01.jpg scan_box=1122,1238,1286,1311 size=700x312
2026-12-02 12:32:39 UTC  CROP  P09 P09_c01.jpg scan_box=317,1780,462,1839 size=700x285
2026-12-02 12:32:39 UTC  CROP  P10 P10_c01.jpg scan_box=961,1840,1029,1903 size=700x649
2026-12-02 12:32:39 UTC  CROP  P11 P11_c01.jpg scan_box=1467,1843,1527,1889 size=700x537
2026-12-02 12:32:39 UTC  CROP  P12 P12_c01.jpg scan_box=749,1892,812,1954 size=700x689
2026-12-02 12:32:39 UTC  CROP  P13 P13_c01.jpg scan_box=1386,1868,1646,1928 size=700x162
2026-12-02 12:32:40 UTC  CROP  P14 P14_c01.jpg scan_box=1557,1898,1668,1966 size=700x429
2026-12-02 12:32:40 UTC  CROP  P15 P15_c01.jpg scan_box=1396,1943,1465,2010 size=700x680
2026-12-02 12:32:40 UTC  CROP  P16 P16_c01.jpg scan_box=1255,1999,1417,2062 size=700x272
2026-12-02 12:32:40 UTC  CROP  P17 P17_c01.jpg scan_box=240,2102,376,2169 size=700x345
2026-12-02 12:32:40 UTC  CROP  P18 P18_c01.jpg scan_box=797,2104,872,2167 size=700x588
2026-12-02 12:32:41 UTC  CROP  P19 P19_c01.jpg scan_box=731,2157,857,2206 size=700x272
2026-12-02 12:32:41 UTC  CROP  P21 P21_c01.jpg scan_box=23,183,331,567 size=561x700 on=page.jpg
2026-12-02 12:32:41 UTC  CROP  P22 P22_c01.jpg scan_box=19,1812,232,2032 size=678x700 on=page.jpg
2026-12-02 12:34:34 UTC  READINGS  places=21 letters=40 seen_sha256=062b0304f6fd70c169edcba5438bd42a12da9e741a16839bca340adbef0cf62d
2026-12-02 12:36:27 UTC  CROP  X01 X01_c01.jpg scan_box=728,2099,874,2172 size=700x350 on=G07
2026-12-02 12:36:27 UTC  CROP  X02 X02_c01.jpg scan_box=319,1516,647,1589 size=700x156 on=page.jpg
2026-12-02 12:36:27 UTC  CROP  X03 X03_c01.jpg scan_box=846,787,969,840 size=700x302 on=G04
2026-12-02 12:38:01 UTC  APPLY  places=21 changed=10 page_sha256=634318cf7567dd0ce98cd6b455ad33624a067a641d1f0c31646280e2ea1eb999 answers_sha256=f90dc7919fcc95df2cf53d6350aeb195a15d6dde0eb48d9ccdf9d9219b5a9b56 unknown_commands=0
2026-12-02 12:38:01 UTC  DONE  all conditions hold
2026-12-02 13:05:23 UTC  DONE  all conditions hold
```
