# How the run worked: Q157x4_66_157-4_333

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_66_157-4_333

Page: cote 157-4, scan 333. Written by tools/done.py from out/progress.log, 2026-12-03 16:09:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:26 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=18
2026-12-03 16:02:40 UTC  CROP  P01 P01_c01.jpg scan_box=242,118,357,195 size=700x469
2026-12-03 16:02:40 UTC  CROP  P03 P03_c01.jpg scan_box=640,287,1103,385 size=700x148
2026-12-03 16:02:40 UTC  CROP  P03 P03_c02.jpg scan_box=807,439,921,536 size=700x596
2026-12-03 16:02:41 UTC  CROP  P05 P05_c01.jpg scan_box=258,813,721,924 size=700x168
2026-12-03 16:02:41 UTC  CROP  P09 P09_c01.jpg scan_box=255,1226,750,1387 size=700x228
2026-12-03 16:02:41 UTC  CROP  P10 P10_c01.jpg scan_box=960,1191,1435,1306 size=700x169
2026-12-03 16:02:41 UTC  CROP  P17 P17_c01.jpg scan_box=1327,2110,1430,2202 size=700x625
2026-12-03 16:02:41 UTC  CROP  P19 P19_c01.jpg scan_box=1119,292,1654,694 size=700x526 on=G03
2026-12-03 16:02:42 UTC  CROP  P10 P10_c02.jpg scan_box=554,1319,820,1415 size=700x253
2026-12-03 16:04:26 UTC  READINGS  places=7 letters=7 seen_sha256=0794ce313cda178318e3d6a404d548bf02953bc5877400012627ad42a947543f
2026-12-03 16:06:15 UTC  CROP  X01 X01_c01.jpg scan_box=1303,2195,1441,2270 size=700x380 on=G06
2026-12-03 16:08:14 UTC  APPLY  places=7 changed=8 page_sha256=95936a1953226ba4ae25c513122760d5a1cff9ce425a349d2cd687f229f3452e answers_sha256=7dc799a193246ce432078886a6bc5374b111ddcb842f27254598bebb1d72f594 unknown_commands=0
2026-12-03 16:08:14 UTC  DONE  all conditions hold
2026-12-03 16:09:03 UTC  APPLY  places=7 changed=8 page_sha256=f6cea419b5b28b28baa0dee0ec4fb498a0e4fd5bf0cbf38c48d7a05df8d9eae2 answers_sha256=7dc799a193246ce432078886a6bc5374b111ddcb842f27254598bebb1d72f594 unknown_commands=0
2026-12-03 16:09:03 UTC  DONE  all conditions hold
2026-12-03 16:09:37 UTC  DONE  all conditions hold
```
