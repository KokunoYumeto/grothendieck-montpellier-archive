# How the run worked: Q157x4_71_157-4_358

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_71_157-4_358

Page: cote 157-4, scan 358. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:51 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=21
2026-12-03 16:01:32 UTC  CROP  P01 P01_c01.jpg scan_box=1210,185,1538,262 size=700x164
2026-12-03 16:01:32 UTC  CROP  P02 P02_c01.jpg scan_box=240,283,679,382 size=700x158
2026-12-03 16:01:32 UTC  CROP  P03 P03_c01.jpg scan_box=1317,261,1431,356 size=700x583
2026-12-03 16:01:33 UTC  CROP  P04 P04_c01.jpg scan_box=250,388,465,468 size=700x260
2026-12-03 16:01:33 UTC  CROP  P05 P05_c01.jpg scan_box=264,473,861,590 size=700x137
2026-12-03 16:01:33 UTC  CROP  P10 P10_c01.jpg scan_box=1203,934,1324,1017 size=700x480
2026-12-03 16:01:33 UTC  CROP  P15 P15_c01.jpg scan_box=607,1502,798,1593 size=700x334
2026-12-03 16:01:33 UTC  CROP  P16 P16_c01.jpg scan_box=884,1584,1075,1677 size=700x341
2026-12-03 16:01:34 UTC  CROP  P21 P21_c01.jpg scan_box=1332,2261,1422,2335 size=700x576
2026-12-03 16:03:07 UTC  READINGS  places=7 letters=7 seen_sha256=a23f501969111307852d9225c7a08ee3b432af375f3ff3dbf6b9544eddd011b5
2026-12-03 16:05:42 UTC  APPLY  places=7 changed=6 page_sha256=d2377266b7b48458ab4d3d78e52d7b1fe3ad83992c410f9ae32680a9776afb09 answers_sha256=f4f2e01fbfe76d083b75d1567f4289d5faf9789ffb61225e8a1b455eefea218c unknown_commands=0
2026-12-03 16:05:42 UTC  DONE  all conditions hold
2026-12-03 16:06:19 UTC  DONE  all conditions hold
```
