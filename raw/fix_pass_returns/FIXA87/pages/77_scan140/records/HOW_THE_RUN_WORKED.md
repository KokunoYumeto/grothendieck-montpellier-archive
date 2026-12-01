# How the run worked: FIXA87_77_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_140

Page: cote 77, scan 140. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:58:19 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=0
2026-12-01 10:58:36 UTC  CROP  P02 P02_c01.jpg scan_box=1115,94,1274,189 size=700x418
2026-12-01 10:58:36 UTC  CROP  P03 P03_c01.jpg scan_box=346,206,465,265 size=700x347
2026-12-01 10:58:36 UTC  CROP  P04 P04_c01.jpg scan_box=400,437,522,514 size=700x442
2026-12-01 10:58:36 UTC  CROP  P06 P06_c01.jpg scan_box=621,531,1066,632 size=700x159
2026-12-01 10:58:36 UTC  CROP  P06 P06_c02.jpg scan_box=1184,602,1647,706 size=700x157 on=page.jpg
2026-12-01 10:58:36 UTC  CROP  P08 P08_c01.jpg scan_box=1166,785,1357,848 size=700x231 on=G02
2026-12-01 10:58:46 UTC  CROP  P09 P09_c01.jpg scan_box=474,975,629,1181 size=527x700 on=G03
2026-12-01 10:58:46 UTC  CROP  P09 P09_c02.jpg scan_box=660,978,742,1155 size=324x700 on=G03
2026-12-01 10:58:47 UTC  CROP  P10 P10_c01.jpg scan_box=326,1337,422,1407 size=700x510 on=G04
2026-12-01 10:58:47 UTC  CROP  P11 P11_c01.jpg scan_box=712,1567,840,1655 size=700x481
2026-12-01 10:58:47 UTC  CROP  P11 P11_c02.jpg scan_box=852,1564,1010,1673 size=700x483
2026-12-01 10:58:47 UTC  CROP  P12 P12_c01.jpg scan_box=618,1683,1244,1855 size=700x192 on=page.jpg
2026-12-01 10:58:55 UTC  CROP  P14 P14_c01.jpg scan_box=920,1936,1174,2005 size=700x190 on=G05
2026-12-01 10:58:55 UTC  CROP  P15 P15_c01.jpg scan_box=566,2077,727,2136 size=700x257
2026-12-01 10:58:55 UTC  CROP  P15 P15_c02.jpg scan_box=1101,2062,1343,2125 size=700x182
2026-12-01 10:58:55 UTC  CROP  P15 P15_c03.jpg scan_box=1361,1994,1645,2076 size=700x202
2026-12-01 10:58:55 UTC  CROP  P15 P15_c04.jpg scan_box=1020,2153,1368,2253 size=700x201 on=page.jpg
2026-12-01 10:58:55 UTC  CROP  P15 P15_c05.jpg scan_box=1012,2233,1623,2349 size=700x133 on=page.jpg
2026-12-01 10:59:06 UTC  CROP  P15 P15_c06.jpg scan_box=1296,2149,1623,2273 size=700x265 on=page.jpg
2026-12-01 10:59:06 UTC  CROP  P15 P15_c07.jpg scan_box=1367,1934,1655,2106 size=700x418 on=page.jpg
2026-12-01 10:59:06 UTC  CROP  P05 P05_c01.jpg scan_box=968,435,1111,495 size=700x294
2026-12-01 10:59:06 UTC  CROP  P07 P07_c01.jpg scan_box=357,778,529,850 size=700x293 on=G02
2026-12-01 10:59:06 UTC  CROP  P08 P08_c02.jpg scan_box=1200,789,1548,862 size=700x147 on=G02
2026-12-01 10:59:06 UTC  CROP  P11 P11_c03.jpg scan_box=498,1559,1013,1671 size=700x152 on=page.jpg
2026-12-01 10:59:25 UTC  READINGS  places=15 letters=24 seen_sha256=649fccd990a4fae9b36f4fd992e46cbb74ad5b006300327968f1de930e91517c
2026-12-01 10:59:41 UTC  CROP  P06 P06_c03.jpg scan_box=842,535,1071,612 size=700x235
2026-12-01 10:59:41 UTC  CROP  P06 P06_c04.jpg scan_box=1463,610,1587,694 size=700x474 on=page.jpg
2026-12-01 10:59:42 UTC  CROP  P08 P08_c03.jpg scan_box=1294,792,1398,843 size=700x343 on=G02
2026-12-01 10:59:42 UTC  CROP  P12 P12_c02.jpg scan_box=1008,1714,1200,1827 size=700x412 on=page.jpg
2026-12-01 10:59:42 UTC  CROP  P15 P15_c08.jpg scan_box=1414,1997,1642,2042 size=700x138 on=G05
2026-12-01 11:00:08 UTC  APPLY  places=15 changed=5 page_sha256=63b288096f21dadc974c34a8f3b7aef79d9c7c743014fdb1b78f93ed1713131b answers_sha256=0bef1c5613e8a132fe267bb543478c695eeb35d86fb961b33dd89d6d7adfa02f unknown_commands=0
2026-12-01 11:00:26 UTC  APPLY  places=15 changed=5 page_sha256=b58cc5342770f54b75cd97985681e3de2da17cb7aeab97ef0a5fc0f73cd244b1 answers_sha256=6638c1be37fbf2144112f441cee437e1588a8e543cf14f9ab72374e84fcc9670 unknown_commands=0
2026-12-01 11:00:28 UTC  DONE  all conditions hold
2026-12-01 11:19:25 UTC  DONE  all conditions hold
```
