# How the run worked: Q157x4_35_157-4_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_35_157-4_178

Page: cote 157-4, scan 178. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:01 UTC.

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
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:25 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=28
2026-12-03 15:40:48 UTC  CROP  P01 P01_c01.jpg scan_box=997,58,1077,139 size=691x700
2026-12-03 15:40:48 UTC  CROP  P04 P04_c01.jpg scan_box=855,230,1040,323 size=700x352
2026-12-03 15:40:48 UTC  CROP  P05 P05_c01.jpg scan_box=1182,313,1318,399 size=700x443
2026-12-03 15:40:48 UTC  CROP  P06 P06_c01.jpg scan_box=617,451,713,512 size=700x445
2026-12-03 15:40:49 UTC  CROP  P08 P08_c01.jpg scan_box=1522,523,1595,613 size=568x700
2026-12-03 15:40:49 UTC  CROP  P10 P10_c01.jpg scan_box=790,915,1444,1040 size=700x134
2026-12-03 15:40:49 UTC  CROP  P14 P14_c01.jpg scan_box=1306,1144,1650,1252 size=700x220
2026-12-03 15:40:50 UTC  CROP  P16 P16_c01.jpg scan_box=1234,1273,1482,1362 size=700x251
2026-12-03 15:40:50 UTC  CROP  P18 P18_c01.jpg scan_box=432,1481,680,1588 size=700x302
2026-12-03 15:40:50 UTC  CROP  P19 P19_c01.jpg scan_box=451,1453,772,1557 size=700x227
2026-12-03 15:40:51 UTC  CROP  P23 P23_c01.jpg scan_box=263,1721,648,1863 size=700x258
2026-12-03 15:40:51 UTC  CROP  P25 P25_c01.jpg scan_box=1399,1830,1538,1935 size=700x529
2026-12-03 15:40:51 UTC  CROP  P26 P26_c01.jpg scan_box=563,1981,749,2070 size=700x335 on=G04
2026-12-03 15:40:52 UTC  CROP  P28 P28_c01.jpg scan_box=661,2135,818,2241 size=700x473
2026-12-03 15:40:53 UTC  CROP  P29 P29_c01.jpg scan_box=15,183,541,597 size=700x551 on=page.jpg
2026-12-03 15:40:53 UTC  CROP  P29 P29_c02.jpg scan_box=15,449,450,860 size=700x661 on=page.jpg
2026-12-03 15:44:10 UTC  READINGS  places=15 letters=15 seen_sha256=10f3533961ca0a7bc98af5cef584f554ac283feed339c2de3c43a842c7eb7a80
2026-12-03 15:46:39 UTC  CROP  P18 P18_c02.jpg scan_box=1489,1325,1661,1408 size=700x338
2026-12-03 15:46:40 UTC  CROP  P29 P29_c03.jpg scan_box=363,256,468,390 size=549x700 on=G01
2026-12-03 15:50:29 UTC  APPLY  places=15 changed=14 page_sha256=dcc30885238475b20ab571b4af01f4ffc7b18c592a7d7b46ba2b1db9ca3cf500 answers_sha256=b17745cba82b3dbcebbab39dd9c7c5849f18856b704cb8d6aaa0fd759e94d1d9 unknown_commands=0
2026-12-03 15:50:29 UTC  DONE  all conditions hold
2026-12-03 15:51:01 UTC  DONE  all conditions hold
```
