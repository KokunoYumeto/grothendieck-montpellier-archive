# How the run worked: R78_04_78_117

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_04_78_117

Page: cote 78, scan 117. Written by tools/done.py from out/progress.log, 2026-12-01 18:03:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:35 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 17:50:10 UTC  CROP  P01 P01_c01.jpg scan_box=912,218,1006,273 size=700x410
2026-12-01 17:50:11 UTC  CROP  P02 P02_c01.jpg scan_box=672,315,1110,395 size=700x128
2026-12-01 17:50:11 UTC  CROP  P06 P06_c01.jpg scan_box=1249,632,1399,697 size=700x303
2026-12-01 17:50:12 UTC  CROP  P07 P07_c01.jpg scan_box=1394,606,1668,721 size=700x294
2026-12-01 17:50:12 UTC  CROP  P08 P08_c01.jpg scan_box=433,723,727,828 size=700x250
2026-12-01 17:50:12 UTC  CROP  P09 P09_c01.jpg scan_box=988,803,1285,908 size=700x247
2026-12-01 17:50:13 UTC  CROP  P15 P15_c01.jpg scan_box=306,1341,510,1440 size=700x340
2026-12-01 17:50:13 UTC  CROP  P20 P20_c01.jpg scan_box=1268,1828,1400,1930 size=700x541
2026-12-01 17:50:36 UTC  READINGS  places=8 letters=15 seen_sha256=9927d83f3745875436ea20aa592f75c48f75bd3504932342cdad3749fc767091
2026-12-01 17:51:26 UTC  APPLY  places=8 changed=5 page_sha256=e68c5a0f903bb29f0c0d7121f3e08741b1fbd4a9841c82784752a98dbed117e9 answers_sha256=f8f10cc433e3af29cfcac550d7bc9997e8c282133571934a8871b1e6d39c4062 unknown_commands=0
2026-12-01 17:51:26 UTC  DONE  all conditions hold
2026-12-01 18:03:00 UTC  DONE  all conditions hold
2026-12-01 18:03:54 UTC  DONE  all conditions hold
```
