# How the run worked: Q156x9_23_156-9_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_23_156-9_119

Page: cote 156-9, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 14:38:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 5 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:26:44 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-03 14:28:08 UTC  CROP  P02 P02_c01.jpg scan_box=384,354,758,453 size=700x185
2026-12-03 14:28:08 UTC  CROP  P04 P04_c01.jpg scan_box=1311,432,1373,536 size=417x700
2026-12-03 14:28:08 UTC  CROP  P05 P05_c01.jpg scan_box=424,751,522,869 size=581x700
2026-12-03 14:28:08 UTC  CROP  P06 P06_c01.jpg scan_box=484,960,664,1078 size=700x459
2026-12-03 14:28:08 UTC  CROP  P07 P07_c01.jpg scan_box=957,957,1274,1046 size=700x197
2026-12-03 14:28:09 UTC  CROP  P08 P08_c01.jpg scan_box=785,1046,1393,1176 size=700x150
2026-12-03 14:28:09 UTC  CROP  P09 P09_c01.jpg scan_box=840,1120,1289,1217 size=700x151
2026-12-03 14:28:09 UTC  CROP  P10 P10_c01.jpg scan_box=475,1210,906,1336 size=700x205
2026-12-03 14:28:09 UTC  CROP  P10 P10_c02.jpg scan_box=1182,1165,1466,1281 size=700x286
2026-12-03 14:28:09 UTC  CROP  P13 P13_c01.jpg scan_box=1444,1475,1621,1618 size=700x566
2026-12-03 14:28:09 UTC  CROP  P14 P14_c01.jpg scan_box=268,1626,933,1766 size=700x147
2026-12-03 14:28:09 UTC  CROP  P15 P15_c01.jpg scan_box=1024,1582,1335,1726 size=700x324
2026-12-03 14:28:10 UTC  CROP  P17 P17_c01.jpg scan_box=422,1927,549,2026 size=700x546
2026-12-03 14:28:10 UTC  CROP  P18 P18_c01.jpg scan_box=690,1935,841,2014 size=700x366
2026-12-03 14:28:10 UTC  CROP  P19 P19_c01.jpg scan_box=1248,1887,1373,1978 size=700x510
2026-12-03 14:28:10 UTC  CROP  P20 P20_c01.jpg scan_box=587,2032,882,2148 size=700x275
2026-12-03 14:28:10 UTC  CROP  P20 P20_c02.jpg scan_box=873,2025,1186,2136 size=700x248
2026-12-03 14:28:10 UTC  CROP  P21 P21_c01.jpg scan_box=577,2149,668,2243 size=678x700
2026-12-03 14:28:11 UTC  CROP  P22 P22_c01.jpg scan_box=664,2141,895,2240 size=700x300
2026-12-03 14:28:11 UTC  CROP  P23 P23_c01.jpg scan_box=1152,2103,1421,2224 size=700x315
2026-12-03 14:28:11 UTC  CROP  P24 P24_c01.jpg scan_box=734,2228,1116,2329 size=700x185
2026-12-03 14:28:11 UTC  CROP  P24 P24_c02.jpg scan_box=1246,2203,1576,2323 size=700x255
2026-12-03 14:30:00 UTC  CROP  P24 P24_c03.jpg scan_box=777,2241,864,2324 size=700x668
2026-12-03 14:30:30 UTC  READINGS  places=19 letters=33 seen_sha256=44d8e4fbc14f337d43e34066368c5875843121f77392a8913aa5854882d6b4d9
2026-12-03 14:32:54 UTC  CROP  X01 X01_c01.jpg scan_box=974,2149,1118,2219 size=700x340 on=G05
2026-12-03 14:35:59 UTC  APPLY  places=19 changed=16 page_sha256=458033d04db2661d4986ce484c3ebd97f33a0b20b071bba046dedabad88332f9 answers_sha256=f4f08e03ce4af6a26169db8cadaa4e875631f040b65610d3071434a4b9e2404b unknown_commands=0
2026-12-03 14:35:59 UTC  DONE  all conditions hold
2026-12-03 14:37:12 UTC  APPLY  places=19 changed=16 page_sha256=458033d04db2661d4986ce484c3ebd97f33a0b20b071bba046dedabad88332f9 answers_sha256=8c4a8f4b4f05dcb78d8a1bd7ac0aff3849ee6e9668ccd036cbc8ea73e8515374 unknown_commands=0
2026-12-03 14:37:12 UTC  DONE  all conditions hold
2026-12-03 14:37:48 UTC  APPLY  places=19 changed=16 page_sha256=458033d04db2661d4986ce484c3ebd97f33a0b20b071bba046dedabad88332f9 answers_sha256=5a8f537881c13e73c3e8f567d66d7f2872c7d24a5410f40093a71a1ced5b5079 unknown_commands=0
2026-12-03 14:37:48 UTC  DONE  all conditions hold
2026-12-03 14:38:26 UTC  DONE  all conditions hold
```
