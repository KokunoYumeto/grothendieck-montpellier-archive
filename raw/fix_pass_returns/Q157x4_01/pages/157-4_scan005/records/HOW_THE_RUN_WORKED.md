# How the run worked: Q157x4_01_157-4_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_01_157-4_005

Page: cote 157-4, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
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
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:29 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-03 16:03:34 UTC  CROP  P01 P01_c01.jpg scan_box=733,227,844,312 size=700x536
2026-12-03 16:03:34 UTC  CROP  P02 P02_c01.jpg scan_box=1098,338,1235,404 size=700x337
2026-12-03 16:03:34 UTC  CROP  P03 P03_c01.jpg scan_box=1031,408,1137,497 size=700x588
2026-12-03 16:03:35 UTC  CROP  P05 P05_c01.jpg scan_box=470,762,744,867 size=700x268
2026-12-03 16:03:35 UTC  CROP  P05 P05_c02.jpg scan_box=1248,795,1446,876 size=700x286
2026-12-03 16:03:35 UTC  CROP  P05 P05_c03.jpg scan_box=1022,929,1398,1080 size=700x281
2026-12-03 16:03:35 UTC  CROP  P06 P06_c01.jpg scan_box=509,1166,842,1312 size=700x307
2026-12-03 16:03:35 UTC  CROP  P06 P06_c02.jpg scan_box=937,1096,1432,1263 size=700x236
2026-12-03 16:03:36 UTC  CROP  P07 P07_c01.jpg scan_box=889,1288,1115,1383 size=700x294
2026-12-03 16:03:36 UTC  CROP  P08 P08_c01.jpg scan_box=932,1430,1187,1532 size=700x280
2026-12-03 16:03:36 UTC  CROP  P08 P08_c02.jpg scan_box=503,1589,828,1752 size=700x351
2026-12-03 16:03:36 UTC  CROP  P08 P08_c03.jpg scan_box=1004,1529,1306,1722 size=700x447
2026-12-03 16:03:36 UTC  CROP  P10 P10_c01.jpg scan_box=462,2133,535,2214 size=631x700
2026-12-03 16:05:41 UTC  READINGS  places=8 letters=8 seen_sha256=246aeef13c02e02e2c9f04b8d2ff7c418c3aaeb37831154658b0350eaf1c8b4c
2026-12-03 16:09:50 UTC  APPLY  places=8 changed=5 page_sha256=38d3b1c8ae025affae8f3884fc2140a3b7258922d2636e533744584bc4ab6033 answers_sha256=1c40cf32e0b8ac2f5723546be7ae30825617b762f324394659ec3a190c4e7cec unknown_commands=0
2026-12-03 16:09:50 UTC  DONE  all conditions hold
2026-12-03 16:31:28 UTC  DONE  all conditions hold
```
