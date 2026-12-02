# How the run worked: Q21_04_21_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_04_21_022

Page: cote 21, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:03 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=26
2026-12-02 09:10:46 UTC  CROP  P01 P01_c01.jpg scan_box=707,93,922,158 size=700x212
2026-12-02 09:10:46 UTC  CROP  P02 P02_c01.jpg scan_box=891,183,980,266 size=700x653
2026-12-02 09:10:47 UTC  CROP  P03 P03_c01.jpg scan_box=1381,190,1543,270 size=700x346
2026-12-02 09:10:47 UTC  CROP  P09 P09_c01.jpg scan_box=367,557,598,647 size=700x273
2026-12-02 09:10:47 UTC  CROP  P10 P10_c01.jpg scan_box=728,565,879,627 size=700x287
2026-12-02 09:10:47 UTC  CROP  P11 P11_c01.jpg scan_box=542,722,643,813 size=700x631
2026-12-02 09:10:47 UTC  CROP  P14 P14_c01.jpg scan_box=862,1157,991,1255 size=700x532
2026-12-02 09:10:48 UTC  CROP  P17 P17_c01.jpg scan_box=647,1405,956,1517 size=700x254
2026-12-02 09:10:48 UTC  CROP  P18 P18_c01.jpg scan_box=1367,1500,1510,1579 size=700x387
2026-12-02 09:10:48 UTC  CROP  P22 P22_c01.jpg scan_box=434,1832,752,1913 size=700x178
2026-12-02 09:10:48 UTC  CROP  P23 P23_c01.jpg scan_box=633,1907,1102,2060 size=700x228
2026-12-02 09:10:48 UTC  CROP  P23 P23_c02.jpg scan_box=1435,1921,1670,2011 size=700x268
2026-12-02 09:10:48 UTC  CROP  P24 P24_c01.jpg scan_box=1540,2027,1668,2087 size=700x328
2026-12-02 09:10:49 UTC  CROP  P25 P25_c01.jpg scan_box=642,2081,777,2141 size=700x311
2026-12-02 09:10:49 UTC  CROP  P26 P26_c01.jpg scan_box=1053,2077,1180,2140 size=700x347
2026-12-02 09:10:49 UTC  CROP  P27 P27_c01.jpg scan_box=53,575,326,1188 size=312x700
2026-12-02 09:10:49 UTC  CROP  P27 P27_c02.jpg scan_box=53,1157,330,1717 size=346x700
2026-12-02 09:11:33 UTC  CROP  P04 P04_c01.jpg scan_box=542,275,653,333 size=700x366
2026-12-02 09:11:33 UTC  CROP  P05 P05_c01.jpg scan_box=1302,272,1518,362 size=700x292
2026-12-02 09:12:52 UTC  READINGS  places=20 letters=40 seen_sha256=e8265dd134476d00825eb0d3953a9aa4a7121893dafb272b8628dbb8c1c7a9fe
2026-12-02 09:14:43 UTC  CROP  P27 P27_c03.jpg scan_box=65,866,150,1081 size=277x700
2026-12-02 09:16:46 UTC  APPLY  places=20 changed=7 page_sha256=93a65e4b6977e4adcad6618755aac35aa2c5e8200707857700eff888600ed616 answers_sha256=41007d31aa732794d065d2ea7271f393b7cf640dc277fbb205c4ffd89be5a418 unknown_commands=0
2026-12-02 09:16:46 UTC  DONE  all conditions hold
2026-12-02 09:45:30 UTC  DONE  all conditions hold
2026-12-02 09:46:14 UTC  DONE  all conditions hold
```
