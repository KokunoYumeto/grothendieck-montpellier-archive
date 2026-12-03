# How the run worked: Q157x4_69_157-4_344

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_69_157-4_344

Page: cote 157-4, scan 344. Written by tools/done.py from out/progress.log, 2026-12-03 17:40:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P05 (none (G02 x0.66)).

## The log

```
2026-12-03 16:55:32 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 16:56:15 UTC  CROP  P01 P01_c01.jpg scan_box=725,43,814,106 size=700x496
2026-12-03 16:56:16 UTC  CROP  P02 P02_c01.jpg scan_box=691,373,986,457 size=700x199
2026-12-03 16:56:16 UTC  CROP  P03 P03_c01.jpg scan_box=717,516,963,607 size=700x259
2026-12-03 16:56:16 UTC  CROP  P04 P04_c01.jpg scan_box=279,634,535,733 size=700x271
2026-12-03 16:56:17 UTC  CROP  P09 P09_c01.jpg scan_box=299,1462,736,1606 size=700x231
2026-12-03 16:56:17 UTC  CROP  P09 P09_c02.jpg scan_box=761,1443,1016,1526 size=700x228
2026-12-03 16:56:17 UTC  CROP  P13 P13_c01.jpg scan_box=1116,1948,1330,2038 size=700x294
2026-12-03 16:56:17 UTC  CROP  P15 P15_c01.jpg scan_box=725,2219,897,2311 size=700x374
2026-12-03 16:57:20 UTC  READINGS  places=8 letters=8 seen_sha256=caa4b0043c95344482b3f2627af818d7afa1fa34863d045eb30bf5679644d4bd
2026-12-03 16:58:26 UTC  CROP  P13 P13_c02.jpg scan_box=867,1936,1333,2043 size=700x161
2026-12-03 16:58:26 UTC  CROP  P15 P15_c02.jpg scan_box=1315,792,1585,880 size=700x228 on=G02
2026-12-03 16:59:24 UTC  APPLY  places=8 changed=7 page_sha256=0a82e1d7835e1aaf53b377728153080175c1cb7ba54b904201e7be0106c975f1 answers_sha256=c204e22934884dad5e34fb73969f0ace0e366f0e9f8226b9cdeb71929d14ac7c unknown_commands=0
2026-12-03 16:59:24 UTC  DONE  all conditions hold
2026-12-03 17:02:40 UTC  APPLY  places=8 changed=7 page_sha256=6f89a20e85e8886cf2cd18a5e71516a1974d96fc1520ef96518aa60e83c8e16b answers_sha256=b199256c4821cb7079ed3cb2fcab258f3de33556aeb16f98b41807a7dcb20e52 unknown_commands=0
2026-12-03 17:02:40 UTC  DONE  all conditions hold
2026-12-03 17:25:28 UTC  CROP  X01 X01_c01.jpg scan_box=797,1600,894,1677 size=700x556 on=G03
2026-12-03 17:25:28 UTC  CROP  X02 X02_c01.jpg scan_box=713,1711,808,1779 size=700x501 on=G04
2026-12-03 17:25:28 UTC  CROP  X03 X03_c01.jpg scan_box=1402,2193,1505,2264 size=700x483 on=G04
2026-12-03 17:27:10 UTC  APPLY  places=8 changed=10 page_sha256=640cb44314db5b95d2dd6a02ba12b5a73e08f75f0b3fdbbaa8beff9f05593909 answers_sha256=b199256c4821cb7079ed3cb2fcab258f3de33556aeb16f98b41807a7dcb20e52 unknown_commands=0
2026-12-03 17:27:10 UTC  DONE  all conditions hold
2026-12-03 17:40:32 UTC  DONE  all conditions hold
```
