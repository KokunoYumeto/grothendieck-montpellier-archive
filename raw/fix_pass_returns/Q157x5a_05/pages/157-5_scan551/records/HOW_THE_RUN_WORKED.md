# How the run worked: Q157x5a_05_157-5_551

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_05_157-5_551

Page: cote 157-5, scan 551. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:00 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=47
2026-12-03 15:30:54 UTC  CROP  P07 P07_c01.jpg scan_box=403,369,840,441 size=700x115
2026-12-03 15:30:54 UTC  CROP  P16 P16_c01.jpg scan_box=272,696,386,795 size=700x608
2026-12-03 15:30:54 UTC  CROP  P17 P17_c01.jpg scan_box=782,654,898,757 size=700x622
2026-12-03 15:30:55 UTC  CROP  P22 P22_c01.jpg scan_box=241,1038,433,1113 size=700x273
2026-12-03 15:30:55 UTC  CROP  P23 P23_c01.jpg scan_box=471,1013,785,1092 size=700x176
2026-12-03 15:30:55 UTC  CROP  P23 P23_c02.jpg scan_box=846,978,1088,1069 size=700x263
2026-12-03 15:30:55 UTC  CROP  P24 P24_c01.jpg scan_box=1235,1061,1355,1134 size=700x426
2026-12-03 15:30:56 UTC  CROP  P28 P28_c01.jpg scan_box=1500,1459,1577,1537 size=691x700
2026-12-03 15:30:56 UTC  CROP  P30 P30_c01.jpg scan_box=416,1593,496,1686 size=602x700
2026-12-03 15:30:56 UTC  CROP  P38 P38_c01.jpg scan_box=740,1819,873,1899 size=700x421
2026-12-03 15:30:56 UTC  CROP  P42 P42_c01.jpg scan_box=1349,1876,1424,1957 size=648x700
2026-12-03 15:30:56 UTC  CROP  P46 P46_c01.jpg scan_box=716,2215,926,2287 size=700x240
2026-12-03 15:30:57 UTC  CROP  X01 X01_c01.jpg scan_box=1278,654,1376,733 size=700x564 on=G02
2026-12-03 15:31:46 UTC  READINGS  places=11 letters=11 seen_sha256=b011ef3fea2261998c7390313eb7da3f55599c8616f05549764fb527231b2711
2026-12-03 15:33:06 UTC  CROP  P28 P28_c02.jpg scan_box=1304,1459,1480,1540 size=700x322
2026-12-03 15:34:41 UTC  APPLY  places=11 changed=6 page_sha256=72ac4753dab1879a6a72c50c59f3cd5da510e51f017cc71f1d59155d47024b79 answers_sha256=93afc7b9d900e7a882cbbbf7a37abd7fa3efcc41cca9c50dfaef1e9e0313aaa9 unknown_commands=0
2026-12-03 15:34:41 UTC  DONE  all conditions hold
```
