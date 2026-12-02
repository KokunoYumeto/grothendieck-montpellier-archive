# How the run worked: P84_08_84_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_08_84_041

Page: cote 84, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:10 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-01 18:41:47 UTC  CROP  P01 P01_c01.jpg scan_box=620,445,887,524 size=700x207
2026-12-01 18:41:49 UTC  CROP  P03 P03_c01.jpg scan_box=977,588,1491,667 size=700x108
2026-12-01 18:41:51 UTC  CROP  P04 P04_c01.jpg scan_box=1291,630,1361,706 size=645x700
2026-12-01 18:41:52 UTC  CROP  P05 P05_c01.jpg scan_box=475,764,663,856 size=700x343
2026-12-01 18:41:53 UTC  CROP  P09 P09_c01.jpg scan_box=1289,1051,1483,1148 size=700x350
2026-12-01 18:41:55 UTC  CROP  P10 P10_c01.jpg scan_box=1458,1024,1676,1135 size=700x356
2026-12-01 18:41:57 UTC  CROP  P10 P10_c02.jpg scan_box=203,1196,496,1303 size=700x256
2026-12-01 18:41:58 UTC  CROP  P11 P11_c01.jpg scan_box=901,1299,1314,1399 size=700x169
2026-12-01 18:41:59 UTC  CROP  P12 P12_c01.jpg scan_box=514,1505,922,1616 size=700x190
2026-12-01 18:42:00 UTC  CROP  P13 P13_c01.jpg scan_box=1030,1627,1428,1779 size=700x267
2026-12-01 18:42:01 UTC  CROP  P13 P13_c02.jpg scan_box=626,1662,981,1806 size=700x284
2026-12-01 18:42:03 UTC  CROP  P14 P14_c01.jpg scan_box=972,1773,1136,1851 size=700x333
2026-12-01 18:42:05 UTC  CROP  P17 P17_c01.jpg scan_box=773,1901,918,1981 size=700x386
2026-12-01 18:42:07 UTC  CROP  P18 P18_c01.jpg scan_box=1468,1882,1559,1965 size=700x638
2026-12-01 18:42:08 UTC  CROP  P20 P20_c01.jpg scan_box=239,2059,383,2133 size=700x360
2026-12-01 18:42:09 UTC  CROP  P21 P21_c01.jpg scan_box=414,2041,684,2126 size=700x220
2026-12-01 18:42:10 UTC  CROP  P21 P21_c02.jpg scan_box=636,2019,907,2110 size=700x235
2026-12-01 18:42:11 UTC  CROP  P24 P24_c01.jpg scan_box=626,2096,867,2183 size=700x253
2026-12-01 18:42:13 UTC  CROP  P25 P25_c01.jpg scan_box=604,2203,1050,2348 size=700x228
2026-12-01 18:42:54 UTC  CROP  P26 P26_c01.jpg scan_box=36,724,272,1213 size=338x700 on=page.jpg
2026-12-01 18:42:58 UTC  CROP  P11 P11_c02.jpg scan_box=247,1322,638,1535 size=700x381
2026-12-01 18:42:59 UTC  CROP  P22 P22_c01.jpg scan_box=410,2119,711,2172 size=700x123 on=G05
2026-12-02 07:58:22 UTC  CROP  P26 P26_c02.jpg scan_box=184,712,340,925 size=513x700 on=page.jpg
2026-12-02 07:59:12 UTC  READINGS  places=18 letters=36 seen_sha256=aa44e4518da03f2a022d89617ff883893a79929670085a4eacab7e97677b5c14
2026-12-02 08:00:59 UTC  CROP  P21 P21_c03.jpg scan_box=487,2060,545,2111 size=700x616
2026-12-02 08:01:00 UTC  CROP  P10 P10_c03.jpg scan_box=1442,1011,1677,1139 size=700x381
2026-12-02 08:02:48 UTC  APPLY  places=18 changed=7 page_sha256=ecdaf6e8f96ff084b2b74b498709c7f31746ed3b8ac35f883009cd0c8affb159 answers_sha256=d711f359f8ccb6656a4e7072b7cd11f7c8ccca21a7022bda7f6eb12d851f1cd1 unknown_commands=0
2026-12-02 08:02:48 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:03:26 UTC  CROP  X01 X01_c01.jpg scan_box=1385,626,1672,685 size=700x144 on=G01
2026-12-02 08:04:41 UTC  APPLY  places=18 changed=6 page_sha256=1479bb3ef1dd0dfb182436aebff946e6f637a5b9cd87e36c5a9ed3d73ab0dfab answers_sha256=d711f359f8ccb6656a4e7072b7cd11f7c8ccca21a7022bda7f6eb12d851f1cd1 unknown_commands=0
2026-12-02 08:04:41 UTC  DONE  all conditions hold
2026-12-02 08:33:29 UTC  APPLY  places=18 changed=6 page_sha256=1479bb3ef1dd0dfb182436aebff946e6f637a5b9cd87e36c5a9ed3d73ab0dfab answers_sha256=82890c5680e10cfd816c70979d5acf826b45ddb5fa050600c7fccc76103ce5f8 unknown_commands=0
2026-12-02 08:33:29 UTC  DONE  all conditions hold
2026-12-02 08:37:22 UTC  DONE  all conditions hold
```
