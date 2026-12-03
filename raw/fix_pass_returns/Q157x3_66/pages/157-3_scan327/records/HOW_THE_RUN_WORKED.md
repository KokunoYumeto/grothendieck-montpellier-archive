# How the run worked: Q157x3_66_157-3_327

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_66_157-3_327

Page: cote 157-3, scan 327. Written by tools/done.py from out/progress.log, 2026-12-03 17:17:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P08 (none (G02 x0.59)).

## The log

```
2026-12-03 16:55:02 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=30
2026-12-03 16:55:52 UTC  CROP  P01 P01_c01.jpg scan_box=153,45,280,151 size=700x584
2026-12-03 16:55:52 UTC  CROP  P02 P02_c01.jpg scan_box=891,57,1019,125 size=700x372
2026-12-03 16:55:52 UTC  CROP  P07 P07_c01.jpg scan_box=186,684,339,778 size=700x430
2026-12-03 16:55:53 UTC  CROP  P09 P09_c01.jpg scan_box=682,977,805,1049 size=700x410
2026-12-03 16:55:53 UTC  CROP  P10 P10_c01.jpg scan_box=1087,1074,1306,1164 size=700x288
2026-12-03 16:55:53 UTC  CROP  P11 P11_c01.jpg scan_box=1432,1058,1553,1135 size=700x445
2026-12-03 16:55:54 UTC  CROP  P12 P12_c01.jpg scan_box=1158,1174,1264,1256 size=700x542
2026-12-03 16:55:54 UTC  CROP  P15 P15_c01.jpg scan_box=517,1236,930,1414 size=700x302
2026-12-03 16:55:54 UTC  CROP  P17 P17_c01.jpg scan_box=143,1459,347,1536 size=700x264
2026-12-03 16:55:54 UTC  CROP  P19 P19_c01.jpg scan_box=1430,1347,1531,1424 size=700x534
2026-12-03 16:55:55 UTC  CROP  P21 P21_c01.jpg scan_box=1261,1428,1427,1510 size=700x346
2026-12-03 16:55:55 UTC  CROP  P23 P23_c01.jpg scan_box=1364,1477,1617,1586 size=700x302
2026-12-03 16:55:55 UTC  CROP  P28 P28_c01.jpg scan_box=183,2192,274,2247 size=700x423
2026-12-03 16:55:55 UTC  CROP  P30 P30_c01.jpg scan_box=1538,2216,1662,2302 size=700x485
2026-12-03 16:55:56 UTC  CROP  P31 P31_c01.jpg scan_box=9,5,193,197 size=671x700 on=G01
2026-12-03 16:55:56 UTC  CROP  P31 P31_c02.jpg scan_box=11,152,205,444 size=465x700 on=G01
2026-12-03 16:57:44 UTC  READINGS  places=16 letters=16 seen_sha256=a4e28192fbe7397c56b185de3ad9777e0146804301188834868b38ec7bcade65
2026-12-03 16:59:00 UTC  CROP  P10 P10_c02.jpg scan_box=1078,1045,1296,1127 size=700x263
2026-12-03 16:59:00 UTC  CROP  X01 X01_c01.jpg scan_box=924,2262,1012,2316 size=700x430 on=G04
2026-12-03 16:59:00 UTC  CROP  X02 X02_c01.jpg scan_box=789,1967,1192,2068 size=700x175 on=G04
2026-12-03 17:00:52 UTC  APPLY  places=16 changed=12 page_sha256=5cb90799f1bca6523022f843e4bd5d5b6e718a96e84915a3455cdde564cdabfb answers_sha256=201b25aa0550a677c67114515826a9e5a9d8a21829570838e2deee9658801044 unknown_commands=0
2026-12-03 17:00:52 UTC  DONE  all conditions hold
2026-12-03 17:17:46 UTC  DONE  all conditions hold
```
