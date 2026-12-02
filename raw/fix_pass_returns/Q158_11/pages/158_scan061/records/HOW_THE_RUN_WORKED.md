# How the run worked: Q158_11_158_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_11_158_061

Page: cote 158, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:48 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-02 12:47:39 UTC  CROP  P01 P01_c01.jpg scan_box=641,155,873,331 size=700x531 on=page.jpg
2026-12-02 12:47:39 UTC  CROP  P02 P02_c01.jpg scan_box=1163,67,1463,315 size=700x579 on=page.jpg
2026-12-02 12:47:40 UTC  CROP  P03 P03_c01.jpg scan_box=257,677,558,831 size=700x358
2026-12-02 12:47:40 UTC  CROP  P04 P04_c01.jpg scan_box=931,611,1258,738 size=700x272
2026-12-02 12:47:41 UTC  CROP  P04 P04_c02.jpg scan_box=946,757,1163,848 size=700x294
2026-12-02 12:47:41 UTC  CROP  P05 P05_c01.jpg scan_box=1050,893,1356,1089 size=700x448
2026-12-02 12:47:42 UTC  CROP  P06 P06_c01.jpg scan_box=200,1196,647,1357 size=700x252 on=G03
2026-12-02 12:47:42 UTC  CROP  P07 P07_c01.jpg scan_box=1245,1022,1586,1153 size=700x269
2026-12-02 12:47:43 UTC  CROP  P08 P08_c01.jpg scan_box=36,1543,341,1709 size=700x381 on=G04
2026-12-02 12:47:44 UTC  CROP  P08 P08_c02.jpg scan_box=362,1545,663,1692 size=700x342
2026-12-02 12:47:44 UTC  CROP  P09 P09_c01.jpg scan_box=542,1465,1176,1607 size=700x157
2026-12-02 12:47:45 UTC  CROP  P09 P09_c02.jpg scan_box=854,1629,1183,1827 size=700x421
2026-12-02 12:47:46 UTC  CROP  P10 P10_c01.jpg scan_box=31,1733,365,1933 size=700x419
2026-12-02 12:47:47 UTC  CROP  P12 P12_c01.jpg scan_box=944,2060,1162,2315 size=598x700 on=G05
2026-12-02 12:47:47 UTC  CROP  P13 P13_c01.jpg scan_box=1256,2064,1512,2225 size=700x440
2026-12-02 12:47:48 UTC  CROP  P14 P14_c01.jpg scan_box=673,19,769,124 size=640x700 on=page.jpg
2026-12-02 12:48:36 UTC  CROP  P06 P06_c02.jpg scan_box=360,1255,628,1358 size=700x269 on=G03
2026-12-02 12:48:37 UTC  CROP  P10 P10_c02.jpg scan_box=1345,1569,1656,1836 size=700x601 on=G04
2026-12-02 12:48:37 UTC  CROP  P13 P13_c02.jpg scan_box=120,2106,712,2343 size=700x280 on=G04
2026-12-02 12:48:38 UTC  CROP  P14 P14_c02.jpg scan_box=36,2265,114,2340 size=700x673 on=G04
2026-12-02 12:49:34 UTC  READINGS  places=13 letters=25 seen_sha256=3c724aec18c1896c1da75c834a121894632a9594d9f198e4181387529c2cc753
2026-12-02 12:51:25 UTC  CROP  P14 P14_c03.jpg scan_box=1350,1572,1655,1849 size=700x636 on=G04
2026-12-02 12:51:26 UTC  CROP  P03 P03_c02.jpg scan_box=253,852,391,1106 size=380x700
2026-12-02 12:51:26 UTC  CROP  P02 P02_c02.jpg scan_box=1163,243,1355,414 size=700x623 on=page.jpg
2026-12-02 12:51:27 UTC  CROP  X01 X01_c01.jpg scan_box=743,928,996,1006 size=700x216 on=G01
2026-12-02 12:54:50 UTC  APPLY  places=13 changed=11 page_sha256=2792417a6e6bc728300e208c8797ab43046950b4fff240db398e0b309aca9277 answers_sha256=6dff14ed7f4f6df17f3b48026790b78b02a08d07bbd1a619732c5193f7108cae unknown_commands=0
2026-12-02 12:54:51 UTC  DONE  all conditions hold
2026-12-02 13:20:08 UTC  APPLY  places=13 changed=11 page_sha256=2792417a6e6bc728300e208c8797ab43046950b4fff240db398e0b309aca9277 answers_sha256=f7ba1ef7ef5ff7c892927e4b8ccd2c474ffe3c07cc977fbb44a776d69f65a3fd unknown_commands=0
2026-12-02 13:20:08 UTC  DONE  all conditions hold
2026-12-02 13:30:51 UTC  DONE  all conditions hold
```
