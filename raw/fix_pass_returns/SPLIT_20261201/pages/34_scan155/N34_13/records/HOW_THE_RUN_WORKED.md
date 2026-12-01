# How the run worked: N34_13_34_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_13_34_155

Page: cote 34, scan 155. Written by tools/done.py from out/progress.log, 2026-12-01 18:04:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:56:38 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=11
2026-12-01 17:57:00 UTC  CROP  P01 P01_c01.jpg scan_box=1383,55,1481,123 size=700x486
2026-12-01 17:57:00 UTC  CROP  P07 P07_c01.jpg scan_box=281,409,826,478 size=700x89
2026-12-01 17:57:00 UTC  CROP  P07 P07_c02.jpg scan_box=814,385,1304,450 size=700x93
2026-12-01 17:57:01 UTC  CROP  P09 P09_c01.jpg scan_box=1436,559,1638,630 size=700x246
2026-12-01 17:57:01 UTC  CROP  P12 P12_c01.jpg scan_box=1473,793,1626,884 size=700x416
2026-12-01 17:57:01 UTC  CROP  P12 P12_c02.jpg scan_box=297,930,514,1010 size=700x258
2026-12-01 17:57:02 UTC  CROP  P15 P15_c01.jpg scan_box=1259,961,1504,1056 size=700x271
2026-12-01 17:57:02 UTC  CROP  P16 P16_c01.jpg scan_box=297,1177,573,1272 size=700x241
2026-12-01 17:57:02 UTC  CROP  P18 P18_c01.jpg scan_box=301,1281,423,1376 size=700x545
2026-12-01 17:57:02 UTC  CROP  P20 P20_c01.jpg scan_box=632,1390,809,1495 size=700x415
2026-12-01 17:57:03 UTC  CROP  P20 P20_c02.jpg scan_box=880,1378,1217,1485 size=700x222
2026-12-01 17:57:03 UTC  CROP  P28 P28_c01.jpg scan_box=1264,1952,1372,2030 size=700x506
2026-12-01 17:57:21 UTC  CROP  P16 P16_c02.jpg scan_box=304,1196,431,1276 size=700x441
2026-12-01 17:57:46 UTC  READINGS  places=9 letters=17 seen_sha256=9adefad0d3188cc5364a11095bf884769f38d6797c16e5e51962d18c2fce8a1c
2026-12-01 17:59:00 UTC  APPLY  places=9 changed=3 page_sha256=290a724a4256877250e767e70ba428de7ce495fc36742f27e460cb425b79a4e3 answers_sha256=227f87702d7345470ae90f84e59309c25916e1fbcd56687fdda5fab48dabc439 unknown_commands=0
2026-12-01 17:59:00 UTC  DONE  all conditions hold
2026-12-01 18:04:00 UTC  DONE  all conditions hold
```
