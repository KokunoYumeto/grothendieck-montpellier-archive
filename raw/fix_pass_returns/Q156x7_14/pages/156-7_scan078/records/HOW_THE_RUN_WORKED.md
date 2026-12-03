# How the run worked: Q156x7_14_156-7_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_14_156-7_078

Page: cote 156-7, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 15:10:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: P09 (none (G05 x1.00)).

## The log

```
2026-12-03 15:04:24 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-03 15:05:41 UTC  CROP  P01 P01_c01.jpg scan_box=365,250,538,331 size=700x328
2026-12-03 15:05:41 UTC  CROP  P02 P02_c01.jpg scan_box=1361,300,1653,376 size=700x182
2026-12-03 15:05:41 UTC  CROP  P03 P03_c01.jpg scan_box=692,373,841,452 size=700x371
2026-12-03 15:05:42 UTC  CROP  P03 P03_c02.jpg scan_box=1093,369,1383,462 size=700x224
2026-12-03 15:05:42 UTC  CROP  P05 P05_c01.jpg scan_box=521,782,800,938 size=700x391
2026-12-03 15:05:42 UTC  CROP  P06 P06_c01.jpg scan_box=989,1120,1069,1186 size=700x578
2026-12-03 15:05:42 UTC  CROP  P08 P08_c01.jpg scan_box=493,1651,580,1726 size=700x603
2026-12-03 15:05:42 UTC  CROP  P10 P10_c01.jpg scan_box=1418,1890,1573,1960 size=700x316
2026-12-03 15:05:43 UTC  CROP  P11 P11_c01.jpg scan_box=405,2035,813,2113 size=700x134
2026-12-03 15:05:43 UTC  CROP  P12 P12_c01.jpg scan_box=1009,2003,1121,2067 size=700x400
2026-12-03 15:05:43 UTC  CROP  P13 P13_c01.jpg scan_box=441,2088,582,2178 size=700x447
2026-12-03 15:05:43 UTC  CROP  P14 P14_c01.jpg scan_box=584,2107,785,2184 size=700x268
2026-12-03 15:05:43 UTC  CROP  P15 P15_c01.jpg scan_box=560,2293,649,2346 size=700x417
2026-12-03 15:07:18 UTC  CROP  P11 P11_c02.jpg scan_box=379,2022,804,2133 size=700x183
2026-12-03 15:07:18 UTC  CROP  P03 P03_c03.jpg scan_box=1394,373,1654,471 size=700x264
2026-12-03 15:07:18 UTC  CROP  P05 P05_c02.jpg scan_box=240,885,339,970 size=700x601
2026-12-03 15:07:49 UTC  READINGS  places=15 letters=27 seen_sha256=0c97cefe7e8153bae5c52cf45ec7662717d8247f1ed5d794ab44b4423f2ccd78
2026-12-03 15:08:45 UTC  CROP  P01 P01_c02.jpg scan_box=1433,235,1669,331 size=700x285
2026-12-03 15:08:45 UTC  CROP  X01 X01_c01.jpg scan_box=772,2270,958,2348 size=700x294 on=G05
2026-12-03 15:10:42 UTC  APPLY  places=15 changed=9 page_sha256=d9a6f1c5038eefa9806e898acf6be930620bbcf4ba798fa9a43f56e16216541a answers_sha256=8c78c6907f46802efb6589ab1007f89a5c76c75101679c5b0aed23b975746809 unknown_commands=0
2026-12-03 15:10:42 UTC  DONE  all conditions hold
```
