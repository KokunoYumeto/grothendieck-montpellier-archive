# How the run worked: Q157x2_78_157-2_392

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_78_157-2_392

Page: cote 157-2, scan 392. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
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
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:16:37 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 16:17:21 UTC  CROP  P01 P01_c01.jpg scan_box=675,33,751,93 size=700x553
2026-12-03 16:17:21 UTC  CROP  P05 P05_c01.jpg scan_box=1241,475,1311,557 size=598x700
2026-12-03 16:17:22 UTC  CROP  P08 P08_c01.jpg scan_box=697,722,913,807 size=700x275
2026-12-03 16:17:22 UTC  CROP  P08 P08_c02.jpg scan_box=1136,709,1408,831 size=700x314
2026-12-03 16:17:22 UTC  CROP  P08 P08_c03.jpg scan_box=1369,707,1593,801 size=700x294
2026-12-03 16:17:22 UTC  CROP  P09 P09_c01.jpg scan_box=736,927,1138,1036 size=700x190
2026-12-03 16:17:22 UTC  CROP  P11 P11_c01.jpg scan_box=747,1100,1279,1204 size=700x137
2026-12-03 16:17:23 UTC  CROP  P13 P13_c01.jpg scan_box=630,1502,769,1590 size=700x443
2026-12-03 16:17:23 UTC  CROP  P16 P16_c01.jpg scan_box=690,2142,1013,2236 size=700x204
2026-12-03 16:17:23 UTC  CROP  P17 P17_c01.jpg scan_box=984,2234,1061,2305 size=700x645
2026-12-03 16:19:06 UTC  READINGS  places=8 letters=8 seen_sha256=aedf8a496c28c8e5e16c58b78098839b162213313048a729f966f24ea3cb75c5
2026-12-03 16:21:33 UTC  APPLY  places=8 changed=6 page_sha256=e73bd03bf4af7f2173e1652c19c6f5830bf58075cb8424653a262040aef572b6 answers_sha256=b6ed719746fc83781075801ea52fefa238abbda78c160da75860617f996da2db unknown_commands=0
2026-12-03 16:21:33 UTC  DONE  all conditions hold
2026-12-03 16:22:54 UTC  DONE  all conditions hold
```
