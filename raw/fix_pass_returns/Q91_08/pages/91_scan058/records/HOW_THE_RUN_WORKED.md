# How the run worked: Q91_08_91_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_08_91_058

Page: cote 91, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 11:48:44 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=22
2026-12-02 11:50:04 UTC  CROP  P01 P01_c01.jpg scan_box=660,74,956,173 size=700x234
2026-12-02 11:50:04 UTC  CROP  P03 P03_c01.jpg scan_box=802,182,1169,257 size=700x143
2026-12-02 11:50:05 UTC  CROP  P04 P04_c01.jpg scan_box=1113,280,1216,346 size=700x449
2026-12-02 11:50:05 UTC  CROP  P07 P07_c01.jpg scan_box=1223,556,1419,616 size=700x214
2026-12-02 11:50:05 UTC  CROP  P08 P08_c01.jpg scan_box=592,701,708,798 size=700x585
2026-12-02 11:50:05 UTC  CROP  P09 P09_c01.jpg scan_box=1091,700,1552,776 size=700x115
2026-12-02 11:50:05 UTC  CROP  P10 P10_c01.jpg scan_box=406,820,913,889 size=700x95 on=G03
2026-12-02 11:50:05 UTC  CROP  P11 P11_c01.jpg scan_box=1041,918,1145,986 size=700x458
2026-12-02 11:50:05 UTC  CROP  P12 P12_c01.jpg scan_box=1383,916,1574,999 size=700x304
2026-12-02 11:50:06 UTC  CROP  P14 P14_c01.jpg scan_box=1250,1000,1500,1099 size=700x277
2026-12-02 11:50:06 UTC  CROP  P15 P15_c01.jpg scan_box=386,1141,596,1200 size=700x197
2026-12-02 11:50:06 UTC  CROP  P16 P16_c01.jpg scan_box=786,1196,1090,1323 size=700x292
2026-12-02 11:50:06 UTC  CROP  P16 P16_c02.jpg scan_box=1103,1219,1349,1359 size=700x398
2026-12-02 11:50:06 UTC  CROP  P17 P17_c01.jpg scan_box=645,1346,1237,1437 size=700x108
2026-12-02 11:50:06 UTC  CROP  P18 P18_c01.jpg scan_box=446,1556,871,1636 size=700x132
2026-12-02 11:50:07 UTC  CROP  P19 P19_c01.jpg scan_box=1078,1625,1552,1727 size=700x151
2026-12-02 11:50:07 UTC  CROP  P22 P22_c01.jpg scan_box=1400,2053,1654,2129 size=700x209
2026-12-02 11:50:07 UTC  CROP  P23 P23_c01.jpg scan_box=19,393,347,856 size=496x700 on=page.jpg
2026-12-02 11:50:07 UTC  CROP  P23 P23_c02.jpg scan_box=15,779,439,1283 size=589x700 on=page.jpg
2026-12-02 11:52:02 UTC  READINGS  places=18 letters=34 seen_sha256=1b8e892d04c9a4e1952b2dd75d3b4e7ef9d60f6cd6aa50288c045ae905aa7020
2026-12-02 11:53:48 UTC  CROP  P18 P18_c02.jpg scan_box=415,1473,884,1559 size=700x128
2026-12-02 11:53:48 UTC  CROP  P19 P19_c02.jpg scan_box=1257,1624,1454,1723 size=700x352
2026-12-02 11:56:56 UTC  APPLY  places=18 changed=11 page_sha256=fb589cd6220fa4ab0cdba8a33e55428210e63ce4317058aae1e3ab889b160783 answers_sha256=8be451a70a5e7631feb0996ad2739d48686f84faa2ffdbcc3428a5a8391efb87 unknown_commands=0
2026-12-02 11:56:56 UTC  DONE  all conditions hold
2026-12-02 12:08:45 UTC  APPLY  places=18 changed=11 page_sha256=620386d0e8070d83873c642aafe7ebc4dbfc76b7c25bca6d30cbee790b06f5e7 answers_sha256=62568577d1f3ad7516b812a8a7fa3f260b85b7b4abfcb8c11e3cfc3fe314f06e unknown_commands=0
2026-12-02 12:08:45 UTC  DONE  all conditions hold
2026-12-02 12:14:56 UTC  DONE  all conditions hold
2026-12-02 12:16:13 UTC  DONE  all conditions hold
```
