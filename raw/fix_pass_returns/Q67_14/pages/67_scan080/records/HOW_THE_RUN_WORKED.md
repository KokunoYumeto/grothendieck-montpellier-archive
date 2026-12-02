# How the run worked: Q67_14_67_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_14_67_080

Page: cote 67, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:08 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=21
2026-12-02 12:05:33 UTC  CROP  P01 P01_c01.jpg scan_box=899,71,1062,157 size=700x369
2026-12-02 12:05:33 UTC  CROP  P02 P02_c01.jpg scan_box=298,170,377,258 size=628x700
2026-12-02 12:05:33 UTC  CROP  P03 P03_c01.jpg scan_box=532,160,655,265 size=700x598
2026-12-02 12:05:33 UTC  CROP  P05 P05_c01.jpg scan_box=986,195,1079,276 size=700x610
2026-12-02 12:05:33 UTC  CROP  P08 P08_c01.jpg scan_box=701,275,953,354 size=700x219
2026-12-02 12:05:34 UTC  CROP  P10 P10_c01.jpg scan_box=1172,327,1504,394 size=700x141
2026-12-02 12:05:34 UTC  CROP  P11 P11_c01.jpg scan_box=1286,376,1424,456 size=700x406
2026-12-02 12:05:34 UTC  CROP  P13 P13_c01.jpg scan_box=940,586,1051,661 size=700x473
2026-12-02 12:05:34 UTC  CROP  P16 P16_c01.jpg scan_box=520,823,659,940 size=700x589
2026-12-02 12:05:35 UTC  CROP  P18 P18_c01.jpg scan_box=611,1475,940,1583 size=700x230
2026-12-02 12:05:35 UTC  CROP  P18 P18_c02.jpg scan_box=1187,1470,1364,1550 size=700x316
2026-12-02 12:05:35 UTC  CROP  P19 P19_c01.jpg scan_box=1381,1468,1580,1543 size=700x264
2026-12-02 12:05:35 UTC  CROP  P20 P20_c01.jpg scan_box=554,1603,758,1731 size=700x439
2026-12-02 12:05:36 UTC  CROP  P21 P21_c01.jpg scan_box=1276,1704,1623,1790 size=700x173
2026-12-02 12:05:36 UTC  CROP  P21 P21_c02.jpg scan_box=875,1812,1288,1899 size=700x147
2026-12-02 12:05:36 UTC  CROP  P21 P21_c03.jpg scan_box=777,1903,1158,2028 size=700x230
2026-12-02 12:05:36 UTC  CROP  P21 P21_c04.jpg scan_box=1191,1875,1513,1958 size=700x180
2026-12-02 12:05:36 UTC  CROP  P21 P21_c05.jpg scan_box=709,2035,900,2140 size=700x385
2026-12-02 12:07:14 UTC  READINGS  places=16 letters=32 seen_sha256=12f8b60195d69fb3601e7de994bc71e8a491f7e0966d15a557aa2cc28fb78751
2026-12-02 12:13:39 UTC  APPLY  places=16 changed=5 page_sha256=ef4dc409b066785027ad0d986b76528b77408392f6ff7c54528c51dfe248ecc1 answers_sha256=07c12a90a7cb0083f81df2b1ed76f43dbf2627cb503582cffadc5f2b73d91f5e unknown_commands=0
2026-12-02 12:13:39 UTC  DONE  all conditions hold
2026-12-02 12:17:02 UTC  DONE  all conditions hold
```
