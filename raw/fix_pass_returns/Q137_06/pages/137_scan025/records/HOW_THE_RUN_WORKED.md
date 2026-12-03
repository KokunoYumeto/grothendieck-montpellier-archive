# How the run worked: Q137_06_137_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_06_137_025

Page: cote 137, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:25:51 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=22
2026-12-03 14:26:34 UTC  CROP  P01 P01_c01.jpg scan_box=441,96,543,140 size=700x302
2026-12-03 14:26:34 UTC  CROP  P02 P02_c01.jpg scan_box=380,191,759,434 size=700x449
2026-12-03 14:26:34 UTC  CROP  P02 P02_c02.jpg scan_box=800,101,1025,406 size=516x700
2026-12-03 14:26:34 UTC  CROP  P03 P03_c01.jpg scan_box=1105,444,1451,529 size=700x172
2026-12-03 14:26:34 UTC  CROP  P05 P05_c01.jpg scan_box=737,604,980,695 size=700x262
2026-12-03 14:26:34 UTC  CROP  P07 P07_c01.jpg scan_box=738,729,892,785 size=700x255
2026-12-03 14:26:34 UTC  CROP  P08 P08_c01.jpg scan_box=308,837,503,903 size=700x237
2026-12-03 14:26:35 UTC  CROP  P10 P10_c01.jpg scan_box=314,918,896,982 size=700x77
2026-12-03 14:26:35 UTC  CROP  P11 P11_c01.jpg scan_box=931,981,1242,1063 size=700x185
2026-12-03 14:26:35 UTC  CROP  P12 P12_c01.jpg scan_box=935,1180,1188,1240 size=700x166
2026-12-03 14:26:35 UTC  CROP  P13 P13_c01.jpg scan_box=1100,1242,1390,1357 size=700x278
2026-12-03 14:26:35 UTC  CROP  P13 P13_c02.jpg scan_box=1147,1360,1507,1586 size=700x439
2026-12-03 14:26:35 UTC  CROP  P14 P14_c01.jpg scan_box=393,1569,758,1635 size=700x127 on=G07
2026-12-03 14:26:36 UTC  CROP  P17 P17_c01.jpg scan_box=710,1695,1011,1779 size=700x195
2026-12-03 14:26:36 UTC  CROP  P18 P18_c01.jpg scan_box=1116,1693,1407,1773 size=700x192
2026-12-03 14:26:36 UTC  CROP  P19 P19_c01.jpg scan_box=389,1787,466,1850 size=700x573
2026-12-03 14:26:36 UTC  CROP  P20 P20_c01.jpg scan_box=551,1783,799,1861 size=700x220
2026-12-03 14:26:36 UTC  CROP  P21 P21_c01.jpg scan_box=824,1774,1103,1862 size=700x221
2026-12-03 14:26:36 UTC  CROP  P22 P22_c01.jpg scan_box=942,1917,1408,1999 size=700x123
2026-12-03 14:27:55 UTC  READINGS  places=17 letters=33 seen_sha256=e1d12a40d8793214c3233565d3af4ae2fffdd94037b7b627e5f829dd8764c567
2026-12-03 14:29:57 UTC  CROP  P13 P13_c03.jpg scan_box=1215,1245,1320,1301 size=700x373
2026-12-03 14:29:57 UTC  CROP  X01 X01_c01.jpg scan_box=1158,1407,1511,1471 size=700x127 on=G05
2026-12-03 14:32:18 UTC  APPLY  places=17 changed=13 page_sha256=a41a94a8a410a68f1b071a6cf36d310e104bc3f30a653ae41b23aaf2091ee1d8 answers_sha256=9fbab9658afdd0ebffb9eee920f5d9c16dfcc74d18d719b6ef6dbbb322bdf6b8 unknown_commands=0
2026-12-03 14:32:18 UTC  DONE  all conditions hold
2026-12-03 14:50:21 UTC  DONE  all conditions hold
```
