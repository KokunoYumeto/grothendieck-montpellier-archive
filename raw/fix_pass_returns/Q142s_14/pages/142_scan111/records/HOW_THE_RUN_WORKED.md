# How the run worked: Q142s_14_142_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_14_142_111

Page: cote 142, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:53 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=29
2026-12-02 15:46:14 UTC  CROP  P05 P05_c01.jpg scan_box=1183,286,1423,383 size=700x283
2026-12-02 15:46:14 UTC  CROP  P07 P07_c01.jpg scan_box=396,461,657,565 size=700x279
2026-12-02 15:46:15 UTC  CROP  P07 P07_c02.jpg scan_box=662,462,1009,555 size=700x188
2026-12-02 15:46:15 UTC  CROP  P11 P11_c01.jpg scan_box=317,768,618,951 size=700x426
2026-12-02 15:46:16 UTC  CROP  P21 P21_c01.jpg scan_box=719,1357,868,1471 size=700x536
2026-12-02 15:46:16 UTC  CROP  P22 P22_c01.jpg scan_box=305,1478,797,1665 size=700x266
2026-12-02 15:46:17 UTC  CROP  P23 P23_c01.jpg scan_box=390,1679,1031,1809 size=700x142
2026-12-02 15:46:17 UTC  CROP  P25 P25_c01.jpg scan_box=297,1850,825,2007 size=700x208
2026-12-02 15:46:18 UTC  CROP  P29 P29_c01.jpg scan_box=721,1972,892,2070 size=700x401
2026-12-02 15:46:18 UTC  CROP  P30 P30_c01.jpg scan_box=336,2060,463,2166 size=700x584
2026-12-02 15:46:18 UTC  CROP  P31 P31_c01.jpg scan_box=1490,2030,1600,2118 size=700x560
2026-12-02 15:46:50 UTC  CROP  P34 P34_c01.jpg scan_box=10,275,447,840 size=541x700 on=G01
2026-12-02 15:46:50 UTC  CROP  P35 P35_c01.jpg scan_box=24,755,232,996 size=604x700 on=G02
2026-12-02 15:46:51 UTC  CROP  P37 P37_c01.jpg scan_box=41,1193,276,1464 size=607x700 on=G02
2026-12-02 15:46:51 UTC  CROP  P40 P40_c01.jpg scan_box=11,1822,305,2062 size=700x571 on=G05
2026-12-02 15:46:52 UTC  CROP  P41 P41_c01.jpg scan_box=8,1932,326,2189 size=700x566 on=G05
2026-12-02 15:46:52 UTC  CROP  X01 X01_c01.jpg scan_box=1271,1471,1678,1816 size=700x593 on=G04
2026-12-02 15:47:39 UTC  CROP  X02 X02_c01.jpg scan_box=1068,54,1189,142 size=700x509 on=G01
2026-12-02 15:47:39 UTC  CROP  X03 X03_c01.jpg scan_box=1100,181,1221,269 size=700x509 on=G01
2026-12-02 15:48:43 UTC  READINGS  places=17 letters=21 seen_sha256=9b6f98a6439d50e9f7517685f5ecd43d994a714d51ce4cb5d2cca86b77e415ba
2026-12-02 15:49:16 UTC  CROP  P23 P23_c02.jpg scan_box=456,1680,751,1765 size=700x202
2026-12-02 15:51:45 UTC  APPLY  places=17 changed=8 page_sha256=276af736a270b529e3c794dd7220506e2b685bbdc47b62b672856465d04a0091 answers_sha256=f26f0dd4ec4c09c2916218f08f5fa36d818851b20c28d6a9f85ae704eabd1feb unknown_commands=0
2026-12-02 15:51:45 UTC  DONE  all conditions hold
```
