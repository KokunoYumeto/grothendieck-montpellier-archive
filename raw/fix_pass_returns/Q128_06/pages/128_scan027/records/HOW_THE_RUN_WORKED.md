# How the run worked: Q128_06_128_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_06_128_027

Page: cote 128, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:41 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=29
2026-12-02 11:32:09 UTC  CROP  P01 P01_c01.jpg scan_box=276,98,577,177 size=700x184
2026-12-02 11:32:09 UTC  CROP  P02 P02_c01.jpg scan_box=555,38,627,109 size=700x690
2026-12-02 11:32:09 UTC  CROP  P03 P03_c01.jpg scan_box=1001,65,1136,176 size=700x576
2026-12-02 11:32:09 UTC  CROP  P04 P04_c01.jpg scan_box=660,207,731,272 size=700x641
2026-12-02 11:32:09 UTC  CROP  P06 P06_c01.jpg scan_box=846,202,914,260 size=700x597
2026-12-02 11:32:09 UTC  CROP  P07 P07_c01.jpg scan_box=718,433,903,499 size=700x250
2026-12-02 11:32:10 UTC  CROP  P08 P08_c01.jpg scan_box=993,425,1196,490 size=700x224
2026-12-02 11:32:10 UTC  CROP  P08 P08_c02.jpg scan_box=1233,425,1671,503 size=700x125
2026-12-02 11:32:10 UTC  CROP  P09 P09_c01.jpg scan_box=656,514,760,593 size=700x532
2026-12-02 11:32:10 UTC  CROP  P10 P10_c01.jpg scan_box=787,509,947,588 size=700x346
2026-12-02 11:32:10 UTC  CROP  P11 P11_c01.jpg scan_box=322,600,518,672 size=700x257
2026-12-02 11:32:10 UTC  CROP  P13 P13_c01.jpg scan_box=401,799,748,874 size=700x151
2026-12-02 11:32:11 UTC  CROP  P14 P14_c01.jpg scan_box=523,899,626,967 size=700x462
2026-12-02 11:32:11 UTC  CROP  P15 P15_c01.jpg scan_box=605,957,874,1062 size=700x273
2026-12-02 11:32:11 UTC  CROP  P16 P16_c01.jpg scan_box=1166,1067,1259,1127 size=700x452
2026-12-02 11:32:11 UTC  CROP  P19 P19_c01.jpg scan_box=287,1447,606,1570 size=700x270
2026-12-02 11:32:11 UTC  CROP  P20 P20_c01.jpg scan_box=881,1446,1035,1536 size=700x409
2026-12-02 11:32:12 UTC  CROP  P22 P22_c01.jpg scan_box=1151,1431,1294,1518 size=700x426
2026-12-02 11:32:12 UTC  CROP  P23 P23_c01.jpg scan_box=1425,1420,1503,1500 size=682x700
2026-12-02 11:32:12 UTC  CROP  P24 P24_c01.jpg scan_box=1403,1473,1668,1544 size=700x188
2026-12-02 11:32:12 UTC  CROP  P25 P25_c01.jpg scan_box=1424,1529,1527,1602 size=700x496
2026-12-02 11:32:12 UTC  CROP  P26 P26_c01.jpg scan_box=813,1720,944,1822 size=700x545
2026-12-02 11:32:13 UTC  CROP  P27 P27_c01.jpg scan_box=1292,1730,1632,1845 size=700x237
2026-12-02 11:32:13 UTC  CROP  P28 P28_c01.jpg scan_box=473,1896,769,1959 size=700x149
2026-12-02 11:32:13 UTC  CROP  P29 P29_c01.jpg scan_box=943,1983,1188,2045 size=700x177
2026-12-02 11:32:13 UTC  CROP  P31 P31_c01.jpg scan_box=3,2057,156,2149 size=700x421
2026-12-02 11:33:25 UTC  READINGS  places=25 letters=48 seen_sha256=1e8de3b559459f4bb8f9a2702cd9f5e6f7bda9e63e45e489580a0fdeb8083022
2026-12-02 11:34:33 UTC  CROP  P08 P08_c03.jpg scan_box=1608,428,1670,502 size=586x700
2026-12-02 11:34:33 UTC  CROP  P13 P13_c02.jpg scan_box=432,791,504,867 size=663x700
2026-12-02 11:34:33 UTC  CROP  P27 P27_c02.jpg scan_box=1225,1796,1407,1854 size=700x223
2026-12-02 11:34:33 UTC  CROP  P29 P29_c02.jpg scan_box=1109,1982,1201,2049 size=700x510
2026-12-02 11:37:23 UTC  APPLY  places=25 changed=3 page_sha256=7b0e9cfb14fd1b548df37c98040266941dfe2deec5870e435e5fccc6b220977a answers_sha256=b9485ddfc46ae0027a340360d3b49912403809d1ede9ea070c16b30be9d99664 unknown_commands=0
2026-12-02 11:37:24 UTC  DONE  all conditions hold
2026-12-02 11:57:54 UTC  DONE  all conditions hold
```
