# How the run worked: Q45_07_45_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_07_45_042

Page: cote 45, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 20:52:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:04 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=16
2026-12-03 20:39:17 UTC  CROP  P01 P01_c01.jpg scan_box=717,104,938,301 size=700x624
2026-12-03 20:39:17 UTC  CROP  P02 P02_c01.jpg scan_box=199,435,396,545 size=700x391
2026-12-03 20:39:17 UTC  CROP  P03 P03_c01.jpg scan_box=466,421,626,539 size=700x516
2026-12-03 20:39:17 UTC  CROP  P04 P04_c01.jpg scan_box=166,549,324,639 size=700x399
2026-12-03 20:39:17 UTC  CROP  P05 P05_c01.jpg scan_box=161,646,521,781 size=700x262
2026-12-03 20:39:18 UTC  CROP  P06 P06_c01.jpg scan_box=574,633,959,759 size=700x229
2026-12-03 20:39:18 UTC  CROP  P07 P07_c01.jpg scan_box=182,815,502,937 size=700x267
2026-12-03 20:39:18 UTC  CROP  P08 P08_c01.jpg scan_box=646,1037,886,1139 size=700x298
2026-12-03 20:39:18 UTC  CROP  P09 P09_c01.jpg scan_box=364,1162,824,1363 size=700x306
2026-12-03 20:39:18 UTC  CROP  P09 P09_c02.jpg scan_box=1057,1227,1192,1363 size=695x700
2026-12-03 20:39:18 UTC  CROP  P10 P10_c01.jpg scan_box=755,1427,1113,1546 size=700x233
2026-12-03 20:39:18 UTC  CROP  P10 P10_c02.jpg scan_box=1199,1414,1618,1542 size=700x214
2026-12-03 20:39:18 UTC  CROP  P11 P11_c01.jpg scan_box=1349,1509,1614,1619 size=700x291
2026-12-03 20:39:18 UTC  CROP  P12 P12_c01.jpg scan_box=782,1526,1123,1647 size=700x248
2026-12-03 20:39:18 UTC  CROP  P13 P13_c01.jpg scan_box=1213,1512,1613,1628 size=700x203
2026-12-03 20:39:18 UTC  CROP  P14 P14_c01.jpg scan_box=690,1630,945,1750 size=700x329
2026-12-03 20:39:19 UTC  CROP  P15 P15_c01.jpg scan_box=436,1741,766,1956 size=700x456
2026-12-03 20:39:19 UTC  CROP  P16 P16_c01.jpg scan_box=916,1907,1301,2032 size=700x227
2026-12-03 20:39:19 UTC  CROP  P17 P17_c01.jpg scan_box=721,95,947,303 size=700x644 on=page.jpg
2026-12-03 20:40:42 UTC  CROP  P11 P11_c02.jpg scan_box=855,1523,1052,1630 size=700x380
2026-12-03 20:40:42 UTC  CROP  P12 P12_c02.jpg scan_box=904,1529,1048,1622 size=700x452
2026-12-03 20:40:58 UTC  READINGS  places=17 letters=31 seen_sha256=8d40a0d22374ee371ba741cdffabee74ace6646f19f80b2552a53e9e3a82229e
2026-12-03 20:41:44 UTC  APPLY  places=17 changed=7 page_sha256=24a10877d8ce0d94c038ff8e2ab409ac5b94784b699c697e4fac3997c2344917 answers_sha256=4293c81920d5996de9149412ae3f7bb4357cb6ef4d80a217c1bd819e2e8590f8 unknown_commands=0
2026-12-03 20:41:44 UTC  DONE  all conditions hold
2026-12-03 20:52:57 UTC  DONE  all conditions hold
```
