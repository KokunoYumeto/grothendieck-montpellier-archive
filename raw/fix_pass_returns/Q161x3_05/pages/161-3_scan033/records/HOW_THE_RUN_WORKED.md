# How the run worked: Q161x3_05_161-3_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_05_161-3_033

Page: cote 161-3, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:10 UTC  PLACES  places=27 pictures=9 his=0 placed_by_map=32
2026-12-02 08:52:40 UTC  CROP  P02 P02_c01.jpg scan_box=521,196,1074,349 size=700x194
2026-12-02 08:52:40 UTC  CROP  P03 P03_c01.jpg scan_box=831,336,1245,577 size=700x407
2026-12-02 08:52:41 UTC  CROP  P03 P03_c02.jpg scan_box=1226,314,1621,574 size=700x461
2026-12-02 08:52:41 UTC  CROP  P04 P04_c01.jpg scan_box=200,599,402,675 size=700x263
2026-12-02 08:52:41 UTC  CROP  P06 P06_c01.jpg scan_box=1454,609,1622,679 size=700x292
2026-12-02 08:52:41 UTC  CROP  P07 P07_c01.jpg scan_box=489,762,872,827 size=700x119
2026-12-02 08:52:41 UTC  CROP  P09 P09_c01.jpg scan_box=1018,897,1179,954 size=700x248
2026-12-02 08:52:41 UTC  CROP  P10 P10_c01.jpg scan_box=1538,851,1683,964 size=700x546
2026-12-02 08:52:42 UTC  CROP  P11 P11_c01.jpg scan_box=620,959,1023,1025 size=700x115
2026-12-02 08:52:42 UTC  CROP  P12 P12_c01.jpg scan_box=1504,958,1640,1033 size=700x386
2026-12-02 08:52:42 UTC  CROP  P14 P14_c01.jpg scan_box=1468,1021,1578,1098 size=700x490
2026-12-02 08:52:42 UTC  CROP  P16 P16_c01.jpg scan_box=696,1167,783,1238 size=700x571
2026-12-02 08:52:42 UTC  CROP  P17 P17_c01.jpg scan_box=1044,1159,1360,1258 size=700x219
2026-12-02 08:52:42 UTC  CROP  P18 P18_c01.jpg scan_box=1383,1150,1677,1229 size=700x188
2026-12-02 08:52:43 UTC  CROP  P19 P19_c01.jpg scan_box=890,1232,1197,1323 size=700x207
2026-12-02 08:52:43 UTC  CROP  P20 P20_c01.jpg scan_box=490,1358,1073,1511 size=700x184
2026-12-02 08:52:43 UTC  CROP  P21 P21_c01.jpg scan_box=303,1577,908,1787 size=700x243
2026-12-02 08:52:43 UTC  CROP  P21 P21_c02.jpg scan_box=882,1570,1255,1706 size=700x255
2026-12-02 08:52:43 UTC  CROP  P22 P22_c01.jpg scan_box=914,1739,1070,1850 size=700x498
2026-12-02 08:53:43 UTC  CROP  P23 P23_c01.jpg scan_box=631,1861,1200,2002 size=700x173
2026-12-02 08:53:44 UTC  CROP  P24 P24_c01.jpg scan_box=1021,1961,1471,2058 size=700x151
2026-12-02 08:53:44 UTC  CROP  P25 P25_c01.jpg scan_box=1498,1968,1640,2045 size=700x380
2026-12-02 08:53:44 UTC  CROP  P25 P25_c02.jpg scan_box=265,2059,343,2129 size=700x628
2026-12-02 08:53:44 UTC  CROP  P26 P26_c01.jpg scan_box=1079,2059,1236,2123 size=700x285
2026-12-02 08:53:44 UTC  CROP  P27 P27_c01.jpg scan_box=670,2140,1484,2248 size=700x93
2026-12-02 08:53:44 UTC  CROP  P27 P27_c02.jpg scan_box=299,2255,965,2390 size=700x142
2026-12-02 08:53:45 UTC  CROP  P28 P28_c01.jpg scan_box=797,2368,1108,2476 size=700x243
2026-12-02 08:53:45 UTC  CROP  P29 P29_c01.jpg scan_box=1325,2381,1451,2494 size=700x628
2026-12-02 08:53:45 UTC  CROP  P30 P30_c01.jpg scan_box=473,2474,775,2547 size=700x169
2026-12-02 08:53:45 UTC  CROP  P31 P31_c01.jpg scan_box=332,2530,560,2611 size=700x249
2026-12-02 08:53:45 UTC  CROP  P32 P32_c01.jpg scan_box=817,2733,1508,2809 size=700x77
2026-12-02 08:54:53 UTC  READINGS  places=27 letters=54 seen_sha256=d839812bf00614d30bb635c0572972d6b5379977c58215c5803f98bf86bc5aa9
2026-12-02 08:55:22 UTC  CROP  P17 P17_c02.jpg scan_box=1139,1163,1242,1222 size=700x401
2026-12-02 08:55:23 UTC  CROP  P19 P19_c02.jpg scan_box=1559,1219,1701,1308 size=700x439
2026-12-02 08:55:23 UTC  CROP  P27 P27_c03.jpg scan_box=888,2234,1536,2319 size=700x92
2026-12-02 08:58:49 UTC  APPLY  places=27 changed=9 page_sha256=48a23831cf380c2fbada4c3ffeb6224f0f7f820b4cf75f62dacace5f0d8dfd91 answers_sha256=c73b735a08905c487f3cd7fce22c900024705af20792a88d730a924c7e82166c unknown_commands=0
2026-12-02 08:58:49 UTC  DONE  all conditions hold
2026-12-02 09:02:08 UTC  DONE  all conditions hold
```
