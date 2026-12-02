# How the run worked: Q23_15_23_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_15_23_009

Page: cote 23, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:14 UTC.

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
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:10 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=16
2026-12-02 11:32:51 UTC  CROP  P01 P01_c01.jpg scan_box=175,63,409,155 size=700x275
2026-12-02 11:32:51 UTC  CROP  P02 P02_c01.jpg scan_box=652,138,1177,224 size=700x115
2026-12-02 11:32:51 UTC  CROP  P02 P02_c02.jpg scan_box=1140,132,1746,218 size=700x99
2026-12-02 11:32:51 UTC  CROP  P03 P03_c01.jpg scan_box=829,488,960,549 size=700x326
2026-12-02 11:32:52 UTC  CROP  P04 P04_c01.jpg scan_box=820,736,992,819 size=700x338
2026-12-02 11:32:52 UTC  CROP  P04 P04_c02.jpg scan_box=830,839,1154,920 size=700x175
2026-12-02 11:32:52 UTC  CROP  P05 P05_c01.jpg scan_box=1448,921,1681,1008 size=700x261
2026-12-02 11:32:52 UTC  CROP  P06 P06_c01.jpg scan_box=614,1172,903,1263 size=700x220
2026-12-02 11:32:52 UTC  CROP  P06 P06_c02.jpg scan_box=848,1233,1188,1318 size=700x175
2026-12-02 11:32:52 UTC  CROP  P07 P07_c01.jpg scan_box=502,1405,620,1491 size=700x510
2026-12-02 11:32:53 UTC  CROP  P08 P08_c01.jpg scan_box=1576,1333,1736,1464 size=700x573 on=G03
2026-12-02 11:32:53 UTC  CROP  P09 P09_c01.jpg scan_box=827,1608,1006,1683 size=700x293
2026-12-02 11:32:53 UTC  CROP  P10 P10_c01.jpg scan_box=510,1750,606,1802 size=700x379
2026-12-02 11:32:53 UTC  CROP  P11 P11_c01.jpg scan_box=1430,1718,1754,1826 size=700x233
2026-12-02 11:32:53 UTC  CROP  P12 P12_c01.jpg scan_box=387,1871,497,1929 size=700x369
2026-12-02 11:32:53 UTC  CROP  P13 P13_c01.jpg scan_box=400,2132,638,2220 size=700x259
2026-12-02 11:32:53 UTC  CROP  P14 P14_c01.jpg scan_box=1075,2130,1216,2201 size=700x352
2026-12-02 11:32:54 UTC  CROP  P16 P16_c01.jpg scan_box=1476,2119,1730,2211 size=700x254
2026-12-02 11:32:54 UTC  CROP  P17 P17_c01.jpg scan_box=51,2142,128,2214 size=700x655 on=page.jpg
2026-12-02 11:34:09 UTC  CROP  P04 P04_c03.jpg scan_box=562,726,750,835 size=700x406
2026-12-02 11:34:09 UTC  CROP  P06 P06_c03.jpg scan_box=1368,1060,1627,1313 size=700x684
2026-12-02 11:36:00 UTC  READINGS  places=17 letters=32 seen_sha256=69c0617d41fa4d9fc13ca5dca914160f187506a02aac9ebf029db30c631f4f63
2026-12-02 11:37:17 UTC  CROP  P04 P04_c04.jpg scan_box=594,832,784,923 size=700x335
2026-12-02 11:37:17 UTC  CROP  P17 P17_c02.jpg scan_box=398,1666,442,1733 size=460x700 on=G04
2026-12-02 11:39:45 UTC  APPLY  places=17 changed=7 page_sha256=2ca5394050da7c51b22981ad34b047eb7def7cf1f0569839d67767c0894be72c answers_sha256=afc81e335b1e873eb082f263f4d3886a23a91770fbff935bab5d144d0332b366 unknown_commands=0
2026-12-02 11:39:45 UTC  DONE  all conditions hold
2026-12-02 12:17:14 UTC  DONE  all conditions hold
```
