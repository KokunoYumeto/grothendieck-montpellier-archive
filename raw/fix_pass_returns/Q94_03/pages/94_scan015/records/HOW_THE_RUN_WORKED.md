# How the run worked: Q94_03_94_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_03_94_015

Page: cote 94, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X01 (none (G05 x1.00)).

## The log

```
2026-12-02 12:01:37 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=20
2026-12-02 12:02:30 UTC  CROP  P01 P01_c01.jpg scan_box=537,171,740,252 size=700x279
2026-12-02 12:02:31 UTC  CROP  P02 P02_c01.jpg scan_box=624,442,746,502 size=700x344
2026-12-02 12:02:31 UTC  CROP  P03 P03_c01.jpg scan_box=1251,416,1557,516 size=700x229
2026-12-02 12:02:31 UTC  CROP  P05 P05_c01.jpg scan_box=1051,507,1299,605 size=700x277
2026-12-02 12:02:31 UTC  CROP  P06 P06_c01.jpg scan_box=270,723,586,827 size=700x230
2026-12-02 12:02:32 UTC  CROP  P07 P07_c01.jpg scan_box=628,976,824,1047 size=700x254
2026-12-02 12:02:32 UTC  CROP  P08 P08_c01.jpg scan_box=679,1051,949,1130 size=700x205
2026-12-02 12:02:32 UTC  CROP  P09 P09_c01.jpg scan_box=1118,1037,1211,1138 size=645x700
2026-12-02 12:02:32 UTC  CROP  P10 P10_c01.jpg scan_box=768,1172,966,1260 size=700x311
2026-12-02 12:02:32 UTC  CROP  P10 P10_c02.jpg scan_box=1249,1163,1501,1253 size=700x250
2026-12-02 12:02:33 UTC  CROP  P12 P12_c01.jpg scan_box=970,1465,1372,1580 size=700x200
2026-12-02 12:02:33 UTC  CROP  P14 P14_c01.jpg scan_box=454,1682,538,1757 size=700x625
2026-12-02 12:02:33 UTC  CROP  P16 P16_c01.jpg scan_box=953,1648,1183,1729 size=700x247
2026-12-02 12:02:33 UTC  CROP  P20 P20_c01.jpg scan_box=831,1915,924,2001 size=700x647
2026-12-02 12:02:34 UTC  CROP  P20 P20_c02.jpg scan_box=1381,1893,1445,1977 size=533x700
2026-12-02 12:02:34 UTC  CROP  P20 P20_c03.jpg scan_box=983,1984,1180,2068 size=700x298
2026-12-02 12:03:45 UTC  CROP  P20 P20_c04.jpg scan_box=1029,1849,1164,1920 size=700x368
2026-12-02 12:03:45 UTC  CROP  P20 P20_c05.jpg scan_box=1505,1816,1645,1903 size=700x435
2026-12-02 12:04:30 UTC  READINGS  places=13 letters=26 seen_sha256=c2a96474b4d4be036b37d04b00e7ae42126cd19eb3f0397c88b3ed620229269a
2026-12-02 12:07:41 UTC  APPLY  places=13 changed=10 page_sha256=a4bbfbf3dda96dfd910153ff6dd8dbc5fde36f0adfd908924c7450f6b23175e1 answers_sha256=3196c8c9d7d9b1a22019a63b83c9b6e565726d5fc1fd20c02ebcb6617bfe27a1 unknown_commands=0
2026-12-02 12:07:41 UTC  DONE  all conditions hold
2026-12-02 12:45:59 UTC  DONE  all conditions hold
```
