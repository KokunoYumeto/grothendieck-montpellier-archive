# How the run worked: Q46_06_46_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_06_46_084

Page: cote 46, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:58 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-03 15:30:33 UTC  CROP  P01 P01_c01.jpg scan_box=598,52,805,144 size=700x311
2026-12-03 15:30:33 UTC  CROP  P03 P03_c01.jpg scan_box=1241,234,1529,326 size=700x224
2026-12-03 15:30:33 UTC  CROP  P04 P04_c01.jpg scan_box=620,329,700,424 size=589x700
2026-12-03 15:30:33 UTC  CROP  P05 P05_c01.jpg scan_box=571,684,979,800 size=700x199
2026-12-03 15:30:34 UTC  CROP  P06 P06_c01.jpg scan_box=1067,702,1162,791 size=700x656
2026-12-03 15:30:34 UTC  CROP  P07 P07_c01.jpg scan_box=1347,696,1554,792 size=700x325
2026-12-03 15:30:34 UTC  CROP  P08 P08_c01.jpg scan_box=567,911,815,1027 size=700x327
2026-12-03 15:30:34 UTC  CROP  P09 P09_c01.jpg scan_box=476,1013,1054,1110 size=700x117
2026-12-03 15:30:35 UTC  CROP  P11 P11_c01.jpg scan_box=1044,1181,1308,1242 size=700x162
2026-12-03 15:30:35 UTC  CROP  P12 P12_c01.jpg scan_box=869,1223,1047,1286 size=700x248
2026-12-03 15:30:35 UTC  CROP  P12 P12_c02.jpg scan_box=1128,1217,1443,1294 size=700x171
2026-12-03 15:30:35 UTC  CROP  P14 P14_c01.jpg scan_box=991,1526,1108,1601 size=700x449
2026-12-03 15:30:36 UTC  CROP  P15 P15_c01.jpg scan_box=390,1614,699,1706 size=700x208
2026-12-03 15:30:36 UTC  CROP  P15 P15_c02.jpg scan_box=950,1597,1197,1674 size=700x218
2026-12-03 15:30:36 UTC  CROP  P18 P18_c01.jpg scan_box=940,1760,1148,1851 size=700x306
2026-12-03 15:30:37 UTC  CROP  P21 P21_c01.jpg scan_box=1244,1905,1516,2001 size=700x247
2026-12-03 15:32:35 UTC  READINGS  places=14 letters=26 seen_sha256=12aebf2630786721dd4adf391d3d8d24fdf3b5d20a4a6a836a87626571b030b1
2026-12-03 15:35:03 UTC  CROP  P03 P03_c02.jpg scan_box=1225,335,1550,417 size=700x177
2026-12-03 15:37:01 UTC  APPLY  places=14 changed=10 page_sha256=df77263c916f1148d218f979136b5a621c596463ec89a62900eccf450f55d449 answers_sha256=6f07f289e488e3dc60852da2d721be85571a94200825699fff5a6b8d4d93dd37 unknown_commands=0
2026-12-03 15:37:29 UTC  DONE  all conditions hold
2026-12-03 15:41:01 UTC  DONE  all conditions hold
```
