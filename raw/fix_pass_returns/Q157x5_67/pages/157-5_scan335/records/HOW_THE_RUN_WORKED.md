# How the run worked: Q157x5_67_157-5_335

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_67_157-5_335

Page: cote 157-5, scan 335. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:30 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 16:05:46 UTC  CROP  P01 P01_c01.jpg scan_box=240,117,322,185 size=700x580
2026-12-03 16:05:46 UTC  CROP  P02 P02_c01.jpg scan_box=726,223,880,278 size=700x250
2026-12-03 16:05:47 UTC  CROP  P03 P03_c01.jpg scan_box=282,297,631,425 size=700x257
2026-12-03 16:05:47 UTC  CROP  P04 P04_c01.jpg scan_box=965,638,1165,708 size=700x245
2026-12-03 16:05:47 UTC  CROP  P05 P05_c01.jpg scan_box=491,921,724,1028 size=700x321
2026-12-03 16:05:47 UTC  CROP  P06 P06_c01.jpg scan_box=1028,893,1146,1006 size=700x670
2026-12-03 16:05:48 UTC  CROP  P15 P15_c01.jpg scan_box=1371,1774,1634,1871 size=700x258 on=G05
2026-12-03 16:05:48 UTC  CROP  P18 P18_c01.jpg scan_box=59,1096,459,1547 size=621x700 on=page.jpg
2026-12-03 16:06:33 UTC  CROP  P05 P05_c02.jpg scan_box=387,931,673,1052 size=700x296
2026-12-03 16:06:33 UTC  CROP  P18 P18_c02.jpg scan_box=151,430,735,969 size=700x646 on=page.jpg
2026-12-03 16:06:33 UTC  CROP  P18 P18_c03.jpg scan_box=43,825,655,1336 size=700x584 on=page.jpg
2026-12-03 16:06:33 UTC  CROP  P18 P18_c04.jpg scan_box=11,1415,379,2002 size=439x700 on=page.jpg
2026-12-03 16:07:34 UTC  READINGS  places=8 letters=8 seen_sha256=7b8cc787578ec645d3bc332cfc3d148a3f8fc32bc631d4efe6a3fd49afa465ba
2026-12-03 16:10:23 UTC  APPLY  places=8 changed=6 page_sha256=bacaab5095263fc800c65a1fb1b00e33012067c72133c7dd8aeccf971c203bbd answers_sha256=505d03206149351ef43b35683ae58269841ee7abd108831b50a98a0e2efd48c0 unknown_commands=0
2026-12-03 16:10:23 UTC  DONE  all conditions hold
2026-12-03 16:31:08 UTC  DONE  all conditions hold
```
