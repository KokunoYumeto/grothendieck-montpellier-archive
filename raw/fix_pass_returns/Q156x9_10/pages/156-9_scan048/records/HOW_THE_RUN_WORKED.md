# How the run worked: Q156x9_10_156-9_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_10_156-9_048

Page: cote 156-9, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 14:55:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:01 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=12
2026-12-03 14:53:07 UTC  CROP  P01 P01_c01.jpg scan_box=1239,59,1652,208 size=700x253
2026-12-03 14:53:08 UTC  CROP  P02 P02_c01.jpg scan_box=974,215,1260,298 size=700x203
2026-12-03 14:53:08 UTC  CROP  P03 P03_c01.jpg scan_box=1306,212,1493,292 size=700x299
2026-12-03 14:53:08 UTC  CROP  P04 P04_c01.jpg scan_box=979,310,1100,407 size=700x561
2026-12-03 14:53:08 UTC  CROP  P04 P04_c02.jpg scan_box=1123,401,1609,504 size=700x148
2026-12-03 14:53:08 UTC  CROP  P05 P05_c01.jpg scan_box=271,580,796,674 size=700x125
2026-12-03 14:53:08 UTC  CROP  P06 P06_c01.jpg scan_box=803,714,911,790 size=700x493
2026-12-03 14:53:09 UTC  CROP  P07 P07_c01.jpg scan_box=703,1292,868,1386 size=700x399
2026-12-03 14:53:09 UTC  CROP  P08 P08_c01.jpg scan_box=1260,1391,1588,1517 size=700x269
2026-12-03 14:53:09 UTC  CROP  P09 P09_c01.jpg scan_box=627,1984,729,2054 size=700x480
2026-12-03 14:53:09 UTC  CROP  P10 P10_c01.jpg scan_box=1414,1948,1660,2057 size=700x310
2026-12-03 14:53:09 UTC  CROP  P11 P11_c01.jpg scan_box=1099,2039,1369,2132 size=700x241
2026-12-03 14:53:10 UTC  CROP  P12 P12_c01.jpg scan_box=848,2124,967,2191 size=700x394
2026-12-03 14:53:53 UTC  READINGS  places=10 letters=18 seen_sha256=022f488d08137ffd814fba8ad23c202dcc01dbc7a45506d66fd582732954627b
2026-12-03 14:54:46 UTC  CROP  P09 P09_c02.jpg scan_box=735,1978,966,2056 size=700x236
2026-12-03 14:55:36 UTC  APPLY  places=10 changed=8 page_sha256=0ffcca695fb995607e2ec323fd204a9ae540624c0c0ec2f28ded1bd0f92ddc3d answers_sha256=b11ee13496c008bbace08cd4c90e9f08ac54d87ddf338f2a3f3adabdec62eaeb unknown_commands=0
2026-12-03 14:55:36 UTC  DONE  all conditions hold
```
