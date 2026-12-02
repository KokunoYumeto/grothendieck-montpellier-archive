# How the run worked: Q135_06_135_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_06_135_038

Page: cote 135, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:16 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=6
2026-12-02 08:54:21 UTC  CROP  P01 P01_c01.jpg scan_box=515,394,938,608 size=700x354
2026-12-02 08:54:21 UTC  CROP  P01 P01_c02.jpg scan_box=878,514,1302,795 size=700x464
2026-12-02 08:54:21 UTC  CROP  P01 P01_c03.jpg scan_box=637,916,1088,1168 size=700x391
2026-12-02 08:54:21 UTC  CROP  P02 P02_c01.jpg scan_box=139,890,380,1164 size=616x700
2026-12-02 08:54:21 UTC  CROP  P03 P03_c01.jpg scan_box=448,1002,584,1099 size=700x499
2026-12-02 08:54:21 UTC  CROP  P04 P04_c01.jpg scan_box=452,1006,585,1100 size=700x495 on=G01
2026-12-02 08:54:22 UTC  CROP  P05 P05_c01.jpg scan_box=1165,859,1371,1138 size=517x700 on=G01
2026-12-02 08:54:22 UTC  CROP  P06 P06_c01.jpg scan_box=524,1395,1076,1486 size=700x115
2026-12-02 08:54:22 UTC  CROP  P06 P06_c02.jpg scan_box=962,1994,1561,2075 size=700x95
2026-12-02 08:55:36 UTC  CROP  P04 P04_c02.jpg scan_box=628,914,1085,1164 size=700x383 on=G01
2026-12-02 08:56:10 UTC  READINGS  places=6 letters=12 seen_sha256=e17b51288866c040861791c166f726f408e0483dc1af264af57693295b9a0551
2026-12-02 08:58:11 UTC  APPLY  places=6 changed=3 page_sha256=4b638f26b701995c5952b68ee2100628d984f13363f4cb2391431e64c7b8870c answers_sha256=ccc943405b717ac8c0e14ad1efd4558d58d8117e10f0f99781d2e3f84bf5e4b5 unknown_commands=0
2026-12-02 08:58:11 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
