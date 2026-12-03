# How the run worked: Q157x2_64_157-2_319

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_64_157-2_319

Page: cote 157-2, scan 319. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:10 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=13
2026-12-03 15:29:01 UTC  CROP  P03 P03_c01.jpg scan_box=1407,260,1645,345 size=700x250
2026-12-03 15:29:01 UTC  CROP  P04 P04_c01.jpg scan_box=658,508,798,601 size=700x465
2026-12-03 15:29:02 UTC  CROP  P05 P05_c01.jpg scan_box=1033,592,1234,666 size=700x258
2026-12-03 15:29:02 UTC  CROP  P06 P06_c01.jpg scan_box=1239,765,1342,829 size=700x435
2026-12-03 15:29:02 UTC  CROP  P07 P07_c01.jpg scan_box=606,1349,978,1421 size=700x135
2026-12-03 15:29:02 UTC  CROP  P07 P07_c02.jpg scan_box=946,1317,1292,1415 size=700x198
2026-12-03 15:29:03 UTC  CROP  P07 P07_c03.jpg scan_box=1232,1297,1644,1389 size=700x156
2026-12-03 15:29:03 UTC  CROP  P09 P09_c01.jpg scan_box=766,1471,876,1534 size=700x401
2026-12-03 15:29:03 UTC  CROP  P10 P10_c01.jpg scan_box=1142,1431,1327,1514 size=700x314
2026-12-03 15:29:04 UTC  CROP  P10 P10_c02.jpg scan_box=1443,1421,1672,1497 size=700x232
2026-12-03 15:29:04 UTC  CROP  P13 P13_c01.jpg scan_box=1405,2202,1496,2274 size=700x554
2026-12-03 15:30:53 UTC  READINGS  places=8 letters=8 seen_sha256=d77c82cdfe6fce217fd83f9b354f4e55ee4fa0b82fdc50f86c40413862c2051d
2026-12-03 15:33:05 UTC  APPLY  places=8 changed=6 page_sha256=5b2d7c1f04691867c8e7cfed6b738d7f342f9c50e84bc008429ac771f7369d84 answers_sha256=24259bdcd298b29252248e8fc1870023a8c85d4a366fd63f4b8f14a3260171cc unknown_commands=0
2026-12-03 15:33:05 UTC  DONE  all conditions hold
```
