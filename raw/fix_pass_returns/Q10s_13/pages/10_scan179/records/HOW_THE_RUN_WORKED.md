# How the run worked: Q10s_13_10_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_13_10_179

Page: cote 10, scan 179. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:38 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=25
2026-12-02 15:44:44 UTC  CROP  P01 P01_c01.jpg scan_box=530,73,609,121 size=700x425
2026-12-02 15:44:44 UTC  CROP  P05 P05_c01.jpg scan_box=1252,120,1636,206 size=700x157
2026-12-02 15:44:44 UTC  CROP  P06 P06_c01.jpg scan_box=801,194,1367,289 size=700x117
2026-12-02 15:44:44 UTC  CROP  P08 P08_c01.jpg scan_box=1134,362,1281,461 size=700x471
2026-12-02 15:44:44 UTC  CROP  P09 P09_c01.jpg scan_box=394,629,592,730 size=700x357
2026-12-02 15:44:44 UTC  CROP  P10 P10_c01.jpg scan_box=651,774,774,830 size=700x319
2026-12-02 15:44:45 UTC  CROP  P11 P11_c01.jpg scan_box=1161,627,1652,770 size=700x204
2026-12-02 15:44:45 UTC  CROP  P12 P12_c01.jpg scan_box=840,867,1326,990 size=700x177
2026-12-02 15:44:45 UTC  CROP  P16 P16_c01.jpg scan_box=502,1357,1213,1471 size=700x112
2026-12-02 15:44:45 UTC  CROP  P18 P18_c01.jpg scan_box=1240,1510,1459,1601 size=700x291
2026-12-02 15:44:45 UTC  CROP  P20 P20_c01.jpg scan_box=1381,1575,1658,1654 size=700x200
2026-12-02 15:44:45 UTC  CROP  P22 P22_c01.jpg scan_box=1308,1739,1651,1825 size=700x176
2026-12-02 15:44:46 UTC  CROP  P23 P23_c01.jpg scan_box=679,1877,958,1943 size=700x166
2026-12-02 15:44:46 UTC  CROP  P25 P25_c01.jpg scan_box=1172,1999,1588,2071 size=700x121
2026-12-02 15:44:46 UTC  CROP  P26 P26_c01.jpg scan_box=0,1537,555,1985 size=700x565 on=page.jpg
2026-12-02 15:44:46 UTC  CROP  P27 P27_c01.jpg scan_box=15,94,418,744 size=434x700 on=page.jpg
2026-12-02 15:44:46 UTC  CROP  P28 P28_c01.jpg scan_box=15,687,547,1621 size=399x700 on=page.jpg
2026-12-02 15:46:20 UTC  CROP  P07 P07_c01.jpg scan_box=946,288,1136,382 size=700x346
2026-12-02 15:47:00 UTC  READINGS  places=17 letters=18 seen_sha256=21a859ad1cdf430609a1673b12544643c33b0e0f42e0489da2d3b8e51a167d18
2026-12-02 15:48:04 UTC  CROP  P20 P20_c02.jpg scan_box=1576,1544,1668,1659 size=560x700 on=page.jpg
2026-12-02 15:48:04 UTC  CROP  X01 X01_c01.jpg scan_box=371,917,528,1055 size=700x615 on=G03
2026-12-02 15:48:04 UTC  CROP  X02 X02_c01.jpg scan_box=1323,2057,1523,2139 size=700x287 on=G05
2026-12-02 15:49:56 UTC  APPLY  places=17 changed=7 page_sha256=139c786d39c6fdbaa78982f99a1a7f3bafc935c5c7fb20da74870532f68d62aa answers_sha256=5ac1bcf9ed9fc17dbd6463a0d87887248321f483a97b2c31c72ce3fb37b320fa unknown_commands=0
2026-12-02 15:49:56 UTC  DONE  all conditions hold
2026-12-02 16:03:41 UTC  DONE  all conditions hold
```
