# How the run worked: Q157x5_15_157-5_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_15_157-5_077

Page: cote 157-5, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:09 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-03 15:59:05 UTC  CROP  P01 P01_c01.jpg scan_box=633,38,719,107 size=700x562
2026-12-03 15:59:05 UTC  CROP  P03 P03_c01.jpg scan_box=660,285,1031,382 size=700x183
2026-12-03 15:59:05 UTC  CROP  P03 P03_c02.jpg scan_box=1307,281,1426,385 size=700x612
2026-12-03 15:59:05 UTC  CROP  P03 P03_c03.jpg scan_box=1443,284,1545,377 size=700x638
2026-12-03 15:59:06 UTC  CROP  P06 P06_c01.jpg scan_box=1018,501,1234,619 size=700x382
2026-12-03 15:59:06 UTC  CROP  P08 P08_c01.jpg scan_box=486,865,691,977 size=700x382
2026-12-03 15:59:06 UTC  CROP  P09 P09_c01.jpg scan_box=1451,804,1548,860 size=700x404
2026-12-03 15:59:06 UTC  CROP  P12 P12_c01.jpg scan_box=1418,900,1490,975 size=672x700
2026-12-03 15:59:07 UTC  CROP  P13 P13_c01.jpg scan_box=313,1436,612,1535 size=700x232
2026-12-03 15:59:07 UTC  CROP  P17 P17_c01.jpg scan_box=1023,1879,1110,1942 size=700x507
2026-12-03 16:00:53 UTC  READINGS  places=8 letters=8 seen_sha256=ab89c479f2d8c7c4a20fae11a66131cce4e2b011db38d599c1570cdd913bc2c4
2026-12-03 16:05:44 UTC  CROP  X01 X01_c01.jpg scan_box=1089,911,1390,1007 size=700x223 on=G03
2026-12-03 16:06:26 UTC  APPLY  places=8 changed=9 page_sha256=aa617d6c80001123d84492ec8c8f002f74ad171ecb2eb44bc37ca25ac04afd92 answers_sha256=5989f1b02fe0f378365114e408ca5ffd76ca0808b759b5b4dcdd09739f7c9a1d unknown_commands=0
2026-12-03 16:06:27 UTC  DONE  all conditions hold
2026-12-03 16:24:05 UTC  DONE  all conditions hold
```
