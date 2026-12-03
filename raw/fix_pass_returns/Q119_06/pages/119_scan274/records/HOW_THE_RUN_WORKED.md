# How the run worked: Q119_06_119_274

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_06_119_274

Page: cote 119, scan 274. Written by tools/done.py from out/progress.log, 2026-12-03 08:24:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:15:42 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=4
2026-12-03 08:17:35 UTC  CROP  P01 P01_c01.jpg scan_box=1333,237,1595,289 size=700x139
2026-12-03 08:17:36 UTC  CROP  P04 P04_c01.jpg scan_box=1179,987,1313,1031 size=700x230
2026-12-03 08:17:36 UTC  CROP  P05 P05_c01.jpg scan_box=121,1134,598,1253 size=700x175 on=page.jpg
2026-12-03 08:17:37 UTC  CROP  P05 P05_c02.jpg scan_box=544,1126,1021,1260 size=700x197 on=page.jpg
2026-12-03 08:17:38 UTC  CROP  P06 P06_c01.jpg scan_box=1120,1138,1631,1256 size=700x162 on=page.jpg
2026-12-03 08:17:38 UTC  CROP  P07 P07_c01.jpg scan_box=167,1241,652,1325 size=700x121 on=page.jpg
2026-12-03 08:17:39 UTC  CROP  P08 P08_c01.jpg scan_box=175,1309,796,1397 size=700x99 on=page.jpg
2026-12-03 08:17:39 UTC  CROP  P09 P09_c01.jpg scan_box=182,1389,469,1473 size=700x205 on=page.jpg
2026-12-03 08:17:40 UTC  CROP  P10 P10_c01.jpg scan_box=1112,1309,1581,1454 size=700x216 on=page.jpg
2026-12-03 08:17:41 UTC  CROP  P11 P11_c01.jpg scan_box=171,1450,766,1553 size=700x121 on=page.jpg
2026-12-03 08:17:41 UTC  CROP  P11 P11_c02.jpg scan_box=735,1439,1101,1553 size=700x218 on=page.jpg
2026-12-03 08:17:42 UTC  CROP  P13 P13_c01.jpg scan_box=194,1541,785,1629 size=700x104 on=page.jpg
2026-12-03 08:17:43 UTC  CROP  P14 P14_c01.jpg scan_box=1192,1480,1600,1698 size=700x374 on=page.jpg
2026-12-03 08:17:43 UTC  CROP  P15 P15_c01.jpg scan_box=179,1621,598,1709 size=700x147 on=page.jpg
2026-12-03 08:20:47 UTC  READINGS  places=13 letters=22 seen_sha256=a81ed44fec267df6da3dbf3b1600903cba81115ab216257d212e75f66d82b4cb
2026-12-03 08:21:30 UTC  CROP  P01 P01_c02.jpg scan_box=1531,238,1589,279 size=700x495
2026-12-03 08:24:04 UTC  APPLY  places=13 changed=9 page_sha256=9d9603ec254b65e920d90f0cfdd20fbeee386b4f6c3c8a22731b0d0404e76bd4 answers_sha256=d7bc4b50ea8a57fa6f9a78a3f2f628e503e8f7cf8d3a0f194daa0411cb26332e unknown_commands=0
2026-12-03 08:24:04 UTC  DONE  all conditions hold
```
