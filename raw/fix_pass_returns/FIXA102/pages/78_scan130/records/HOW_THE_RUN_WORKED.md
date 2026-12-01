# How the run worked: FIXA102_78_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA102_78_130

Page: cote 78, scan 130. Written by tools/done.py from out/progress.log, 2026-12-01 11:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 11:23:30 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=0
2026-12-01 11:24:04 UTC  CROP  P01 P01_c01.jpg scan_box=177,83,245,166 size=573x700
2026-12-01 11:24:05 UTC  CROP  P01 P01_c02.jpg scan_box=302,79,390,173 size=655x700
2026-12-01 11:24:05 UTC  CROP  P01 P01_c03.jpg scan_box=200,157,337,265 size=700x552
2026-12-01 11:24:05 UTC  CROP  P02 P02_c01.jpg scan_box=646,44,761,118 size=700x450
2026-12-01 11:24:05 UTC  CROP  P02 P02_c02.jpg scan_box=535,162,699,277 size=700x491
2026-12-01 11:24:05 UTC  CROP  P02 P02_c03.jpg scan_box=708,107,916,193 size=700x289
2026-12-01 11:24:20 UTC  CROP  P03 P03_c01.jpg scan_box=918,251,1013,332 size=700x597
2026-12-01 11:24:21 UTC  CROP  P04 P04_c01.jpg scan_box=1313,251,1408,341 size=700x663
2026-12-01 11:24:21 UTC  CROP  P05 P05_c01.jpg scan_box=956,359,1125,440 size=700x336
2026-12-01 11:24:21 UTC  CROP  P06 P06_c01.jpg scan_box=314,442,473,513 size=700x313
2026-12-01 11:24:21 UTC  CROP  P07 P07_c01.jpg scan_box=482,447,740,514 size=700x182
2026-12-01 11:24:21 UTC  CROP  P08 P08_c01.jpg scan_box=271,524,475,593 size=700x237
2026-12-01 11:24:35 UTC  CROP  P08 P08_c02.jpg scan_box=110,558,281,652 size=700x385
2026-12-01 11:24:35 UTC  CROP  P08 P08_c03.jpg scan_box=413,560,605,658 size=700x357
2026-12-01 11:24:35 UTC  CROP  P08 P08_c04.jpg scan_box=209,640,435,723 size=700x257
2026-12-01 11:24:35 UTC  CROP  P09 P09_c01.jpg scan_box=681,514,950,622 size=700x281
2026-12-01 11:24:36 UTC  CROP  P09 P09_c02.jpg scan_box=629,606,988,761 size=700x302
2026-12-01 11:24:36 UTC  CROP  P09 P09_c03.jpg scan_box=1064,523,1259,606 size=700x298
2026-12-01 11:24:55 UTC  CROP  P10 P10_c01.jpg scan_box=933,714,1192,894 size=700x486 on=page.jpg
2026-12-01 11:24:55 UTC  CROP  P10 P10_c02.jpg scan_box=1028,801,1276,982 size=700x511 on=page.jpg
2026-12-01 11:24:55 UTC  CROP  P11 P11_c01.jpg scan_box=458,825,562,962 size=531x700 on=page.jpg
2026-12-01 11:24:55 UTC  CROP  P11 P11_c02.jpg scan_box=498,873,702,1029 size=700x535 on=page.jpg
2026-12-01 11:24:55 UTC  CROP  P11 P11_c03.jpg scan_box=709,857,873,1029 size=667x700 on=page.jpg
2026-12-01 11:24:55 UTC  CROP  P11 P11_c04.jpg scan_box=466,1049,957,1141 size=700x131 on=page.jpg
2026-12-01 11:25:27 UTC  CROP  P12 P12_c01.jpg scan_box=83,1177,311,1292 size=700x353
2026-12-01 11:25:27 UTC  CROP  P12 P12_c02.jpg scan_box=306,1177,533,1281 size=700x321
2026-12-01 11:25:27 UTC  CROP  P12 P12_c03.jpg scan_box=61,1296,404,1497 size=700x410
2026-12-01 11:25:27 UTC  CROP  P13 P13_c01.jpg scan_box=731,1186,1065,1302 size=700x243
2026-12-01 11:25:28 UTC  CROP  P13 P13_c02.jpg scan_box=688,1292,959,1347 size=700x142
2026-12-01 11:25:28 UTC  CROP  P13 P13_c03.jpg scan_box=660,1338,990,1495 size=700x333
2026-12-01 11:25:40 UTC  CROP  P13 P13_c04.jpg scan_box=1065,1296,1358,1394 size=700x234
2026-12-01 11:25:40 UTC  CROP  P13 P13_c05.jpg scan_box=1344,1291,1630,1408 size=700x286
2026-12-01 11:25:40 UTC  CROP  P13 P13_c06.jpg scan_box=1153,1402,1270,1491 size=700x532
2026-12-01 11:25:40 UTC  CROP  P14 P14_c01.jpg scan_box=566,1571,793,1659 size=700x271
2026-12-01 11:25:40 UTC  CROP  P14 P14_c02.jpg scan_box=784,1580,990,1656 size=700x258
2026-12-01 11:25:40 UTC  CROP  P14 P14_c03.jpg scan_box=1049,1573,1176,1665 size=700x507
2026-12-01 11:26:08 UTC  CROP  P07 P07_c02.jpg scan_box=1118,380,1368,444 size=700x179
2026-12-01 11:26:08 UTC  CROP  P10 P10_c03.jpg scan_box=937,690,1284,989 size=700x603 on=page.jpg
2026-12-01 11:26:35 UTC  READINGS  places=14 letters=24 seen_sha256=aff1a0f5a56d13d07a5edb28661481553434a3464291f24eb8f3fb627b8550ba
2026-12-01 11:26:50 UTC  CROP  P02 P02_c04.jpg scan_box=703,36,778,111 size=700x700
2026-12-01 11:26:50 UTC  CROP  P09 P09_c04.jpg scan_box=632,614,729,697 size=700x599
2026-12-01 11:26:50 UTC  CROP  P13 P13_c07.jpg scan_box=979,1179,1151,1294 size=700x468
2026-12-01 11:26:50 UTC  CROP  P14 P14_c04.jpg scan_box=1028,1537,1272,1676 size=700x399
2026-12-01 11:28:11 UTC  APPLY  places=14 changed=4 page_sha256=665635a0f1a40f10a4ecbfbd8f32050a2c17f707064c88165b6c67fe6d40fa65 answers_sha256=6093945bfa4a551585462a155f135ee131bb7452468efea09bdf490aed84fe4f unknown_commands=0
2026-12-01 11:28:43 UTC  DONE  all conditions hold
2026-12-01 11:28:56 UTC  DONE  all conditions hold
```
