# How the run worked: Q50_02_50_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q50_02_50_010

Page: cote 50, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:50 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-02 12:35:32 UTC  CROP  P02 P02_c01.jpg scan_box=588,587,1025,703 size=700x186
2026-12-02 12:35:32 UTC  CROP  P03 P03_c01.jpg scan_box=553,775,779,848 size=700x226
2026-12-02 12:35:32 UTC  CROP  P06 P06_c01.jpg scan_box=992,1154,1241,1249 size=700x267
2026-12-02 12:35:33 UTC  CROP  P07 P07_c01.jpg scan_box=737,1313,993,1393 size=700x219
2026-12-02 12:35:33 UTC  CROP  P08 P08_c01.jpg scan_box=754,1388,975,1474 size=700x272
2026-12-02 12:35:33 UTC  CROP  P08 P08_c02.jpg scan_box=991,1387,1272,1471 size=700x209
2026-12-02 12:35:33 UTC  CROP  P09 P09_c01.jpg scan_box=520,1484,674,1598 size=700x518
2026-12-02 12:35:33 UTC  CROP  P09 P09_c02.jpg scan_box=1137,1473,1268,1568 size=700x508
2026-12-02 12:35:33 UTC  CROP  P10 P10_c01.jpg scan_box=541,1606,760,1708 size=700x326
2026-12-02 12:35:34 UTC  CROP  P10 P10_c02.jpg scan_box=869,1699,1125,1791 size=700x252
2026-12-02 12:35:34 UTC  CROP  P11 P11_c01.jpg scan_box=759,1805,1108,1882 size=700x154
2026-12-02 12:35:34 UTC  CROP  P13 P13_c01.jpg scan_box=1448,1786,1548,1852 size=700x462
2026-12-02 12:35:34 UTC  CROP  P14 P14_c01.jpg scan_box=581,1964,752,2068 size=700x426
2026-12-02 12:35:34 UTC  CROP  P14 P14_c02.jpg scan_box=962,1945,1207,2044 size=700x283
2026-12-02 12:35:34 UTC  CROP  P15 P15_c01.jpg scan_box=847,2048,1060,2137 size=700x292
2026-12-02 12:35:35 UTC  CROP  P15 P15_c02.jpg scan_box=1356,2035,1653,2134 size=700x233
2026-12-02 12:45:37 UTC  READINGS  places=11 letters=22 seen_sha256=1b68a8d6404514bd339ccd19436102de8103e5052ea29a7412fa95077a1824c6
2026-12-02 12:50:10 UTC  CROP  P09 P09_c03.jpg scan_box=1516,1468,1587,1533 size=700x641 on=G03
2026-12-02 12:58:09 UTC  CROP  X01 X01_c01.jpg scan_box=1208,1162,1478,1244 size=700x213 on=G03
2026-12-02 13:04:32 UTC  APPLY  places=11 changed=8 page_sha256=4e8a6fc72d9381b4e75e50668c8ccec25e23fcafd0d9c66461d260c4b06ebe49 answers_sha256=af5eb9b5fc41c342033354242aebd65cf22e62c1db6c2b2170eb153adc9e9003 unknown_commands=0
2026-12-02 13:04:32 UTC  DONE  all conditions hold
2026-12-02 13:53:17 UTC  DONE  all conditions hold
```
