# How the run worked: Q85_06_85_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_06_85_032

Page: cote 85, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 09:26:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:38 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=23
2026-12-02 08:52:09 UTC  CROP  P01 P01_c01.jpg scan_box=283,46,790,133 size=700x120
2026-12-02 08:52:09 UTC  CROP  P02 P02_c01.jpg scan_box=1014,104,1485,212 size=700x161
2026-12-02 08:52:09 UTC  CROP  P02 P02_c02.jpg scan_box=899,201,1586,273 size=700x73
2026-12-02 08:52:09 UTC  CROP  P03 P03_c01.jpg scan_box=1177,404,1656,674 size=700x395
2026-12-02 08:52:09 UTC  CROP  P03 P03_c02.jpg scan_box=972,666,1660,917 size=700x255
2026-12-02 08:52:10 UTC  CROP  P05 P05_c01.jpg scan_box=730,940,857,1000 size=700x331
2026-12-02 08:52:10 UTC  CROP  P07 P07_c01.jpg scan_box=1418,943,1595,1003 size=700x237
2026-12-02 08:52:10 UTC  CROP  P09 P09_c01.jpg scan_box=938,1280,1633,1397 size=700x118
2026-12-02 08:52:10 UTC  CROP  P09 P09_c02.jpg scan_box=272,1390,763,1491 size=700x144
2026-12-02 08:52:10 UTC  CROP  P10 P10_c01.jpg scan_box=997,1410,1256,1493 size=700x224
2026-12-02 08:52:10 UTC  CROP  P11 P11_c01.jpg scan_box=453,1512,682,1585 size=700x223
2026-12-02 08:52:10 UTC  CROP  P12 P12_c01.jpg scan_box=1332,1655,1550,1751 size=700x308
2026-12-02 08:52:11 UTC  CROP  P13 P13_c01.jpg scan_box=466,1795,726,1868 size=700x197
2026-12-02 08:52:11 UTC  CROP  P15 P15_c01.jpg scan_box=1121,1950,1351,2038 size=700x268
2026-12-02 08:52:11 UTC  CROP  P16 P16_c01.jpg scan_box=467,2069,715,2140 size=700x200
2026-12-02 08:52:11 UTC  CROP  P21 P21_c01.jpg scan_box=234,2295,650,2347 size=700x88
2026-12-02 08:52:11 UTC  CROP  P24 P24_c01.jpg scan_box=11,1017,235,1253 size=664x700
2026-12-02 08:52:11 UTC  CROP  P25 P25_c01.jpg scan_box=21,90,231,228 size=700x460
2026-12-02 08:52:12 UTC  CROP  P26 P26_c01.jpg scan_box=20,174,230,445 size=542x700 on=M01
2026-12-02 08:52:12 UTC  CROP  P27 P27_c01.jpg scan_box=16,1016,233,1188 size=700x555 on=G03
2026-12-02 08:52:12 UTC  CROP  P28 P28_c01.jpg scan_box=17,1416,329,1693 size=700x621 on=G04
2026-12-02 08:52:12 UTC  CROP  P29 P29_c01.jpg scan_box=22,1803,253,2228 size=380x700
2026-12-02 08:53:33 UTC  READINGS  places=19 letters=37 seen_sha256=61571bd2702cb924166ebd729a1008f8b8cce4a410d16d43586fd5a7ca401e00
2026-12-02 08:54:54 UTC  CROP  P02 P02_c03.jpg scan_box=685,134,802,256 size=671x700
2026-12-02 08:54:54 UTC  CROP  P03 P03_c03.jpg scan_box=1387,493,1642,555 size=700x170
2026-12-02 08:54:54 UTC  CROP  P09 P09_c03.jpg scan_box=1380,1305,1635,1366 size=700x167
2026-12-02 08:57:52 UTC  APPLY  places=19 changed=10 page_sha256=57b09fa8f9f7e27b0319ad68c0611917ee3cc13b6a592df763eae689be053fe1 answers_sha256=c8b1fd06ca01e85fb8bf30c009a31dcfb9c21d1f81ba95298072b156a75e427a unknown_commands=0
2026-12-02 08:57:52 UTC  DONE  all conditions hold
2026-12-02 09:26:19 UTC  DONE  all conditions hold
```
