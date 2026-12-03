# How the run worked: Q157x4_64_157-4_319

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_64_157-4_319

Page: cote 157-4, scan 319. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:53 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=14
2026-12-03 15:38:55 UTC  CROP  P01 P01_c01.jpg scan_box=610,168,902,386 size=700x523
2026-12-03 15:38:55 UTC  CROP  P01 P01_c02.jpg scan_box=774,178,894,275 size=700x566
2026-12-03 15:38:55 UTC  CROP  P02 P02_c01.jpg scan_box=726,413,1004,514 size=700x254
2026-12-03 15:38:56 UTC  CROP  P05 P05_c01.jpg scan_box=1336,491,1563,595 size=700x321
2026-12-03 15:38:56 UTC  CROP  P06 P06_c01.jpg scan_box=391,981,550,1087 size=700x467
2026-12-03 15:38:56 UTC  CROP  P07 P07_c01.jpg scan_box=762,909,1264,1024 size=700x160
2026-12-03 15:38:56 UTC  CROP  P09 P09_c01.jpg scan_box=1144,986,1339,1104 size=700x424
2026-12-03 15:38:57 UTC  CROP  P10 P10_c01.jpg scan_box=300,1199,364,1274 size=597x700
2026-12-03 15:38:57 UTC  CROP  P11 P11_c01.jpg scan_box=1556,1498,1656,1597 size=700x693
2026-12-03 15:38:57 UTC  CROP  P13 P13_c01.jpg scan_box=1519,1803,1667,1909 size=700x501
2026-12-03 15:38:57 UTC  CROP  P14 P14_c01.jpg scan_box=1251,2075,1608,2177 size=700x200
2026-12-03 15:40:26 UTC  READINGS  places=10 letters=10 seen_sha256=9f728145d70c399f54dbc1ec4ee41f78922d7985af28d9e05055d48613adc4dc
2026-12-03 15:42:45 UTC  CROP  X01 X01_c01.jpg scan_box=1260,1612,1490,1706 size=700x286 on=G02
2026-12-03 15:43:24 UTC  CROP  X02 X02_c01.jpg scan_box=292,955,1097,1078 size=700x107 on=G02
2026-12-03 15:44:56 UTC  APPLY  places=10 changed=8 page_sha256=3b516f1cd9ad45bf1d37efda38cc97312881732e8a5d9ec77388fa71f4246663 answers_sha256=2b6f6b6c78765f1465515f264ad991bea842f596f0334375640b5ad35812d221 unknown_commands=0
2026-12-03 15:44:56 UTC  DONE  all conditions hold
```
