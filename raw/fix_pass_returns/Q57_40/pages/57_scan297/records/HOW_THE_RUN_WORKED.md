# How the run worked: Q57_40_57_297

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_40_57_297

Page: cote 57, scan 297. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:55 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=8
2026-12-03 15:24:03 UTC  CROP  P01 P01_c01.jpg scan_box=376,93,759,208 size=700x210
2026-12-03 15:24:03 UTC  CROP  P02 P02_c01.jpg scan_box=631,263,1304,339 size=700x79
2026-12-03 15:24:03 UTC  CROP  P02 P02_c02.jpg scan_box=657,380,1066,458 size=700x133
2026-12-03 15:24:04 UTC  CROP  P02 P02_c03.jpg scan_box=866,326,1177,397 size=700x160
2026-12-03 15:24:04 UTC  CROP  P03 P03_c01.jpg scan_box=989,480,1312,593 size=700x245
2026-12-03 15:24:04 UTC  CROP  P03 P03_c02.jpg scan_box=1507,386,1855,524 size=700x278
2026-12-03 15:24:04 UTC  CROP  P03 P03_c03.jpg scan_box=622,642,793,725 size=700x340
2026-12-03 15:24:05 UTC  CROP  P04 P04_c01.jpg scan_box=584,867,1098,977 size=700x150
2026-12-03 15:24:05 UTC  CROP  P05 P05_c01.jpg scan_box=741,978,1181,1067 size=700x142
2026-12-03 15:24:05 UTC  CROP  P06 P06_c01.jpg scan_box=1599,901,1850,1175 size=641x700
2026-12-03 15:24:06 UTC  CROP  P07 P07_c01.jpg scan_box=676,1094,1288,1242 size=700x169
2026-12-03 15:24:06 UTC  CROP  P08 P08_c01.jpg scan_box=362,1337,779,1455 size=700x198
2026-12-03 15:24:06 UTC  CROP  P08 P08_c02.jpg scan_box=780,1302,1094,1446 size=700x321
2026-12-03 15:24:06 UTC  CROP  P08 P08_c03.jpg scan_box=582,1471,1135,1595 size=700x157
2026-12-03 15:25:13 UTC  READINGS  places=8 letters=16 seen_sha256=4caeb24ab144a5da3a11d482c7a13c73106ea246784f63f2735c52add46356f3
2026-12-03 15:28:48 UTC  APPLY  places=8 changed=5 page_sha256=4bacd39493e6ca2f37343764ae8f909bd78d837985b839f0f881a11cf2de6dc0 answers_sha256=5e242f05d9d47710ca997fd945c419a2b6de656be3c6307597b603bc9cc218fc unknown_commands=0
2026-12-03 15:28:48 UTC  DONE  all conditions hold
```
