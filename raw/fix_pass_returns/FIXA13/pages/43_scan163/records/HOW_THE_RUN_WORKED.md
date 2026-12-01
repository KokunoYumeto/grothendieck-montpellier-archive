# How the run worked: FIXA13_43_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_163

Page: cote 43, scan 163. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:19:21 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=10
2026-12-01 11:19:40 UTC  CROP  P01 P01_c01.jpg scan_box=743,75,922,180 size=700x411
2026-12-01 11:19:40 UTC  CROP  P02 P02_c01.jpg scan_box=340,199,727,281 size=700x148
2026-12-01 11:19:41 UTC  CROP  P03 P03_c01.jpg scan_box=350,307,690,385 size=700x161
2026-12-01 11:19:41 UTC  CROP  P04 P04_c01.jpg scan_box=399,430,473,492 size=700x586
2026-12-01 11:19:41 UTC  CROP  P04 P04_c02.jpg scan_box=724,414,864,494 size=700x400
2026-12-01 11:19:42 UTC  CROP  P04 P04_c03.jpg scan_box=865,387,1197,470 size=700x175
2026-12-01 11:19:42 UTC  CROP  P04 P04_c04.jpg scan_box=363,512,568,617 size=700x359
2026-12-01 11:19:42 UTC  CROP  P04 P04_c05.jpg scan_box=749,485,897,565 size=700x378
2026-12-01 11:19:43 UTC  CROP  P05 P05_c01.jpg scan_box=379,647,579,719 size=700x252
2026-12-01 11:21:20 UTC  CROP  P11 P11_c01.jpg scan_box=1322,453,1671,557 size=700x209 on=G02
2026-12-01 11:21:20 UTC  CROP  P05 P05_c02.jpg scan_box=810,633,970,712 size=700x346
2026-12-01 11:21:21 UTC  CROP  P05 P05_c03.jpg scan_box=1249,626,1428,717 size=700x356
2026-12-01 11:21:21 UTC  CROP  P05 P05_c04.jpg scan_box=964,605,1238,706 size=700x258
2026-12-01 11:21:31 UTC  CROP  P06 P06_c01.jpg scan_box=360,758,632,833 size=700x193
2026-12-01 11:21:32 UTC  CROP  P07 P07_c01.jpg scan_box=273,1003,528,1093 size=700x247
2026-12-01 11:21:32 UTC  CROP  P07 P07_c02.jpg scan_box=600,996,869,1100 size=700x271
2026-12-01 11:21:33 UTC  CROP  P08 P08_c01.jpg scan_box=111,1209,630,1415 size=700x278
2026-12-01 11:21:33 UTC  CROP  P08 P08_c02.jpg scan_box=652,1214,1197,1413 size=700x256
2026-12-01 11:21:34 UTC  CROP  P09 P09_c01.jpg scan_box=145,1494,497,1577 size=700x165
2026-12-01 11:21:34 UTC  CROP  P10 P10_c01.jpg scan_box=597,1644,810,1734 size=700x296
2026-12-01 11:21:58 UTC  CROP  P11 P11_c02.jpg scan_box=1470,463,1662,525 size=700x226 on=G02
2026-12-01 11:21:58 UTC  CROP  P11 P11_c03.jpg scan_box=1355,516,1623,553 size=700x97 on=G02
2026-12-01 11:21:58 UTC  CROP  P08 P08_c03.jpg scan_box=157,1287,344,1393 size=700x397
2026-12-01 11:21:59 UTC  CROP  P08 P08_c04.jpg scan_box=763,1312,984,1401 size=700x282
2026-12-01 11:21:59 UTC  CROP  P04 P04_c06.jpg scan_box=470,538,568,606 size=700x486
2026-12-01 11:22:00 UTC  CROP  P04 P04_c07.jpg scan_box=400,502,447,553 size=645x700
2026-12-01 11:22:36 UTC  CROP  P05 P05_c05.jpg scan_box=773,657,984,721 size=700x212
2026-12-01 11:22:36 UTC  CROP  P05 P05_c06.jpg scan_box=1248,638,1440,717 size=700x288
2026-12-01 11:22:37 UTC  CROP  P11 P11_c04.jpg scan_box=1331,471,1508,515 size=700x174 on=G02
2026-12-01 11:22:37 UTC  CROP  P08 P08_c05.jpg scan_box=68,1200,290,1303 size=700x325 on=page
2026-12-01 11:22:38 UTC  CROP  P08 P08_c06.jpg scan_box=87,1215,145,1292 size=527x700 on=page
2026-12-01 11:23:04 UTC  READINGS  places=11 letters=15 seen_sha256=5c49ca2a7c5d56b5fcecea6cf8f301991c0b8302d38b2d39e806eaefafffe531
2026-12-01 11:23:29 UTC  CROP  P08 P08_c07.jpg scan_box=937,1315,1071,1423 size=700x564
2026-12-01 11:23:30 UTC  CROP  P04 P04_c08.jpg scan_box=737,566,932,644 size=700x280
2026-12-01 11:24:37 UTC  APPLY  places=11 changed=5 page_sha256=b15661e1ef7926aa7bf2428535f222e64bf645a55ec031077c3dbda0a57b8018 answers_sha256=c64a0326b303d86f8223974480f5bfbb7a90b552a30adadd36fe39c071cd0036 unknown_commands=0
2026-12-01 11:25:33 UTC  DONE  all conditions hold
2026-12-01 11:25:42 UTC  DONE  all conditions hold
```
