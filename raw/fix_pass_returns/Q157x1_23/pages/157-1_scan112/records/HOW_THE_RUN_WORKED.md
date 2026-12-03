# How the run worked: Q157x1_23_157-1_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_23_157-1_112

Page: cote 157-1, scan 112. Written by tools/done.py from out/progress.log, 2026-12-03 15:38:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:39 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=17
2026-12-03 15:30:18 UTC  CROP  P02 P02_c01.jpg scan_box=691,237,954,333 size=700x256
2026-12-03 15:30:18 UTC  CROP  P03 P03_c01.jpg scan_box=989,293,1172,373 size=700x306
2026-12-03 15:30:19 UTC  CROP  P06 P06_c01.jpg scan_box=1402,484,1642,599 size=700x335
2026-12-03 15:30:19 UTC  CROP  P11 P11_c01.jpg scan_box=103,646,248,1038 size=259x700 on=page.jpg
2026-12-03 15:30:19 UTC  CROP  P12 P12_c01.jpg scan_box=255,1487,681,1619 size=700x217
2026-12-03 15:30:20 UTC  CROP  P13 P13_c01.jpg scan_box=750,1582,923,1660 size=700x316
2026-12-03 15:30:20 UTC  CROP  P15 P15_c01.jpg scan_box=1426,1747,1528,1845 size=700x673
2026-12-03 15:30:20 UTC  CROP  P16 P16_c01.jpg scan_box=886,1833,970,1931 size=600x700
2026-12-03 15:30:21 UTC  CROP  P19 P19_c01.jpg scan_box=131,1824,560,2191 size=700x599 on=page.jpg
2026-12-03 15:31:23 UTC  CROP  P11 P11_c02.jpg scan_box=1345,1164,1642,1226 size=700x146
2026-12-03 15:31:24 UTC  CROP  P19 P19_c02.jpg scan_box=192,1542,641,1960 size=700x652
2026-12-03 15:32:12 UTC  READINGS  places=9 letters=9 seen_sha256=2b457a18389a21c095aa733bc41a3547d71b072d82612c87ead959364f95b6d6
2026-12-03 15:33:44 UTC  CROP  P12 P12_c02.jpg scan_box=229,1586,736,1684 size=700x135
2026-12-03 15:35:01 UTC  CROP  X01 X01_c01.jpg scan_box=842,2066,1430,2182 size=700x138 on=G05
2026-12-03 15:38:12 UTC  APPLY  places=9 changed=6 page_sha256=8f870f7c7f73edd6f7e0e3223c2f1ee7cd8a6aef20a1b8f6d6fd6ed2eb3ad444 answers_sha256=19aef50f08dce10dba40b5097d73dcbcfc1dd866510e0f99014e6c5dfdf4be9c unknown_commands=0
2026-12-03 15:38:12 UTC  DONE  all conditions hold
```
