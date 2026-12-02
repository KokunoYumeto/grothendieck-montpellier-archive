# How the run worked: Q161x2_09_161-2_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_09_161-2_079

Page: cote 161-2, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:57 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=45
2026-12-02 08:21:29 UTC  CROP  P01 P01_c01.jpg scan_box=408,204,601,273 size=700x250
2026-12-02 08:21:29 UTC  CROP  P02 P02_c01.jpg scan_box=1064,213,1265,276 size=700x219
2026-12-02 08:21:29 UTC  CROP  P03 P03_c01.jpg scan_box=816,550,1092,631 size=700x205
2026-12-02 08:21:29 UTC  CROP  P04 P04_c01.jpg scan_box=767,743,927,820 size=700x337
2026-12-02 08:21:30 UTC  CROP  P05 P05_c01.jpg scan_box=765,895,842,946 size=700x464
2026-12-02 08:21:30 UTC  CROP  P08 P08_c01.jpg scan_box=1080,888,1266,961 size=700x275
2026-12-02 08:21:30 UTC  CROP  P10 P10_c01.jpg scan_box=319,1036,481,1107 size=700x307
2026-12-02 08:21:30 UTC  CROP  P11 P11_c01.jpg scan_box=913,1015,1409,1086 size=700x100
2026-12-02 08:21:30 UTC  CROP  P12 P12_c01.jpg scan_box=1328,1036,1407,1105 size=700x611
2026-12-02 08:21:30 UTC  CROP  P13 P13_c01.jpg scan_box=529,1085,676,1156 size=700x338
2026-12-02 08:21:30 UTC  CROP  P15 P15_c01.jpg scan_box=659,1183,749,1239 size=700x436
2026-12-02 08:21:31 UTC  CROP  P20 P20_c01.jpg scan_box=990,1373,1060,1427 size=700x540
2026-12-02 08:21:31 UTC  CROP  P24 P24_c01.jpg scan_box=548,1484,654,1560 size=700x502
2026-12-02 08:21:31 UTC  CROP  P25 P25_c01.jpg scan_box=1091,1535,1256,1605 size=700x297
2026-12-02 08:21:55 UTC  CROP  P03 P03_c02.jpg scan_box=725,561,866,630 size=700x343
2026-12-02 08:21:55 UTC  CROP  P30 P30_c01.jpg scan_box=545,2052,794,2134 size=700x231
2026-12-02 08:21:55 UTC  CROP  P31 P31_c01.jpg scan_box=364,2140,531,2194 size=700x226
2026-12-02 08:21:55 UTC  CROP  P32 P32_c01.jpg scan_box=1348,2130,1581,2190 size=700x180
2026-12-02 08:21:55 UTC  CROP  P33 P33_c01.jpg scan_box=601,2211,1172,2258 size=700x58
2026-12-02 08:21:56 UTC  CROP  P34 P34_c01.jpg scan_box=1412,2153,1676,2256 size=700x273
2026-12-02 08:21:56 UTC  CROP  P36 P36_c01.jpg scan_box=292,2349,461,2389 size=700x166
2026-12-02 08:21:56 UTC  CROP  P37 P37_c01.jpg scan_box=665,2337,794,2396 size=700x320
2026-12-02 08:21:56 UTC  CROP  P38 P38_c01.jpg scan_box=907,2333,1011,2396 size=700x424
2026-12-02 08:21:56 UTC  CROP  P39 P39_c01.jpg scan_box=1304,2351,1618,2400 size=700x109
2026-12-02 08:21:57 UTC  CROP  P40 P40_c01.jpg scan_box=921,2418,1108,2475 size=700x213
2026-12-02 08:21:57 UTC  CROP  P42 P42_c01.jpg scan_box=736,2459,1109,2540 size=700x152
2026-12-02 08:21:57 UTC  CROP  P43 P43_c01.jpg scan_box=977,2488,1223,2546 size=700x165
2026-12-02 08:21:57 UTC  CROP  P44 P44_c01.jpg scan_box=1211,2491,1341,2542 size=700x275
2026-12-02 08:21:57 UTC  CROP  P45 P45_c01.jpg scan_box=1463,2485,1544,2536 size=700x441
2026-12-02 08:23:38 UTC  READINGS  places=31 letters=60 seen_sha256=fa6cfd1c8f081f4bfb5ef543b3adfd35c8f26a7413b331444adc269034f8a2d3
2026-12-02 08:25:49 UTC  CROP  P26 P26_c01.jpg scan_box=198,1802,1069,1869 size=700x54 on=page.jpg
2026-12-02 08:25:49 UTC  CROP  P03 P03_c03.jpg scan_box=486,485,689,540 size=700x190
2026-12-02 08:25:49 UTC  CROP  P30 P30_c02.jpg scan_box=860,2068,1018,2140 size=700x319
2026-12-02 08:25:49 UTC  CROP  P17 P17_c01.jpg scan_box=1022,1307,1085,1355 size=700x533
2026-12-02 08:25:49 UTC  CROP  P27 P27_c01.jpg scan_box=831,1928,973,1991 size=700x311
2026-12-02 08:25:50 UTC  CROP  X01 X01_c01.jpg scan_box=1361,1994,1490,2051 size=700x309 on=G05
2026-12-02 08:28:24 UTC  APPLY  places=31 changed=11 page_sha256=17e8e5ecbdc44b16f146b7a235ced22ce8bf8e3a5d7096a96d3fdfc504817e44 answers_sha256=87dfc268eaf3c7b4381d137a8cb21bad260c39f03bde5bcc387a91970992b169 unknown_commands=0
2026-12-02 08:28:24 UTC  DONE  all conditions hold
2026-12-02 09:05:15 UTC  DONE  all conditions hold
```
