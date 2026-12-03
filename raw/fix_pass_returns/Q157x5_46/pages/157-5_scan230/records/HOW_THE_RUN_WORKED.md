# How the run worked: Q157x5_46_157-5_230

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_46_157-5_230

Page: cote 157-5, scan 230. Written by tools/done.py from out/progress.log, 2026-12-03 14:57:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P04 (none (G01 x0.87)).

## The log

```
2026-12-03 14:51:11 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=26
2026-12-03 14:52:27 UTC  CROP  P01 P01_c01.jpg scan_box=592,80,728,148 size=700x350
2026-12-03 14:52:27 UTC  CROP  P03 P03_c01.jpg scan_box=1130,252,1257,327 size=700x413
2026-12-03 14:52:28 UTC  CROP  P07 P07_c01.jpg scan_box=602,514,839,617 size=700x304
2026-12-03 14:52:28 UTC  CROP  P08 P08_c01.jpg scan_box=606,607,878,688 size=700x208
2026-12-03 14:52:29 UTC  CROP  P14 P14_c01.jpg scan_box=934,887,1115,977 size=700x348
2026-12-03 14:52:29 UTC  CROP  P15 P15_c01.jpg scan_box=271,1066,499,1185 size=700x365
2026-12-03 14:52:29 UTC  CROP  P16 P16_c01.jpg scan_box=1228,951,1636,1073 size=700x209
2026-12-03 14:52:30 UTC  CROP  P17 P17_c01.jpg scan_box=276,1166,419,1258 size=700x450
2026-12-03 14:52:30 UTC  CROP  P19 P19_c01.jpg scan_box=1492,1195,1669,1288 size=700x368
2026-12-03 14:52:31 UTC  CROP  P20 P20_c01.jpg scan_box=978,1286,1194,1374 size=700x285
2026-12-03 14:52:31 UTC  CROP  P23 P23_c01.jpg scan_box=482,1657,675,1770 size=700x410
2026-12-03 14:52:32 UTC  CROP  P24 P24_c01.jpg scan_box=457,1891,822,2056 size=700x316
2026-12-03 14:52:32 UTC  CROP  P24 P24_c02.jpg scan_box=1180,1873,1420,1950 size=700x225
2026-12-03 14:52:33 UTC  CROP  P26 P26_c01.jpg scan_box=841,2085,1060,2166 size=700x259
2026-12-03 14:54:19 UTC  READINGS  places=14 letters=14 seen_sha256=82e9f5a92242ae8ec10cf187ea261a947cb14323dc4e0406b503a2ba47311d95
2026-12-03 14:56:06 UTC  CROP  P07 P07_c02.jpg scan_box=266,579,356,640 size=700x474 on=G01
2026-12-03 14:56:06 UTC  CROP  P16 P16_c02.jpg scan_box=1082,965,1265,1074 size=700x417
2026-12-03 14:57:39 UTC  APPLY  places=14 changed=9 page_sha256=3add25783cfa65fdee262cfff6582031e7a24096f0d07f7590bb189ae1674bab answers_sha256=b922c842b9fd6349ea3cf9aae947f1181c509f873f9c569b0f1ed6ab2452ff84 unknown_commands=0
2026-12-03 14:57:40 UTC  DONE  all conditions hold
```
