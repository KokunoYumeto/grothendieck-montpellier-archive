# How the run worked: Q118_06_118_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_06_118_025

Page: cote 118, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 10:08:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 12 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: P21 (none (G05 x0.77)).

## The log

```
2026-12-02 09:42:48 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=31
2026-12-02 09:45:19 UTC  CROP  P01 P01_c01.jpg scan_box=611,63,1093,272 size=700x304
2026-12-02 09:45:19 UTC  CROP  P02 P02_c01.jpg scan_box=1420,90,1516,204 size=589x700
2026-12-02 09:45:20 UTC  CROP  P04 P04_c01.jpg scan_box=500,242,705,355 size=700x386
2026-12-02 09:45:20 UTC  CROP  P05 P05_c01.jpg scan_box=667,388,1212,583 size=700x250
2026-12-02 09:45:20 UTC  CROP  P06 P06_c01.jpg scan_box=538,567,722,680 size=700x430
2026-12-02 09:45:20 UTC  CROP  P07 P07_c01.jpg scan_box=843,677,1038,771 size=700x337
2026-12-02 09:45:21 UTC  CROP  P07 P07_c02.jpg scan_box=464,736,585,866 size=652x700
2026-12-02 09:45:21 UTC  CROP  P07 P07_c03.jpg scan_box=651,954,848,1042 size=700x313
2026-12-02 09:45:21 UTC  CROP  P09 P09_c01.jpg scan_box=1173,1338,1731,1416 size=700x98
2026-12-02 09:45:21 UTC  CROP  P10 P10_c01.jpg scan_box=331,1410,759,1512 size=700x167
2026-12-02 09:45:21 UTC  CROP  P11 P11_c01.jpg scan_box=794,1388,1129,1500 size=700x234
2026-12-02 09:45:21 UTC  CROP  P12 P12_c01.jpg scan_box=1286,1394,1579,1477 size=700x198
2026-12-02 09:45:21 UTC  CROP  P13 P13_c01.jpg scan_box=868,1605,1180,1703 size=700x220
2026-12-02 09:45:22 UTC  CROP  P14 P14_c01.jpg scan_box=1392,1623,1545,1705 size=700x375
2026-12-02 09:45:22 UTC  CROP  P15 P15_c01.jpg scan_box=1482,1703,1730,1784 size=700x229
2026-12-02 09:45:22 UTC  CROP  P16 P16_c01.jpg scan_box=799,1734,948,1818 size=700x395
2026-12-02 09:45:22 UTC  CROP  P17 P17_c01.jpg scan_box=911,1738,1231,1938 size=700x438 on=G05
2026-12-02 09:45:22 UTC  CROP  P18 P18_c01.jpg scan_box=773,1918,1021,2014 size=700x271
2026-12-02 09:45:22 UTC  CROP  P20 P20_c01.jpg scan_box=749,2007,1312,2139 size=700x164
2026-12-02 09:45:23 UTC  CROP  P23 P23_c01.jpg scan_box=1251,2097,1453,2179 size=700x284
2026-12-02 09:45:23 UTC  CROP  P24 P24_c01.jpg scan_box=747,2182,1195,2287 size=700x164
2026-12-02 09:45:23 UTC  CROP  P25 P25_c01.jpg scan_box=1420,2184,1573,2281 size=700x444
2026-12-02 09:45:23 UTC  CROP  P26 P26_c01.jpg scan_box=494,2298,649,2374 size=700x343
2026-12-02 09:45:23 UTC  CROP  P27 P27_c01.jpg scan_box=676,2298,788,2374 size=700x475
2026-12-02 09:45:24 UTC  CROP  P28 P28_c01.jpg scan_box=784,2302,949,2382 size=700x339
2026-12-02 09:45:24 UTC  CROP  P30 P30_c01.jpg scan_box=610,2358,1234,2429 size=700x80
2026-12-02 09:45:24 UTC  CROP  P31 P31_c01.jpg scan_box=1366,2340,1632,2429 size=700x234
2026-12-02 09:46:44 UTC  CROP  P34 P34_c01.jpg scan_box=274,2140,634,2363 size=700x434 on=G05
2026-12-02 09:46:44 UTC  CROP  P37 P37_c01.jpg scan_box=1437,691,1754,1117 size=521x700 on=page.jpg
2026-12-02 09:46:44 UTC  CROP  P37 P37_c02.jpg scan_box=1379,1037,1754,1451 size=634x700 on=page.jpg
2026-12-02 09:46:45 UTC  CROP  P38 P38_c01.jpg scan_box=16,1233,521,1767 size=662x700 on=page.jpg
2026-12-02 09:46:45 UTC  CROP  P38 P38_c02.jpg scan_box=25,1604,604,2230 size=647x700 on=page.jpg
2026-12-02 09:49:17 UTC  READINGS  places=33 letters=61 seen_sha256=885929963d24434370b71898cf41a8ea89a8f769c13ce3c8d0657a2a22f036e6
2026-12-02 09:51:11 UTC  CROP  P07 P07_c04.jpg scan_box=477,961,569,1105 size=447x700
2026-12-02 09:51:11 UTC  CROP  P12 P12_c02.jpg scan_box=1540,1393,1749,1486 size=700x311
2026-12-02 09:51:11 UTC  CROP  P20 P20_c02.jpg scan_box=598,2091,895,2194 size=700x243
2026-12-02 09:51:11 UTC  CROP  P39 P39_c01.jpg scan_box=392,1815,671,2074 size=700x650 on=G05
2026-12-02 09:51:11 UTC  CROP  P40 P40_c01.jpg scan_box=7,2332,474,2435 size=700x154 on=G05
2026-12-02 09:54:08 UTC  CROP  P37 P37_c03.jpg scan_box=1404,779,1754,1246 size=525x700 on=page.jpg
2026-12-02 09:56:45 UTC  APPLY  places=33 changed=24 page_sha256=cc7a1d8320d1d6f2f99804800081b4c3117adc8a4507078276c9de4082ce24de answers_sha256=da910ffeec7d9528f3e3ef53cb8e273474244f42fbd8be2c540a24dba1995025 unknown_commands=0
2026-12-02 09:56:45 UTC  DONE  all conditions hold
2026-12-02 10:07:32 UTC  APPLY  places=33 changed=24 page_sha256=cc7a1d8320d1d6f2f99804800081b4c3117adc8a4507078276c9de4082ce24de answers_sha256=8bd08b7f36d6991702db3f413b70ffc3a95a3df1e7f5de7055d9c9a0b55f1a55 unknown_commands=0
2026-12-02 10:07:32 UTC  DONE  all conditions hold
2026-12-02 10:08:41 UTC  DONE  all conditions hold
```
