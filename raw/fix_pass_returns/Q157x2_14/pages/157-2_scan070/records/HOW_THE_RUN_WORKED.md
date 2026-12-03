# How the run worked: Q157x2_14_157-2_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_14_157-2_070

Page: cote 157-2, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:53 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=22
2026-12-03 15:34:10 UTC  CROP  P01 P01_c01.jpg scan_box=1047,78,1341,180 size=700x243
2026-12-03 15:34:10 UTC  CROP  P02 P02_c01.jpg scan_box=220,180,515,240 size=700x142
2026-12-03 15:34:11 UTC  CROP  P03 P03_c01.jpg scan_box=674,206,871,281 size=700x266
2026-12-03 15:34:11 UTC  CROP  P05 P05_c01.jpg scan_box=1081,247,1278,303 size=700x199
2026-12-03 15:34:11 UTC  CROP  P06 P06_c01.jpg scan_box=1160,576,1276,634 size=700x350
2026-12-03 15:34:12 UTC  CROP  P07 P07_c01.jpg scan_box=728,682,993,757 size=700x198
2026-12-03 15:34:12 UTC  CROP  P09 P09_c01.jpg scan_box=1287,913,1364,1003 size=599x700
2026-12-03 15:34:12 UTC  CROP  P11 P11_c01.jpg scan_box=1148,1031,1215,1121 size=521x700
2026-12-03 15:34:13 UTC  CROP  P12 P12_c01.jpg scan_box=1065,1112,1204,1176 size=700x322
2026-12-03 15:34:13 UTC  CROP  P17 P17_c01.jpg scan_box=217,1614,329,1680 size=700x412
2026-12-03 15:34:13 UTC  CROP  P19 P19_c01.jpg scan_box=344,1796,708,1870 size=700x142
2026-12-03 15:34:14 UTC  CROP  P20 P20_c01.jpg scan_box=1269,1793,1334,1866 size=623x700
2026-12-03 15:34:14 UTC  CROP  P21 P21_c01.jpg scan_box=324,1890,733,1970 size=700x137
2026-12-03 15:34:14 UTC  CROP  P22 P22_c01.jpg scan_box=1181,1949,1557,2054 size=700x195
2026-12-03 15:35:37 UTC  CROP  P20 P20_c02.jpg scan_box=1267,1746,1339,1833 size=579x700
2026-12-03 15:36:04 UTC  READINGS  places=14 letters=14 seen_sha256=76ba1bb772d320d9c60b1eb30937d15784be19366e535df65ce22dda09a791f7
2026-12-03 15:37:31 UTC  CROP  P14 P14_c01.jpg scan_box=1171,1171,1421,1272 size=700x283
2026-12-03 15:39:35 UTC  APPLY  places=14 changed=12 page_sha256=1aefa78b449b37aa70ae3523c23941e685c662522e3f14c34a1195d2239e6a5f answers_sha256=2a5e7eeea3373e0e4ee070ac7816b99144b75af36c0f069dc3b848d2ca6fb6ea unknown_commands=0
2026-12-03 15:39:35 UTC  DONE  all conditions hold
2026-12-03 15:53:43 UTC  DONE  all conditions hold
```
