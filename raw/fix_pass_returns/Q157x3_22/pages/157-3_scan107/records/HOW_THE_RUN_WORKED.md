# How the run worked: Q157x3_22_157-3_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_22_157-3_107

Page: cote 157-3, scan 107. Written by tools/done.py from out/progress.log, 2026-12-03 17:12:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:25 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=22
2026-12-03 17:06:43 UTC  CROP  P01 P01_c01.jpg scan_box=879,92,1130,192 size=700x279
2026-12-03 17:06:43 UTC  CROP  P03 P03_c01.jpg scan_box=851,162,1006,244 size=700x370
2026-12-03 17:06:44 UTC  CROP  P05 P05_c01.jpg scan_box=568,252,719,341 size=700x413
2026-12-03 17:06:44 UTC  CROP  P05 P05_c02.jpg scan_box=729,246,981,331 size=700x236
2026-12-03 17:06:44 UTC  CROP  P06 P06_c01.jpg scan_box=1260,327,1393,399 size=700x379
2026-12-03 17:06:44 UTC  CROP  P10 P10_c01.jpg scan_box=653,756,846,853 size=700x352
2026-12-03 17:06:45 UTC  CROP  P10 P10_c02.jpg scan_box=1100,686,1396,791 size=700x248
2026-12-03 17:06:45 UTC  CROP  P12 P12_c01.jpg scan_box=696,859,912,947 size=700x285
2026-12-03 17:06:45 UTC  CROP  P14 P14_c01.jpg scan_box=548,944,761,1055 size=700x365 on=G03
2026-12-03 17:06:45 UTC  CROP  P16 P16_c01.jpg scan_box=1105,1235,1302,1334 size=700x352
2026-12-03 17:06:46 UTC  CROP  P17 P17_c01.jpg scan_box=1381,1376,1526,1499 size=700x594
2026-12-03 17:06:46 UTC  CROP  P18 P18_c01.jpg scan_box=1291,1536,1441,1639 size=700x481
2026-12-03 17:06:46 UTC  CROP  P19 P19_c01.jpg scan_box=1028,1867,1506,1978 size=700x163
2026-12-03 17:06:46 UTC  CROP  P20 P20_c01.jpg scan_box=1324,1971,1486,2047 size=700x328
2026-12-03 17:06:47 UTC  CROP  P22 P22_c01.jpg scan_box=889,2169,1263,2318 size=700x279
2026-12-03 17:08:38 UTC  READINGS  places=13 letters=13 seen_sha256=7c4c93572a2f5113644d44400ccc4632982518abfb178ecce0fa66b3eb143d27
2026-12-03 17:10:44 UTC  CROP  P03 P03_c02.jpg scan_box=755,172,852,270 size=693x700
2026-12-03 17:12:25 UTC  APPLY  places=13 changed=12 page_sha256=4bbaf22d6a5617d127a3fab671913a6cd8d714baeff00d70080da262d75515b8 answers_sha256=6727d5519aaa5691fff43c0ed8a895518bbbec0751a4ff24b32f59a787ba33a7 unknown_commands=0
2026-12-03 17:12:25 UTC  DONE  all conditions hold
```
