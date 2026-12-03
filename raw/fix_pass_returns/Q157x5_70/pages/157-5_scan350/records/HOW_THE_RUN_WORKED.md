# How the run worked: Q157x5_70_157-5_350

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_70_157-5_350

Page: cote 157-5, scan 350. Written by tools/done.py from out/progress.log, 2026-12-03 15:36:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:21 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-03 15:29:02 UTC  CROP  P02 P02_c01.jpg scan_box=814,554,951,666 size=700x572
2026-12-03 15:29:02 UTC  CROP  P03 P03_c01.jpg scan_box=418,957,787,1092 size=700x256
2026-12-03 15:29:02 UTC  CROP  P04 P04_c01.jpg scan_box=1179,939,1346,1051 size=700x469
2026-12-03 15:29:03 UTC  CROP  P07 P07_c01.jpg scan_box=729,1296,978,1401 size=700x295
2026-12-03 15:29:03 UTC  CROP  P08 P08_c01.jpg scan_box=1381,1235,1620,1353 size=700x346
2026-12-03 15:29:03 UTC  CROP  P09 P09_c01.jpg scan_box=379,1460,732,1548 size=700x175 on=G04
2026-12-03 15:29:04 UTC  CROP  P10 P10_c01.jpg scan_box=1177,1388,1409,1485 size=700x293 on=G04
2026-12-03 15:29:04 UTC  CROP  P11 P11_c01.jpg scan_box=473,1547,879,1637 size=700x155 on=G04
2026-12-03 15:29:05 UTC  CROP  P12 P12_c01.jpg scan_box=1358,1494,1546,1577 size=700x309 on=G04
2026-12-03 15:29:05 UTC  CROP  P13 P13_c01.jpg scan_box=1129,1625,1224,1721 size=693x700
2026-12-03 15:29:05 UTC  CROP  P14 P14_c01.jpg scan_box=1001,1872,1253,1991 size=700x331
2026-12-03 15:29:06 UTC  CROP  P17 P17_c01.jpg scan_box=207,2203,364,2300 size=700x432
2026-12-03 15:29:06 UTC  CROP  P18 P18_c01.jpg scan_box=1499,2171,1663,2242 size=700x303
2026-12-03 15:29:06 UTC  CROP  P19 P19_c01.jpg scan_box=1381,2246,1593,2331 size=700x281
2026-12-03 15:30:53 UTC  READINGS  places=14 letters=14 seen_sha256=d6fcb010f7d3c883b156fef46b5f0a74fd9b5a4196dc76c602855778165bd87f
2026-12-03 15:31:36 UTC  CROP  P18 P18_c02.jpg scan_box=200,2262,439,2339 size=700x226
2026-12-03 15:31:37 UTC  CROP  X01 X01_c01.jpg scan_box=953,1060,1126,1141 size=700x328 on=G03
2026-12-03 15:31:37 UTC  CROP  X02 X02_c01.jpg scan_box=1030,1184,1211,1263 size=700x306 on=G03
2026-12-03 15:34:13 UTC  APPLY  places=14 changed=15 page_sha256=6672887c4f7cb1e34e535a433d3b0bfe4ea4c1b37455d8f60fbd8f74e10a23b5 answers_sha256=dd79421af4cf01f3e46ecaf25db6919568ae74f6c0bab4b9d56c4f8e338a3a83 unknown_commands=0
2026-12-03 15:34:13 UTC  DONE  all conditions hold
2026-12-03 15:36:55 UTC  APPLY  places=14 changed=15 page_sha256=ed7e55ac73d31f8cd0e7c8a7b7ae475487fe4fe7fca6c38aed09e6c54d11db68 answers_sha256=8fa7afff2915165193ed5ba350f486dd7bcef8d7977a03cd8248c3d8b2631b9c unknown_commands=0
2026-12-03 15:36:55 UTC  DONE  all conditions hold
```
