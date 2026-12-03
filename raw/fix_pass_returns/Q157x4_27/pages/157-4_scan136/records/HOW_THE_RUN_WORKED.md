# How the run worked: Q157x4_27_157-4_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_27_157-4_136

Page: cote 157-4, scan 136. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:04 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=36
2026-12-03 20:13:12 UTC  CROP  P01 P01_c01.jpg scan_box=625,57,822,145 size=700x313
2026-12-03 20:13:12 UTC  CROP  P03 P03_c01.jpg scan_box=1121,140,1473,221 size=700x161
2026-12-03 20:13:12 UTC  CROP  P05 P05_c01.jpg scan_box=1272,216,1649,300 size=700x156
2026-12-03 20:13:13 UTC  CROP  P06 P06_c01.jpg scan_box=426,326,765,411 size=700x176
2026-12-03 20:13:13 UTC  CROP  P08 P08_c01.jpg scan_box=429,425,554,518 size=700x521
2026-12-03 20:13:13 UTC  CROP  P09 P09_c01.jpg scan_box=717,408,1097,506 size=700x181
2026-12-03 20:13:13 UTC  CROP  P10 P10_c01.jpg scan_box=1219,396,1364,481 size=700x410
2026-12-03 20:13:13 UTC  CROP  P14 P14_c01.jpg scan_box=1051,672,1229,780 size=700x425
2026-12-03 20:13:13 UTC  CROP  P16 P16_c01.jpg scan_box=974,927,1105,1058 size=700x700
2026-12-03 20:13:13 UTC  CROP  P19 P19_c01.jpg scan_box=991,1153,1338,1304 size=700x305
2026-12-03 20:13:24 UTC  CROP  P20 P20_c01.jpg scan_box=489,1308,685,1414 size=700x379
2026-12-03 20:13:24 UTC  CROP  P23 P23_c01.jpg scan_box=787,1369,951,1453 size=700x359
2026-12-03 20:13:24 UTC  CROP  P25 P25_c01.jpg scan_box=228,1489,677,1624 size=700x210
2026-12-03 20:13:24 UTC  CROP  P26 P26_c01.jpg scan_box=894,1401,1391,1528 size=700x179
2026-12-03 20:13:24 UTC  CROP  P30 P30_c01.jpg scan_box=1321,1753,1667,1877 size=700x251
2026-12-03 20:13:24 UTC  CROP  P32 P32_c01.jpg scan_box=731,1940,887,2026 size=700x386
2026-12-03 20:13:24 UTC  CROP  P33 P33_c01.jpg scan_box=250,2187,455,2300 size=700x386
2026-12-03 20:13:24 UTC  CROP  P34 P34_c01.jpg scan_box=844,2165,1092,2258 size=700x262
2026-12-03 20:13:24 UTC  CROP  P35 P35_c01.jpg scan_box=246,2270,359,2340 size=700x434
2026-12-03 20:13:24 UTC  CROP  P36 P36_c01.jpg scan_box=1002,2211,1667,2337 size=700x133
2026-12-03 20:13:34 UTC  CROP  P37 P37_c01.jpg scan_box=585,709,1606,952 size=700x167
2026-12-03 20:13:35 UTC  CROP  P37 P37_c02.jpg scan_box=864,753,1359,909 size=700x221
2026-12-03 20:13:51 UTC  READINGS  places=19 letters=19 seen_sha256=3766834e8f3458ca36b8537a2534f09d4cf01d0e8dcea4174022c20dca41a3b1
2026-12-03 20:13:57 UTC  CROP  X01 X01_c01.jpg scan_box=734,1928,910,2032 size=700x414 on=G04
2026-12-03 20:14:36 UTC  APPLY  places=19 changed=14 page_sha256=752c001574b442d44bbc6db4cc11684cad070d614d94e51f21319860e654465b answers_sha256=92f44b92f1a35d54a48f2c16a04e5876d9a8c4fcbaea5aef3ccc20dec415a443 unknown_commands=0
2026-12-03 20:14:36 UTC  DONE  all conditions hold
2026-12-03 20:16:51 UTC  APPLY  places=19 changed=14 page_sha256=7ea3d617104e4abfdb6efe61b9599bb6d448508cc2ca9a5cd997e1ee936c4887 answers_sha256=92f44b92f1a35d54a48f2c16a04e5876d9a8c4fcbaea5aef3ccc20dec415a443 unknown_commands=0
2026-12-03 20:16:51 UTC  DONE  all conditions hold
2026-12-03 20:17:58 UTC  DONE  all conditions hold
```
