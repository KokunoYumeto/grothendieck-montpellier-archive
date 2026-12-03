# How the run worked: Q157x3_05_157-3_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_05_157-3_026

Page: cote 157-3, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 16:17:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:02 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=13
2026-12-03 16:07:26 UTC  CROP  P02 P02_c01.jpg scan_box=410,419,591,500 size=700x313
2026-12-03 16:07:26 UTC  CROP  P03 P03_c01.jpg scan_box=653,620,786,680 size=700x316
2026-12-03 16:07:27 UTC  CROP  P05 P05_c01.jpg scan_box=454,1343,614,1425 size=700x359
2026-12-03 16:07:27 UTC  CROP  P06 P06_c01.jpg scan_box=699,1306,787,1411 size=587x700
2026-12-03 16:07:27 UTC  CROP  P07 P07_c01.jpg scan_box=437,1428,584,1509 size=700x386
2026-12-03 16:07:27 UTC  CROP  P08 P08_c01.jpg scan_box=253,1485,821,1620 size=700x166
2026-12-03 16:07:28 UTC  CROP  P09 P09_c01.jpg scan_box=860,1533,998,1608 size=700x380
2026-12-03 16:07:28 UTC  CROP  P11 P11_c01.jpg scan_box=1163,1571,1446,1671 size=700x247 on=G03
2026-12-03 16:07:28 UTC  CROP  P13 P13_c01.jpg scan_box=764,1794,898,1937 size=656x700
2026-12-03 16:07:29 UTC  CROP  P13 P13_c02.jpg scan_box=543,1919,698,2021 size=700x461
2026-12-03 16:07:29 UTC  CROP  P13 P13_c03.jpg scan_box=755,1999,1067,2181 size=700x408
2026-12-03 16:09:28 UTC  CROP  P13 P13_c04.jpg scan_box=472,1240,573,1327 size=700x603 on=G02
2026-12-03 16:10:16 UTC  READINGS  places=9 letters=9 seen_sha256=606bef3ceeee598a6177e0a56d2b045e00fc07068bec6ad714b37a4ed8235141
2026-12-03 16:16:13 UTC  APPLY  places=9 changed=8 page_sha256=9373bcb524021a32a6ed5b0d1bd5e637bda05607b2e2c33595ff0d641de63c06 answers_sha256=27b7cc288a5296b66bde29cf72d649053f8a19ebe2a8a037e89b57cc8eec1850 unknown_commands=0
2026-12-03 16:16:13 UTC  DONE-NOT-YET  1 missing
2026-12-03 16:16:20 UTC  CROP  X01 X01_c01.jpg scan_box=1200,421,1560,515 size=700x183 on=G01
2026-12-03 16:16:54 UTC  APPLY  places=9 changed=8 page_sha256=9373bcb524021a32a6ed5b0d1bd5e637bda05607b2e2c33595ff0d641de63c06 answers_sha256=27b7cc288a5296b66bde29cf72d649053f8a19ebe2a8a037e89b57cc8eec1850 unknown_commands=0
2026-12-03 16:16:54 UTC  DONE  all conditions hold
2026-12-03 16:17:11 UTC  DONE  all conditions hold
```
