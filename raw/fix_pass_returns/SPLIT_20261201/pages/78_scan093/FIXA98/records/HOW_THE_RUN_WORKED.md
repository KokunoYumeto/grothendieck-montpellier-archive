# How the run worked: FIXA98_78_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA98_78_093

Page: cote 78, scan 93. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:32:45 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=6
2026-12-01 15:33:18 UTC  CROP  P01 P01_c01.jpg scan_box=243,24,367,107 size=700x469
2026-12-01 15:33:19 UTC  CROP  P01 P01_c02.jpg scan_box=498,121,668,191 size=700x288
2026-12-01 15:33:19 UTC  CROP  P01 P01_c03.jpg scan_box=314,222,768,312 size=700x139
2026-12-01 15:33:20 UTC  CROP  P02 P02_c01.jpg scan_box=710,488,947,646 size=700x467
2026-12-01 15:33:20 UTC  CROP  P02 P02_c02.jpg scan_box=547,578,657,650 size=700x458
2026-12-01 15:33:20 UTC  CROP  P03 P03_c01.jpg scan_box=460,1063,897,1196 size=700x213
2026-12-01 15:33:21 UTC  CROP  P03 P03_c02.jpg scan_box=1020,1078,1180,1185 size=700x468
2026-12-01 15:33:22 UTC  CROP  P04 P04_c01.jpg scan_box=264,1231,370,1315 size=700x555
2026-12-01 15:33:22 UTC  CROP  P05 P05_c01.jpg scan_box=766,1193,935,1281 size=700x364
2026-12-01 15:33:22 UTC  CROP  P05 P05_c02.jpg scan_box=1046,1178,1351,1292 size=700x262
2026-12-01 15:33:23 UTC  CROP  P05 P05_c03.jpg scan_box=1192,1344,1652,1592 size=700x377 on=page.jpg
2026-12-01 15:33:24 UTC  CROP  P06 P06_c01.jpg scan_box=897,1556,1123,1694 size=700x427
2026-12-01 15:33:26 UTC  CROP  P06 P06_c02.jpg scan_box=896,1701,1222,1778 size=700x165
2026-12-01 15:33:27 UTC  CROP  P06 P06_c03.jpg scan_box=1158,2079,1487,2147 size=700x145
2026-12-01 15:33:28 UTC  CROP  P06 P06_c04.jpg scan_box=1248,1911,1545,2045 size=700x316
2026-12-01 15:33:29 UTC  CROP  P07 P07_c01.jpg scan_box=728,2007,1091,2168 size=700x310
2026-12-01 15:33:30 UTC  CROP  P07 P07_c02.jpg scan_box=1249,2065,1486,2182 size=700x346
2026-12-01 15:33:31 UTC  CROP  P07 P07_c03.jpg scan_box=735,2174,1151,2265 size=700x153
2026-12-01 15:33:31 UTC  CROP  P07 P07_c04.jpg scan_box=780,2259,1380,2319 size=700x70
2026-12-01 15:33:31 UTC  CROP  P07 P07_c05.jpg scan_box=256,2183,597,2336 size=700x314
2026-12-01 15:33:45 UTC  CROP  P05 P05_c04.jpg scan_box=1352,1188,1580,1348 size=700x491 on=page.jpg
2026-12-01 15:35:09 UTC  READINGS  places=7 letters=14 seen_sha256=2e540a775f0efd8deb31d3b9ff90c03b569df9dbd9bae5544aedfd9678b096d2
2026-12-01 15:38:42 UTC  APPLY  places=7 changed=6 page_sha256=e0bf0aebbf0a0a3220f1ba4338361b70aebc60c4f4c3c94a72b3c0d823c3f77f answers_sha256=085fec1e795e1fd5358beab34bdad12e446e2387c7539ea543debeea2f28c6c1 unknown_commands=0
2026-12-01 15:38:42 UTC  DONE  all conditions hold
2026-12-01 15:38:54 UTC  DONE  all conditions hold
```
