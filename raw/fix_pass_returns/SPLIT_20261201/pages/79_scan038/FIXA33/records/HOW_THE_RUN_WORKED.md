# How the run worked: FIXA33_79_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA33_79_038

Page: cote 79, scan 38. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:14:16 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=19
2026-12-01 15:14:49 UTC  CROP  P01 P01_c01.jpg scan_box=1344,76,1399,139 size=611x700
2026-12-01 15:14:49 UTC  CROP  P02 P02_c01.jpg scan_box=1402,71,1527,144 size=700x409
2026-12-01 15:14:49 UTC  CROP  P03 P03_c01.jpg scan_box=393,160,557,252 size=700x393
2026-12-01 15:14:49 UTC  CROP  P04 P04_c01.jpg scan_box=1378,169,1585,226 size=700x193
2026-12-01 15:14:49 UTC  CROP  P04 P04_c02.jpg scan_box=282,280,438,373 size=700x417
2026-12-01 15:14:49 UTC  CROP  P05 P05_c01.jpg scan_box=843,254,1117,347 size=700x238
2026-12-01 15:14:50 UTC  CROP  P06 P06_c01.jpg scan_box=457,524,581,606 size=700x463
2026-12-01 15:14:50 UTC  CROP  P07 P07_c01.jpg scan_box=594,713,750,819 size=700x476
2026-12-01 15:14:50 UTC  CROP  P07 P07_c02.jpg scan_box=647,821,987,909 size=700x181
2026-12-01 15:14:50 UTC  CROP  P08 P08_c01.jpg scan_box=202,1002,299,1110 size=629x700
2026-12-01 15:14:50 UTC  CROP  P09 P09_c01.jpg scan_box=1341,958,1426,1056 size=607x700
2026-12-01 15:14:50 UTC  CROP  P10 P10_c01.jpg scan_box=654,1043,1093,1161 size=700x188
2026-12-01 15:14:50 UTC  CROP  P12 P12_c01.jpg scan_box=1252,1267,1374,1356 size=700x511
2026-12-01 15:14:50 UTC  CROP  P13 P13_c01.jpg scan_box=591,1404,749,1493 size=700x394
2026-12-01 15:14:50 UTC  CROP  P14 P14_c01.jpg scan_box=1025,1447,1281,1555 size=700x295
2026-12-01 15:14:50 UTC  CROP  P15 P15_c01.jpg scan_box=1377,1415,1660,1544 size=700x319
2026-12-01 15:14:50 UTC  CROP  P16 P16_c01.jpg scan_box=671,1690,1040,1803 size=700x214
2026-12-01 15:14:50 UTC  CROP  P16 P16_c02.jpg scan_box=1059,1664,1433,1756 size=700x172
2026-12-01 15:14:50 UTC  CROP  P17 P17_c01.jpg scan_box=920,1775,1112,1864 size=700x324
2026-12-01 15:14:50 UTC  CROP  P19 P19_c01.jpg scan_box=670,1831,982,1948 size=700x262
2026-12-01 15:14:50 UTC  CROP  P21 P21_c01.jpg scan_box=905,2028,1532,2159 size=700x146
2026-12-01 15:14:50 UTC  CROP  P22 P22_c01.jpg scan_box=675,2230,1133,2342 size=700x171
2026-12-01 15:14:50 UTC  CROP  P23 P23_c01.jpg scan_box=31,1835,723,2169 size=700x338 on=G04
2026-12-01 15:15:20 UTC  CROP  P23 P23_c02.jpg scan_box=0,1757,658,2116 size=700x382 on=page.jpg
2026-12-01 15:15:20 UTC  CROP  P23 P23_c03.jpg scan_box=0,1912,474,2196 size=700x419 on=page.jpg
2026-12-01 15:15:20 UTC  CROP  P19 P19_c02.jpg scan_box=478,1868,877,2068 size=700x351 on=page.jpg
2026-12-01 15:15:20 UTC  CROP  P10 P10_c02.jpg scan_box=612,1066,1094,1187 size=700x176
2026-12-01 15:15:20 UTC  CROP  P06 P06_c02.jpg scan_box=275,407,425,499 size=700x429
2026-12-01 15:15:20 UTC  CROP  P07 P07_c03.jpg scan_box=533,710,1424,808 size=700x77
2026-12-01 15:15:20 UTC  CROP  P17 P17_c02.jpg scan_box=900,1765,993,1851 size=700x647
2026-12-01 15:15:20 UTC  CROP  P22 P22_c02.jpg scan_box=687,2226,775,2343 size=526x700
2026-12-01 15:15:20 UTC  CROP  P22 P22_c03.jpg scan_box=980,2231,1131,2332 size=700x468
2026-12-01 15:15:21 UTC  CROP  P15 P15_c02.jpg scan_box=1369,1404,1659,1516 size=700x270
2026-12-01 15:16:18 UTC  READINGS  places=20 letters=35 seen_sha256=f38505e22845c3935ae3581efb1cfa9a11354e0d9a4429691b1d35652ec19bb8
2026-12-01 15:16:52 UTC  CROP  P23 P23_c04.jpg scan_box=32,1904,681,2168 size=700x285 on=G04
2026-12-01 15:16:52 UTC  CROP  P23 P23_c05.jpg scan_box=289,1835,893,2062 size=700x263 on=G04
2026-12-01 15:16:52 UTC  CROP  P03 P03_c02.jpg scan_box=404,165,492,233 size=700x541
2026-12-01 15:16:52 UTC  CROP  P06 P06_c03.jpg scan_box=467,526,575,605 size=700x512
2026-12-01 15:16:52 UTC  CROP  P07 P07_c04.jpg scan_box=616,730,736,816 size=700x502
2026-12-01 15:16:52 UTC  CROP  P05 P05_c02.jpg scan_box=1002,266,1106,332 size=700x444
2026-12-01 15:16:52 UTC  CROP  P10 P10_c03.jpg scan_box=669,1085,791,1136 size=700x293
2026-12-01 15:16:52 UTC  CROP  P15 P15_c03.jpg scan_box=1444,1415,1639,1491 size=700x273
2026-12-01 15:16:52 UTC  CROP  P19 P19_c03.jpg scan_box=883,1815,971,1903 size=700x700
2026-12-01 15:18:00 UTC  APPLY  places=20 changed=7 page_sha256=88c1bc9f0abb3263cea093d521a4a411a8f1e2ea8e31801a6fed0df6b014ce2f answers_sha256=f1d1ff73827462e2f087cb0e93c67d34ebac8010578f649dc95d30a9265bd1ee unknown_commands=0
2026-12-01 15:18:02 UTC  DONE  all conditions hold
2026-12-01 15:38:15 UTC  DONE  all conditions hold
```
