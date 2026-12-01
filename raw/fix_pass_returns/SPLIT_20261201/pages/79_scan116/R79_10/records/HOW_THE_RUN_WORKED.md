# How the run worked: R79_10_79_116

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R79_10_79_116

Page: cote 79, scan 116. Written by tools/done.py from out/progress.log, 2026-12-01 18:07:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:48:35 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 17:49:28 UTC  CROP  P01 P01_c01.jpg scan_box=469,73,838,151 size=700x148
2026-12-01 17:49:28 UTC  CROP  P02 P02_c01.jpg scan_box=325,505,640,586 size=700x180
2026-12-01 17:49:28 UTC  CROP  P03 P03_c01.jpg scan_box=1198,565,1424,638 size=700x226
2026-12-01 17:49:28 UTC  CROP  P04 P04_c01.jpg scan_box=695,663,946,753 size=700x251
2026-12-01 17:49:29 UTC  CROP  P06 P06_c01.jpg scan_box=300,930,640,1013 size=700x171
2026-12-01 17:49:29 UTC  CROP  P09 P09_c01.jpg scan_box=921,1148,1105,1215 size=700x255
2026-12-01 17:49:30 UTC  CROP  P12 P12_c01.jpg scan_box=1511,1273,1660,1341 size=700x319
2026-12-01 17:49:31 UTC  CROP  P13 P13_c01.jpg scan_box=629,1542,752,1608 size=700x376
2026-12-01 17:49:31 UTC  CROP  P14 P14_c01.jpg scan_box=400,1605,785,1775 size=700x309
2026-12-01 17:49:32 UTC  CROP  P14 P14_c02.jpg scan_box=1162,1928,1433,2083 size=700x400
2026-12-01 17:50:18 UTC  READINGS  places=10 letters=20 seen_sha256=6249dec4da070e7ebb24a8c9a116dc0316c035f4876d31ad77ae310ed3445540
2026-12-01 17:51:20 UTC  APPLY  places=10 changed=2 page_sha256=b981fedf732e7a5f0554d691447e0e403d0b7d9841c245797a12ea3dbf37e555 answers_sha256=595c81de427d0b64661ed3a3e633aff2df1f7ed98648eaa59609634c6e6b196e unknown_commands=0
2026-12-01 17:51:21 UTC  DONE  all conditions hold
2026-12-01 18:07:48 UTC  DONE  all conditions hold
```
