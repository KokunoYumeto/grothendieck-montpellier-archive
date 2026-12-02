# How the run worked: Q62_12_62_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_12_62_023

Page: cote 62, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:33 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=10
2026-12-02 12:50:20 UTC  CROP  P01 P01_c01.jpg scan_box=633,64,923,156 size=700x222
2026-12-02 12:50:20 UTC  CROP  P02 P02_c01.jpg scan_box=280,299,435,364 size=700x294
2026-12-02 12:50:21 UTC  CROP  P03 P03_c01.jpg scan_box=1102,251,1644,420 size=700x218 on=page.jpg
2026-12-02 12:50:21 UTC  CROP  P04 P04_c01.jpg scan_box=824,475,1350,573 size=700x130
2026-12-02 12:50:21 UTC  CROP  P06 P06_c01.jpg scan_box=415,895,807,1043 size=700x264
2026-12-02 12:50:21 UTC  CROP  P07 P07_c01.jpg scan_box=559,1077,728,1191 size=700x472
2026-12-02 12:50:22 UTC  CROP  P08 P08_c01.jpg scan_box=559,1180,1179,1279 size=700x112
2026-12-02 12:50:22 UTC  CROP  P08 P08_c02.jpg scan_box=1239,1289,1565,1364 size=700x161
2026-12-02 12:50:22 UTC  CROP  P08 P08_c03.jpg scan_box=797,1355,1110,1426 size=700x159
2026-12-02 12:50:22 UTC  CROP  P10 P10_c01.jpg scan_box=153,1783,628,1888 size=700x155
2026-12-02 12:50:23 UTC  CROP  P11 P11_c01.jpg scan_box=81,481,345,708 size=700x602 on=G02
2026-12-02 12:51:48 UTC  READINGS  places=9 letters=16 seen_sha256=0c7b3c38f88ace2a0d9908d7a663450bc1bd5e352e473f2d74243fd0839eb232
2026-12-02 12:53:45 UTC  CROP  P08 P08_c04.jpg scan_box=745,1359,890,1508 size=681x700
2026-12-02 12:53:45 UTC  CROP  P08 P08_c05.jpg scan_box=728,1191,805,1247 size=700x509
2026-12-02 12:55:56 UTC  APPLY  places=9 changed=6 page_sha256=50184c8251624682b18c75e02536279e2da6a82158daba95c70cf3d07ecbd20e answers_sha256=0f83251e463768297363e15acc76660ef2ccd2f97b8872fe7d1f15623cbeeddb unknown_commands=0
2026-12-02 12:55:56 UTC  DONE  all conditions hold
2026-12-02 13:01:53 UTC  DONE  all conditions hold
2026-12-02 13:03:44 UTC  DONE  all conditions hold
```
