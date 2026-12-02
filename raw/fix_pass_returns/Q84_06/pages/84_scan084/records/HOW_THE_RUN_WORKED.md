# How the run worked: Q84_06_84_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_06_84_084

Page: cote 84, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:40 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=29
2026-12-02 09:18:41 UTC  CROP  P01 P01_c01.jpg scan_box=810,52,1069,130 size=700x211
2026-12-02 09:18:41 UTC  CROP  P02 P02_c01.jpg scan_box=1377,37,1489,122 size=700x531
2026-12-02 09:18:41 UTC  CROP  P07 P07_c01.jpg scan_box=1064,130,1397,212 size=700x172
2026-12-02 09:18:41 UTC  CROP  P08 P08_c01.jpg scan_box=926,221,1075,286 size=700x305
2026-12-02 09:18:41 UTC  CROP  P09 P09_c01.jpg scan_box=502,290,1066,363 size=700x91
2026-12-02 09:18:41 UTC  CROP  P09 P09_c02.jpg scan_box=630,342,894,459 size=700x310
2026-12-02 09:18:42 UTC  CROP  P10 P10_c01.jpg scan_box=1081,426,1175,498 size=700x536
2026-12-02 09:18:42 UTC  CROP  P12 P12_c01.jpg scan_box=1385,422,1466,493 size=700x614
2026-12-02 09:18:42 UTC  CROP  P13 P13_c01.jpg scan_box=1304,519,1438,593 size=700x387
2026-12-02 09:18:42 UTC  CROP  P14 P14_c01.jpg scan_box=618,704,1062,805 size=700x159
2026-12-02 09:18:42 UTC  CROP  P14 P14_c02.jpg scan_box=1285,672,1650,776 size=700x199
2026-12-02 09:18:42 UTC  CROP  P16 P16_c01.jpg scan_box=773,962,1478,1118 size=700x155
2026-12-02 09:18:43 UTC  CROP  P17 P17_c01.jpg scan_box=1068,1141,1620,1286 size=700x184
2026-12-02 09:18:43 UTC  CROP  P18 P18_c01.jpg scan_box=555,1354,1044,1480 size=700x180
2026-12-02 09:18:43 UTC  CROP  P18 P18_c02.jpg scan_box=1146,1467,1425,1565 size=700x246
2026-12-02 09:18:43 UTC  CROP  P18 P18_c03.jpg scan_box=1310,1338,1658,1602 size=700x531
2026-12-02 09:18:43 UTC  CROP  P19 P19_c01.jpg scan_box=342,1777,653,1879 size=700x230
2026-12-02 09:18:43 UTC  CROP  P20 P20_c01.jpg scan_box=1311,1735,1604,1835 size=700x239
2026-12-02 09:18:44 UTC  CROP  P21 P21_c01.jpg scan_box=191,1883,707,1969 size=700x117
2026-12-02 09:18:44 UTC  CROP  P23 P23_c01.jpg scan_box=1381,1847,1496,1951 size=700x633
2026-12-02 09:18:44 UTC  CROP  P24 P24_c01.jpg scan_box=215,1978,674,2049 size=700x108
2026-12-02 09:18:44 UTC  CROP  P26 P26_c01.jpg scan_box=356,2142,476,2229 size=700x508
2026-12-02 09:18:44 UTC  CROP  P27 P27_c01.jpg scan_box=753,2131,1018,2220 size=700x235
2026-12-02 09:18:44 UTC  CROP  P28 P28_c01.jpg scan_box=1136,2124,1357,2216 size=700x291 on=G06
2026-12-02 09:18:44 UTC  CROP  P31 P31_c01.jpg scan_box=17,1905,423,2345 size=646x700 on=G05
2026-12-02 09:18:45 UTC  CROP  P31 P31_c02.jpg scan_box=287,1635,673,1967 size=700x602 on=G05
2026-12-02 09:18:45 UTC  CROP  P31 P31_c03.jpg scan_box=622,1297,963,1634 size=700x692 on=G04
2026-12-02 09:19:44 UTC  CROP  P29 P29_c01.jpg scan_box=1499,2095,1666,2218 size=700x516
2026-12-02 09:19:44 UTC  CROP  X01 X01_c01.jpg scan_box=455,2086,780,2168 size=700x177 on=G06
2026-12-02 09:21:27 UTC  READINGS  places=22 letters=44 seen_sha256=71ae29a1541ce3bc7e07fa83ca9b8ce7a3d5ba9479ec2577fc6bb8e7ad789103
2026-12-02 09:26:01 UTC  APPLY  places=22 changed=10 page_sha256=e341441a7627e695458727e0caa7d8d3150fb411b2af0f37b1d46522c778bd85 answers_sha256=ceb65610c3459702b33388978ed9f50b47cdef0180e51fe313816aefea660474 unknown_commands=0
2026-12-02 09:26:01 UTC  DONE  all conditions hold
2026-12-02 09:40:00 UTC  DONE  all conditions hold
```
