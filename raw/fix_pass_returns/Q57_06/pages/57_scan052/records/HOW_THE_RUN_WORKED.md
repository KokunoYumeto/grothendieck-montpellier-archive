# How the run worked: Q57_06_57_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_06_57_052

Page: cote 57, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 14:32:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:26:17 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=26
2026-12-03 14:27:56 UTC  CROP  P01 P01_c01.jpg scan_box=761,100,883,166 size=700x379
2026-12-03 14:27:56 UTC  CROP  P03 P03_c01.jpg scan_box=944,166,1212,247 size=700x212
2026-12-03 14:27:56 UTC  CROP  P04 P04_c01.jpg scan_box=1076,245,1238,322 size=700x333
2026-12-03 14:27:56 UTC  CROP  P05 P05_c01.jpg scan_box=1312,238,1501,328 size=700x333
2026-12-03 14:27:56 UTC  CROP  P06 P06_c01.jpg scan_box=1397,321,1495,401 size=700x571
2026-12-03 14:27:56 UTC  CROP  P08 P08_c01.jpg scan_box=1087,585,1417,661 size=700x161
2026-12-03 14:27:56 UTC  CROP  P09 P09_c01.jpg scan_box=1420,566,1611,669 size=700x377
2026-12-03 14:27:57 UTC  CROP  P11 P11_c01.jpg scan_box=372,754,490,835 size=700x481
2026-12-03 14:27:57 UTC  CROP  P13 P13_c01.jpg scan_box=1394,910,1522,987 size=700x421
2026-12-03 14:27:57 UTC  CROP  P15 P15_c01.jpg scan_box=1163,1146,1521,1246 size=700x196
2026-12-03 14:27:57 UTC  CROP  P16 P16_c01.jpg scan_box=835,1264,1016,1339 size=700x290
2026-12-03 14:27:57 UTC  CROP  P18 P18_c01.jpg scan_box=1051,1348,1201,1435 size=700x406
2026-12-03 14:27:57 UTC  CROP  P19 P19_c01.jpg scan_box=710,1453,899,1538 size=700x315
2026-12-03 14:27:58 UTC  CROP  P22 P22_c01.jpg scan_box=1429,1690,1558,1753 size=700x342
2026-12-03 14:27:58 UTC  CROP  P23 P23_c01.jpg scan_box=718,1768,866,1838 size=700x331
2026-12-03 14:27:58 UTC  CROP  P24 P24_c01.jpg scan_box=1229,1753,1371,1844 size=700x449
2026-12-03 14:27:58 UTC  CROP  P25 P25_c01.jpg scan_box=413,1843,805,1959 size=700x207
2026-12-03 14:27:58 UTC  CROP  P26 P26_c01.jpg scan_box=1318,1862,1543,1959 size=700x302
2026-12-03 14:29:29 UTC  READINGS  places=18 letters=35 seen_sha256=402e6bf97077c9550dd41e800e6c78043a0ab2548b6f76c9af11777021e9ca78
2026-12-03 14:31:40 UTC  CROP  P03 P03_c02.jpg scan_box=1126,170,1203,238 size=700x618
2026-12-03 14:31:40 UTC  CROP  X01 X01_c01.jpg scan_box=577,1472,679,1543 size=700x487 on=G04
2026-12-03 14:32:55 UTC  APPLY  places=18 changed=7 page_sha256=04e58b471c1e02a85ae362c92146d02d1f45cdc2415d3a1634b8b0071a3d97bc answers_sha256=5fab9364772db41a8bed05ee7ddfa11854ae34fe709f97b6c9dee0571a74589a unknown_commands=0
2026-12-03 14:32:56 UTC  DONE  all conditions hold
```
