# How the run worked: Q157x1_24_157-1_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_24_157-1_118

Page: cote 157-1, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:53 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=15
2026-12-03 20:40:59 UTC  CROP  P01 P01_c01.jpg scan_box=1090,59,1374,154 size=700x234
2026-12-03 20:40:59 UTC  CROP  P02 P02_c01.jpg scan_box=664,156,735,213 size=700x562
2026-12-03 20:41:00 UTC  CROP  P03 P03_c01.jpg scan_box=225,248,650,323 size=700x124
2026-12-03 20:41:00 UTC  CROP  P04 P04_c01.jpg scan_box=729,226,837,317 size=700x590
2026-12-03 20:41:00 UTC  CROP  P04 P04_c02.jpg scan_box=992,225,1185,310 size=700x308
2026-12-03 20:41:00 UTC  CROP  P04 P04_c03.jpg scan_box=1221,222,1375,313 size=700x414
2026-12-03 20:41:00 UTC  CROP  P05 P05_c01.jpg scan_box=803,310,865,381 size=611x700
2026-12-03 20:41:00 UTC  CROP  P06 P06_c01.jpg scan_box=233,429,488,511 size=700x225
2026-12-03 20:41:01 UTC  CROP  P07 P07_c01.jpg scan_box=237,965,319,1075 size=522x700
2026-12-03 20:41:01 UTC  CROP  P10 P10_c01.jpg scan_box=244,1598,480,1690 size=700x273
2026-12-03 20:41:01 UTC  CROP  P12 P12_c01.jpg scan_box=996,1929,1354,2025 size=700x188
2026-12-03 20:41:01 UTC  CROP  P15 P15_c01.jpg scan_box=678,2302,1001,2358 size=700x121
2026-12-03 20:42:08 UTC  CROP  P08 P08_c01.jpg scan_box=757,951,1012,1056 size=700x288
2026-12-03 20:42:09 UTC  READINGS  places=10 letters=10 seen_sha256=2e8212d4465f4d337a749769b9869bd7921d338301f4083e73180012e0497452
2026-12-03 20:44:40 UTC  APPLY  places=10 changed=8 page_sha256=7b8e17be66c2291c0188e48ff499370ea35878334a343301626fd4e918951b97 answers_sha256=855048b32366de714a5e98ecd61ed898f6a8b4d50d91f2f02b3d2d9de93b09e9 unknown_commands=0
2026-12-03 20:44:40 UTC  DONE  all conditions hold
```
