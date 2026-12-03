# How the run worked: Q57_42_57_315

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_42_57_315

Page: cote 57, scan 315. Written by tools/done.py from out/progress.log, 2026-12-03 18:30:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:24:59 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=13
2026-12-03 18:25:39 UTC  CROP  P01 P01_c01.jpg scan_box=1228,74,1448,161 size=700x277
2026-12-03 18:25:39 UTC  CROP  P05 P05_c01.jpg scan_box=458,316,579,418 size=700x590
2026-12-03 18:25:39 UTC  CROP  P07 P07_c01.jpg scan_box=811,371,967,461 size=700x404
2026-12-03 18:25:39 UTC  CROP  P08 P08_c01.jpg scan_box=1078,349,1574,441 size=700x130
2026-12-03 18:25:39 UTC  CROP  P11 P11_c01.jpg scan_box=216,717,320,830 size=644x700
2026-12-03 18:25:40 UTC  CROP  P12 P12_c01.jpg scan_box=466,704,561,805 size=658x700
2026-12-03 18:25:40 UTC  CROP  P10 P10_c01.jpg scan_box=1045,495,1597,589 size=700x119
2026-12-03 18:25:40 UTC  CROP  X01 X01_c01.jpg scan_box=395,150,684,240 size=700x218 on=G01
2026-12-03 18:26:25 UTC  CROP  X01 X01_c02.jpg scan_box=741,327,810,387 size=700x609 on=G01
2026-12-03 18:27:05 UTC  READINGS  places=7 letters=12 seen_sha256=7be9908a62d466663d45bc87ea3d97fcbd5573380367ad608e10423b138dbfe2
2026-12-03 18:28:21 UTC  APPLY  places=7 changed=3 page_sha256=4227af98abe8788ad0df487550e60d092912be0f2bae0023c057d9439af5ec33 answers_sha256=691f5c311ad630c24aa5f485ca89a0605174cd54bfebec6e02d04e8a5bbc0e1a unknown_commands=0
2026-12-03 18:28:21 UTC  DONE  all conditions hold
2026-12-03 18:30:14 UTC  DONE  all conditions hold
```
