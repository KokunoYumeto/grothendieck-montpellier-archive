# How the run worked: FIXA78_77_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA78_77_036

Page: cote 77, scan 36. Written by tools/done.py from out/progress.log, 2026-12-01 15:35:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:08:36 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=0
2026-12-01 11:09:24 UTC  CROP  P01 P01_c01.jpg scan_box=653,194,1077,357 size=700x269
2026-12-01 11:09:24 UTC  CROP  P02 P02_c01.jpg scan_box=687,521,1098,614 size=700x158
2026-12-01 11:09:24 UTC  CROP  P03 P03_c01.jpg scan_box=1025,606,1357,726 size=700x253
2026-12-01 11:09:24 UTC  CROP  P04 P04_c01.jpg scan_box=765,823,1153,882 size=700x106 on=G03
2026-12-01 11:09:24 UTC  CROP  P05 P05_c01.jpg scan_box=697,1019,962,1148 size=700x341
2026-12-01 11:09:24 UTC  CROP  P06 P06_c01.jpg scan_box=220,1219,649,1288 size=700x113 on=G04
2026-12-01 11:09:24 UTC  CROP  P07 P07_c01.jpg scan_box=523,1311,960,1403 size=700x147 on=G04
2026-12-01 11:09:24 UTC  CROP  P08 P08_c01.jpg scan_box=724,1583,1072,1713 size=700x261 on=G05
2026-12-01 11:09:25 UTC  CROP  P09 P09_c01.jpg scan_box=229,1765,709,1882 size=700x171 on=G06
2026-12-01 11:09:25 UTC  CROP  P10 P10_c01.jpg scan_box=732,1734,1231,1866 size=700x185 on=page.jpg
2026-12-01 11:09:25 UTC  CROP  P11 P11_c01.jpg scan_box=557,1825,1203,1957 size=700x143 on=page.jpg
2026-12-01 11:09:25 UTC  CROP  P11 P11_c02.jpg scan_box=705,1925,1028,2049 size=700x269 on=page.jpg
2026-12-01 11:09:25 UTC  CROP  P12 P12_c01.jpg scan_box=597,2136,904,2323 size=700x426 on=page.jpg
2026-12-01 11:09:25 UTC  CROP  P12 P12_c02.jpg scan_box=852,2128,1342,2319 size=700x273 on=page.jpg
2026-12-01 15:06:08 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=9
2026-12-01 15:07:41 UTC  READINGS  places=9 letters=18 seen_sha256=345900bddbef2060fe6c54c85f00f0520325721a4533500fa64f9c8a55856ba0
2026-12-01 15:07:53 UTC  CROP  P12 P12_c03.jpg scan_box=867,2152,982,2305 size=526x700
2026-12-01 15:07:53 UTC  CROP  P11 P11_c03.jpg scan_box=768,1927,827,1982 size=700x653
2026-12-01 15:08:35 UTC  APPLY  places=9 changed=2 page_sha256=eb8f277e2f3172f4947046c6656d8e93f201956d14a55efc3046d89adbad9da2 answers_sha256=68d721f0d32d969cdd7a30583a7306f32cdef8c9644ce8d15adbc794cd6ae914 unknown_commands=0
2026-12-01 15:08:35 UTC  DONE  all conditions hold
2026-12-01 15:35:48 UTC  DONE  all conditions hold
```
