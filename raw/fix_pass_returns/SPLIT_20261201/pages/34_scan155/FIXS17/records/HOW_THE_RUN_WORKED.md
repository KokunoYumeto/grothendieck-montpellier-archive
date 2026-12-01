# How the run worked: FIXS17_34_155

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_155

Page: cote 34, scan 155. Written by tools/done.py from out/progress.log, 2026-12-01 15:20:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:18:50 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=11
2026-12-01 15:19:08 UTC  CROP  P03 P03_c01.jpg scan_box=465,306,851,374 size=700x123
2026-12-01 15:19:08 UTC  CROP  P04 P04_c01.jpg scan_box=1395,286,1657,364 size=700x208
2026-12-01 15:19:08 UTC  CROP  P04 P04_c02.jpg scan_box=269,373,373,435 size=700x417
2026-12-01 15:19:09 UTC  CROP  P10 P10_c01.jpg scan_box=376,869,538,944 size=700x324
2026-12-01 15:19:09 UTC  CROP  P13 P13_c01.jpg scan_box=540,934,676,1005 size=700x365
2026-12-01 15:19:09 UTC  CROP  P17 P17_c01.jpg scan_box=1470,1110,1637,1217 size=700x449
2026-12-01 15:19:09 UTC  CROP  P19 P19_c01.jpg scan_box=798,1218,1024,1333 size=700x356
2026-12-01 15:19:09 UTC  CROP  P21 P21_c01.jpg scan_box=757,1640,1133,1744 size=700x194
2026-12-01 15:19:09 UTC  CROP  P23 P23_c01.jpg scan_box=1403,1730,1603,1797 size=700x234
2026-12-01 15:19:09 UTC  CROP  P25 P25_c01.jpg scan_box=1348,1864,1616,1933 size=700x180
2026-12-01 15:19:09 UTC  CROP  P26 P26_c01.jpg scan_box=531,1997,733,2070 size=700x253
2026-12-01 15:19:09 UTC  CROP  P27 P27_c01.jpg scan_box=1028,1946,1151,2014 size=700x387
2026-12-01 15:19:24 UTC  CROP  P27 P27_c02.jpg scan_box=1044,1970,1138,2073 size=639x700
2026-12-01 15:19:24 UTC  CROP  P03 P03_c02.jpg scan_box=481,316,661,363 size=700x183
2026-12-01 15:19:37 UTC  READINGS  places=11 letters=22 seen_sha256=4b22a989c44c0aafe63df9f28d7538b080462a853551442a4c7afd8934562e3a
2026-12-01 15:20:18 UTC  APPLY  places=11 changed=2 page_sha256=2d830ac4090c94322d2952c50e4d325c01eb550a93afe68993179f9918be0fdd answers_sha256=3460787e6ddfd3285f1f56ad8c91628c5f6d237d9420639321fe20e128e414b9 unknown_commands=0
2026-12-01 15:20:20 UTC  DONE  all conditions hold
```
