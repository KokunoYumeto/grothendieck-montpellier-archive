# How the run worked: Q64_24_64_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_24_64_080

Page: cote 64, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:55 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-03 15:34:55 UTC  CROP  P01 P01_c01.jpg scan_box=1324,79,1497,163 size=700x340
2026-12-03 15:34:55 UTC  CROP  P03 P03_c01.jpg scan_box=644,339,1208,437 size=700x122
2026-12-03 15:34:56 UTC  CROP  P04 P04_c01.jpg scan_box=592,440,1100,611 size=700x236
2026-12-03 15:34:56 UTC  CROP  P06 P06_c01.jpg scan_box=819,788,940,871 size=700x480
2026-12-03 15:34:56 UTC  CROP  P07 P07_c01.jpg scan_box=1261,794,1368,884 size=700x589
2026-12-03 15:34:56 UTC  CROP  P08 P08_c01.jpg scan_box=556,916,804,1015 size=700x279
2026-12-03 15:34:57 UTC  CROP  P09 P09_c01.jpg scan_box=1137,906,1382,984 size=700x223
2026-12-03 15:34:57 UTC  CROP  P10 P10_c01.jpg scan_box=645,1029,823,1126 size=700x381
2026-12-03 15:34:57 UTC  CROP  P11 P11_c01.jpg scan_box=616,1143,1008,1286 size=700x255
2026-12-03 15:34:57 UTC  CROP  P11 P11_c02.jpg scan_box=1009,1125,1151,1331 size=483x700
2026-12-03 15:34:58 UTC  CROP  P13 P13_c01.jpg scan_box=242,1457,345,1562 size=687x700
2026-12-03 15:34:58 UTC  CROP  P15 P15_c01.jpg scan_box=569,1650,899,1751 size=700x214
2026-12-03 15:34:58 UTC  CROP  P15 P15_c02.jpg scan_box=919,1621,1118,1750 size=700x454
2026-12-03 15:34:59 UTC  CROP  P15 P15_c03.jpg scan_box=1109,1631,1551,1805 size=700x276
2026-12-03 15:34:59 UTC  CROP  P16 P16_c01.jpg scan_box=450,1821,652,1934 size=700x392
2026-12-03 15:34:59 UTC  CROP  P17 P17_c01.jpg scan_box=573,1912,951,2015 size=700x191
2026-12-03 15:35:00 UTC  CROP  P18 P18_c01.jpg scan_box=1399,1980,1486,2068 size=692x700
2026-12-03 15:35:00 UTC  CROP  P20 P20_c01.jpg scan_box=937,2229,1063,2288 size=700x328
2026-12-03 15:35:01 UTC  CROP  P21 P21_c01.jpg scan_box=1307,1081,1660,1221 size=700x278 on=G02
2026-12-03 15:36:28 UTC  READINGS  places=16 letters=28 seen_sha256=abea608e906349a566401ba4627bb42fa58748f5cbf0914b631e12da132bd76e
2026-12-03 15:36:59 UTC  CROP  P15 P15_c04.jpg scan_box=675,1680,731,1740 size=653x700
2026-12-03 15:40:35 UTC  APPLY  places=16 changed=13 page_sha256=341746d45cff41bae3966f46b5a75ec36f9072ebb4167bfbe9f6a62c227cce1b answers_sha256=40c599ea54e3ef9dec9775041db72c5ac477e5cf2540eadc45da693102636d0e unknown_commands=0
2026-12-03 15:40:35 UTC  DONE  all conditions hold
2026-12-03 15:41:29 UTC  DONE  all conditions hold
```
