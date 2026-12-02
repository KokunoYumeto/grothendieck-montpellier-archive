# How the run worked: Q83_05_83_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_05_83_179

Page: cote 83, scan 179. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:12 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-02 12:21:18 UTC  CROP  P01 P01_c01.jpg scan_box=1062,23,1185,176 size=563x700
2026-12-02 12:21:18 UTC  CROP  P02 P02_c01.jpg scan_box=1169,64,1242,185 size=422x700
2026-12-02 12:21:18 UTC  CROP  P03 P03_c01.jpg scan_box=1232,60,1402,190 size=700x535
2026-12-02 12:21:18 UTC  CROP  P06 P06_c01.jpg scan_box=1403,271,1620,398 size=700x410
2026-12-02 12:21:19 UTC  CROP  P07 P07_c01.jpg scan_box=353,456,527,555 size=700x398
2026-12-02 12:21:19 UTC  CROP  P08 P08_c01.jpg scan_box=350,600,812,661 size=700x92
2026-12-02 12:21:19 UTC  CROP  P09 P09_c01.jpg scan_box=719,760,970,847 size=700x243
2026-12-02 12:21:19 UTC  CROP  P12 P12_c01.jpg scan_box=475,927,851,1109 size=700x339
2026-12-02 12:21:19 UTC  CROP  P12 P12_c02.jpg scan_box=1072,886,1310,1044 size=700x465
2026-12-02 12:21:19 UTC  CROP  P12 P12_c03.jpg scan_box=1238,1060,1671,1343 size=700x458
2026-12-02 12:21:19 UTC  CROP  P13 P13_c01.jpg scan_box=1429,1373,1601,1465 size=700x374
2026-12-02 12:21:20 UTC  CROP  P15 P15_c01.jpg scan_box=988,1517,1130,1599 size=700x404
2026-12-02 12:21:20 UTC  CROP  P17 P17_c01.jpg scan_box=584,1678,859,1787 size=700x277
2026-12-02 12:21:20 UTC  CROP  P17 P17_c02.jpg scan_box=1202,1641,1577,1870 size=700x427
2026-12-02 12:21:20 UTC  CROP  P18 P18_c01.jpg scan_box=496,1861,658,1936 size=700x324
2026-12-02 12:21:21 UTC  CROP  P19 P19_c01.jpg scan_box=704,1957,912,2069 size=700x377
2026-12-02 12:21:21 UTC  CROP  P19 P19_c02.jpg scan_box=1091,1948,1377,2133 size=700x453
2026-12-02 12:22:45 UTC  READINGS  places=15 letters=29 seen_sha256=aab164c41831182cdb813b638552c8dc298030455c88e0f77f5b837c3b16e832
2026-12-02 12:24:12 UTC  CROP  X01 X01_c01.jpg scan_box=965,446,1225,551 size=700x283 on=G01
2026-12-02 12:24:12 UTC  CROP  X02 X02_c01.jpg scan_box=729,1422,892,1501 size=700x339 on=G03
2026-12-02 12:25:52 UTC  APPLY  places=15 changed=11 page_sha256=4e5f526a2c950e0f72d310c0cb3802b9111e6691db4217684d96dc5a3a19ba64 answers_sha256=0f4ae56ae57b0bf5bcb5078afa13fc12745c2023f5c1958f2314a21014ed5fc6 unknown_commands=0
2026-12-02 12:25:52 UTC  DONE  all conditions hold
2026-12-02 12:57:12 UTC  DONE  all conditions hold
```
