# How the run worked: Q157x5a_19_157-5_623

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_19_157-5_623

Page: cote 157-5, scan 623. Written by tools/done.py from out/progress.log, 2026-12-03 16:19:52 UTC.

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
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:40 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-03 16:02:45 UTC  CROP  P01 P01_c01.jpg scan_box=614,96,874,238 size=700x382
2026-12-03 16:02:46 UTC  CROP  P01 P01_c02.jpg scan_box=626,230,889,331 size=700x269
2026-12-03 16:02:46 UTC  CROP  P03 P03_c01.jpg scan_box=977,691,1108,779 size=700x470
2026-12-03 16:02:46 UTC  CROP  P05 P05_c01.jpg scan_box=243,1038,359,1129 size=700x549
2026-12-03 16:02:46 UTC  CROP  P07 P07_c01.jpg scan_box=446,1273,557,1360 size=700x549
2026-12-03 16:02:47 UTC  CROP  P08 P08_c01.jpg scan_box=784,1590,1138,1709 size=700x235
2026-12-03 16:02:47 UTC  CROP  P09 P09_c01.jpg scan_box=1357,1663,1505,1757 size=700x445
2026-12-03 16:02:47 UTC  CROP  P10 P10_c01.jpg scan_box=675,1784,882,1902 size=700x399
2026-12-03 16:02:47 UTC  CROP  P12 P12_c01.jpg scan_box=365,2258,538,2337 size=700x320
2026-12-03 16:02:47 UTC  CROP  P12 P12_c02.jpg scan_box=930,2182,1316,2296 size=700x207
2026-12-03 16:02:48 UTC  CROP  P12 P12_c03.jpg scan_box=1380,2177,1592,2279 size=700x337
2026-12-03 16:04:31 UTC  READINGS  places=8 letters=8 seen_sha256=6fed521480ead4d2dfcf5e0f160efb1e642da359e2fc7b3e2ce4abe702c26c82
2026-12-03 16:07:11 UTC  APPLY  places=8 changed=5 page_sha256=f6b017df1679caf0bd02cab8eded56ba2a1755a194e764c59182a4980b2c2abc answers_sha256=0362a252f33dc4e0adfceaf5ce06699e75e06ea6f8f02300845e88a640ba1c89 unknown_commands=0
2026-12-03 16:07:11 UTC  DONE  all conditions hold
2026-12-03 16:19:52 UTC  DONE  all conditions hold
```
