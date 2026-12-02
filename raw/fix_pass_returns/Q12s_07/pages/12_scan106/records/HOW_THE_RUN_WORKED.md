# How the run worked: Q12s_07_12_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_07_12_106

Page: cote 12, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:55 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 15:48:14 UTC  CROP  P01 P01_c01.jpg scan_box=420,14,617,66 size=700x185
2026-12-02 15:48:14 UTC  CROP  P02 P02_c01.jpg scan_box=683,17,823,76 size=700x295
2026-12-02 15:48:15 UTC  CROP  P03 P03_c01.jpg scan_box=999,96,1164,166 size=700x297
2026-12-02 15:48:15 UTC  CROP  P04 P04_c01.jpg scan_box=693,168,798,238 size=700x467
2026-12-02 15:48:16 UTC  CROP  P06 P06_c01.jpg scan_box=1392,304,1659,434 size=700x341 on=page.jpg
2026-12-02 15:48:16 UTC  CROP  P09 P09_c01.jpg scan_box=300,734,440,826 size=700x460
2026-12-02 15:48:16 UTC  CROP  P10 P10_c01.jpg scan_box=1397,759,1591,832 size=700x263
2026-12-02 15:48:17 UTC  CROP  P11 P11_c01.jpg scan_box=844,952,1120,1042 size=700x228
2026-12-02 15:48:17 UTC  CROP  P28 P28_c01.jpg scan_box=291,1266,518,1338 size=700x222
2026-12-02 15:48:18 UTC  CROP  P31 P31_c01.jpg scan_box=717,1455,1155,1544 size=700x142
2026-12-02 15:48:18 UTC  CROP  P31 P31_c02.jpg scan_box=469,1422,703,1494 size=700x215
2026-12-02 15:48:18 UTC  CROP  P126 P126_c01.jpg scan_box=776,1884,881,1948 size=700x427
2026-12-02 15:48:19 UTC  CROP  P128 P128_c01.jpg scan_box=590,1914,726,1985 size=700x365
2026-12-02 15:48:19 UTC  CROP  P129 P129_c01.jpg scan_box=1327,1929,1612,2005 size=700x187
2026-12-02 15:48:20 UTC  CROP  P130 P130_c01.jpg scan_box=704,1999,811,2068 size=700x451
2026-12-02 15:48:20 UTC  CROP  P131 P131_c01.jpg scan_box=1081,1963,1639,2052 size=700x112
2026-12-02 15:48:21 UTC  CROP  P132 P132_c01.jpg scan_box=1249,1951,1621,2009 size=700x109
2026-12-02 15:48:21 UTC  CROP  P133 P133_c01.jpg scan_box=924,2032,1175,2105 size=700x204
2026-12-02 15:50:02 UTC  READINGS  places=17 letters=19 seen_sha256=baa22b74b6ea18e72168a3856e5aa15f6d25591b54b3ab44cc1cf54aa171af4b
2026-12-02 15:50:36 UTC  CROP  X01 X01_c01.jpg scan_box=999,20,1207,79 size=700x199 on=G01
2026-12-02 15:52:47 UTC  CROP  X02 X02_c01.jpg scan_box=591,413,705,464 size=700x313 on=G02
2026-12-02 15:54:13 UTC  APPLY  places=17 changed=9 page_sha256=6dfae32b3eec10a695717eedb544b491b1c16ff0192eacffb009ea2e5ecb8276 answers_sha256=c7a4db224d3c578045879bfb82ed1b1d785e73b122f3f182158e63fca6832d07 unknown_commands=0
2026-12-02 15:54:13 UTC  DONE  all conditions hold
```
