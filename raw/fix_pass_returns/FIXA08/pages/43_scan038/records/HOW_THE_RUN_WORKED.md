# How the run worked: FIXA08_43_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_038

Page: cote 43, scan 38. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 4 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:11:03 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=0
2026-12-01 11:11:20 UTC  CROP  P01 P01_c01.jpg scan_box=380,54,894,139 size=700x116
2026-12-01 11:11:21 UTC  CROP  P02 P02_c01.jpg scan_box=1274,83,1541,153 size=700x184
2026-12-01 11:11:21 UTC  CROP  P03 P03_c01.jpg scan_box=714,115,944,205 size=700x274
2026-12-01 11:11:22 UTC  CROP  P04 P04_c01.jpg scan_box=827,176,925,274 size=700x700
2026-12-01 11:11:22 UTC  CROP  P04 P04_c02.jpg scan_box=913,182,1113,279 size=700x340
2026-12-01 11:11:33 UTC  READINGS  places=4 letters=7 seen_sha256=8816d8cac39cdff9597db199d4e643bccd43ff5b59e50658e6f555fdc229b902
2026-12-01 11:11:44 UTC  APPLY  places=4 changed=4 page_sha256=3a2b30182fe91465e4f0b6b0a440450ab3df43ebee9aab601b966e3eaabf35dc answers_sha256=7bddf5f0ed824748cb01c98c7da2a3bdcd063f9ea0f737cefa8791c3572f712e unknown_commands=0
2026-12-01 11:11:55 UTC  DONE  all conditions hold
2026-12-01 11:23:22 UTC  DONE  all conditions hold
```
