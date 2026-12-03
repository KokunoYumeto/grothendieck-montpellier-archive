# How the run worked: Q64_05_64_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_05_64_148

Page: cote 64, scan 148. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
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
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:56 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=9
2026-12-03 08:23:44 UTC  CROP  P01 P01_c01.jpg scan_box=298,67,384,133 size=700x537
2026-12-03 08:23:45 UTC  CROP  P03 P03_c01.jpg scan_box=522,386,672,483 size=700x453
2026-12-03 08:23:45 UTC  CROP  P04 P04_c01.jpg scan_box=680,660,875,774 size=700x409
2026-12-03 08:23:45 UTC  CROP  P04 P04_c02.jpg scan_box=536,768,854,888 size=700x264
2026-12-03 08:23:45 UTC  CROP  P04 P04_c03.jpg scan_box=559,917,911,1030 size=700x225
2026-12-03 08:23:45 UTC  CROP  P05 P05_c01.jpg scan_box=507,1208,761,1341 size=700x367
2026-12-03 08:23:45 UTC  CROP  P05 P05_c02.jpg scan_box=861,1206,1053,1334 size=700x467
2026-12-03 08:23:46 UTC  CROP  P06 P06_c01.jpg scan_box=1413,1459,1517,1551 size=700x619
2026-12-03 08:23:46 UTC  CROP  P08 P08_c01.jpg scan_box=637,1998,840,2099 size=700x348
2026-12-03 08:23:46 UTC  CROP  P09 P09_c01.jpg scan_box=633,2226,819,2342 size=700x437
2026-12-03 08:23:46 UTC  CROP  P09 P09_c02.jpg scan_box=882,2189,1104,2285 size=700x303
2026-12-03 08:23:46 UTC  CROP  P07 P07_c01.jpg scan_box=433,1608,507,1679 size=700x672
2026-12-03 08:24:18 UTC  READINGS  places=7 letters=14 seen_sha256=ceaff33385d8cf962aefcaa4e04cb3678d4d077c28dfd64a3a00fb7e1582af22
2026-12-03 08:24:47 UTC  CROP  P02 P02_c01.jpg scan_box=530,135,906,284 size=700x277 on=page.jpg
2026-12-03 08:25:17 UTC  APPLY  places=7 changed=1 page_sha256=f87ee1c209d17eb8cc16eb8eabd42f5f02da03728cba8e577c80bbb5de4609d4 answers_sha256=8df4bced417fb385b347e79702c6f927721b90525c33727cf8373ab3ee607d64 unknown_commands=0
2026-12-03 08:25:17 UTC  DONE  all conditions hold
```
