# How the run worked: Q10s_07_10_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_07_10_082

Page: cote 10, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 7 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:24 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=49
2026-12-02 15:41:15 UTC  CROP  P01 P01_c01.jpg scan_box=356,142,416,201 size=700x688
2026-12-02 15:41:15 UTC  CROP  P02 P02_c01.jpg scan_box=944,134,1153,192 size=700x194
2026-12-02 15:41:15 UTC  CROP  P03 P03_c01.jpg scan_box=1194,136,1290,187 size=700x372
2026-12-02 15:41:15 UTC  CROP  P04 P04_c01.jpg scan_box=389,209,498,257 size=700x308
2026-12-02 15:41:16 UTC  CROP  P05 P05_c01.jpg scan_box=1398,276,1684,334 size=700x142
2026-12-02 15:41:16 UTC  CROP  P07 P07_c01.jpg scan_box=517,469,618,512 size=700x298
2026-12-02 15:41:16 UTC  CROP  P08 P08_c01.jpg scan_box=1048,534,1180,592 size=700x308
2026-12-02 15:41:16 UTC  CROP  P09 P09_c01.jpg scan_box=1377,527,1482,593 size=700x440
2026-12-02 15:41:16 UTC  CROP  P10 P10_c01.jpg scan_box=666,676,883,723 size=700x152
2026-12-02 15:41:17 UTC  CROP  P11 P11_c01.jpg scan_box=1457,678,1578,746 size=700x393
2026-12-02 15:41:17 UTC  CROP  P12 P12_c01.jpg scan_box=1004,818,1068,861 size=700x470
2026-12-02 15:41:17 UTC  CROP  P15 P15_c01.jpg scan_box=697,877,757,924 size=700x548
2026-12-02 15:41:17 UTC  CROP  P20 P20_c01.jpg scan_box=881,1084,1028,1161 size=700x367
2026-12-02 15:41:17 UTC  CROP  P22 P22_c01.jpg scan_box=270,1153,346,1207 size=700x497
2026-12-02 15:41:17 UTC  CROP  P23 P23_c01.jpg scan_box=409,1154,512,1212 size=700x394
2026-12-02 15:41:18 UTC  CROP  P25 P25_c01.jpg scan_box=265,1213,382,1285 size=700x431
2026-12-02 15:41:18 UTC  CROP  P29 P29_c01.jpg scan_box=779,1423,912,1474 size=700x268
2026-12-02 15:41:18 UTC  CROP  P39 P39_c01.jpg scan_box=1031,1823,1134,1882 size=700x401
2026-12-02 15:41:18 UTC  CROP  P43 P43_c01.jpg scan_box=1192,1856,1341,1958 size=700x479
2026-12-02 15:41:18 UTC  CROP  P44 P44_c01.jpg scan_box=1255,1903,1363,1983 size=700x519
2026-12-02 15:41:18 UTC  CROP  P49 P49_c01.jpg scan_box=991,2028,1072,2104 size=700x657
2026-12-02 15:41:19 UTC  CROP  P50 P50_c01.jpg scan_box=19,1653,271,2123 size=375x700
2026-12-02 15:43:16 UTC  READINGS  places=23 letters=34 seen_sha256=73b7dcc0d9b4337945061eccc972dfba87804a8303341557e0f9487ae6e5a233
2026-12-02 15:44:17 UTC  CROP  X01 X01_c01.jpg scan_box=1438,132,1556,201 size=700x409 on=G01
2026-12-02 15:46:11 UTC  CROP  P37 P37_c01.jpg scan_box=1477,1747,1575,1826 size=700x564
2026-12-02 15:46:11 UTC  CROP  P40 P40_c01.jpg scan_box=1135,1825,1204,1899 size=653x700
2026-12-02 15:48:03 UTC  APPLY  places=23 changed=14 page_sha256=fd7dfffa0c3759ed86eb3cccbe45c1c82ae6b96267bdcafd4aff8634280a5b38 answers_sha256=1b97155e01f4908d5bfb440957aaf4ecbeea5ca4bad8d085edb514716129991c unknown_commands=0
2026-12-02 15:48:03 UTC  DONE  all conditions hold
```
