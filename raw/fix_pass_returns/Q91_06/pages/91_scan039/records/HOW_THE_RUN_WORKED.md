# How the run worked: Q91_06_91_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_06_91_039

Page: cote 91, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 08:31:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:24 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=39
2026-12-03 08:23:56 UTC  CROP  P01 P01_c01.jpg scan_box=333,305,407,372 size=700x634
2026-12-03 08:23:56 UTC  CROP  P04 P04_c01.jpg scan_box=539,236,607,287 size=700x525
2026-12-03 08:23:56 UTC  CROP  P05 P05_c01.jpg scan_box=1211,240,1318,302 size=700x406
2026-12-03 08:23:57 UTC  CROP  P06 P06_c01.jpg scan_box=576,273,740,355 size=700x350
2026-12-03 08:23:57 UTC  CROP  P08 P08_c01.jpg scan_box=926,301,995,363 size=700x629
2026-12-03 08:23:57 UTC  CROP  P10 P10_c01.jpg scan_box=381,388,583,467 size=700x274
2026-12-03 08:23:57 UTC  CROP  P13 P13_c01.jpg scan_box=1384,408,1666,502 size=700x233
2026-12-03 08:23:57 UTC  CROP  P14 P14_c01.jpg scan_box=474,490,582,547 size=700x369
2026-12-03 08:23:57 UTC  CROP  P16 P16_c01.jpg scan_box=696,481,889,552 size=700x258
2026-12-03 08:23:58 UTC  CROP  P17 P17_c01.jpg scan_box=906,489,1243,562 size=700x152
2026-12-03 08:23:58 UTC  CROP  P18 P18_c01.jpg scan_box=815,565,1100,632 size=700x165
2026-12-03 08:23:58 UTC  CROP  P19 P19_c01.jpg scan_box=428,651,626,717 size=700x233
2026-12-03 08:23:58 UTC  CROP  P26 P26_c01.jpg scan_box=277,905,555,1000 size=700x239
2026-12-03 08:23:58 UTC  CROP  P26 P26_c02.jpg scan_box=1237,901,1647,973 size=700x123
2026-12-03 08:23:58 UTC  CROP  P27 P27_c01.jpg scan_box=875,912,1043,981 size=700x288
2026-12-03 08:23:58 UTC  CROP  P29 P29_c01.jpg scan_box=668,995,802,1067 size=700x376
2026-12-03 08:23:59 UTC  CROP  P30 P30_c01.jpg scan_box=1211,981,1514,1064 size=700x192
2026-12-03 08:23:59 UTC  CROP  P33 P33_c01.jpg scan_box=660,1212,854,1287 size=700x271
2026-12-03 08:23:59 UTC  CROP  P35 P35_c01.jpg scan_box=901,1369,1116,1458 size=700x290
2026-12-03 08:23:59 UTC  CROP  P37 P37_c01.jpg scan_box=1511,1369,1580,1436 size=700x680
2026-12-03 08:23:59 UTC  CROP  P39 P39_c01.jpg scan_box=819,1459,992,1528 size=700x279
2026-12-03 08:23:59 UTC  CROP  P41 P41_c01.jpg scan_box=156,274,584,553 size=700x456 on=page.jpg
2026-12-03 08:24:00 UTC  CROP  P42 P42_c01.jpg scan_box=7,534,391,709 size=700x319
2026-12-03 08:24:00 UTC  CROP  P44 P44_c01.jpg scan_box=11,1144,309,1411 size=700x627 on=page.jpg
2026-12-03 08:25:20 UTC  CROP  P41 P41_c02.jpg scan_box=1239,894,1647,976 size=700x141 on=G03
2026-12-03 08:26:05 UTC  READINGS  places=24 letters=44 seen_sha256=80ff381c4cd537111cb8414ed3a92474225708cc2ca13a92d058541ccbb67c1e
2026-12-03 08:26:46 UTC  CROP  P35 P35_c02.jpg scan_box=809,1367,893,1448 size=700x675
2026-12-03 08:31:21 UTC  APPLY  places=24 changed=12 page_sha256=0eecce3abc3d1a63a9336f545d7a4c6fa2ff9a691c21bc47bbad7336ad42f6b0 answers_sha256=1484904fd9afc192dc0b9f80aaf28aa7bff8b2e5eff3c297dcf0ea64ae57d8cd unknown_commands=0
2026-12-03 08:31:21 UTC  DONE  all conditions hold
```
