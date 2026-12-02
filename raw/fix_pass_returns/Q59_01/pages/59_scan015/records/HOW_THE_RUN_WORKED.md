# How the run worked: Q59_01_59_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_01_59_015

Page: cote 59, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:49 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=30
2026-12-02 09:32:16 UTC  CROP  P01 P01_c01.jpg scan_box=606,209,799,292 size=700x301
2026-12-02 09:32:16 UTC  CROP  P03 P03_c01.jpg scan_box=1085,220,1443,285 size=700x127
2026-12-02 09:32:16 UTC  CROP  P07 P07_c01.jpg scan_box=792,490,1002,581 size=700x303
2026-12-02 09:32:16 UTC  CROP  P07 P07_c02.jpg scan_box=1018,486,1321,582 size=700x222
2026-12-02 09:32:16 UTC  CROP  P08 P08_c01.jpg scan_box=264,629,327,680 size=700x567
2026-12-02 09:32:16 UTC  CROP  P09 P09_c01.jpg scan_box=1372,582,1479,647 size=700x425
2026-12-02 09:32:16 UTC  CROP  P11 P11_c01.jpg scan_box=1324,660,1437,741 size=700x502
2026-12-02 09:32:17 UTC  CROP  P14 P14_c01.jpg scan_box=463,1031,669,1118 size=700x296
2026-12-02 09:32:17 UTC  CROP  P18 P18_c01.jpg scan_box=563,1215,765,1349 size=700x464
2026-12-02 09:32:17 UTC  CROP  P18 P18_c02.jpg scan_box=766,1228,1021,1363 size=700x371
2026-12-02 09:32:17 UTC  CROP  P18 P18_c03.jpg scan_box=1013,1219,1395,1346 size=700x233
2026-12-02 09:32:17 UTC  CROP  P19 P19_c01.jpg scan_box=508,1411,786,1525 size=700x287
2026-12-02 09:32:17 UTC  CROP  P19 P19_c02.jpg scan_box=800,1387,1169,1518 size=700x249
2026-12-02 09:32:18 UTC  CROP  P19 P19_c03.jpg scan_box=1182,1366,1436,1473 size=700x295
2026-12-02 09:32:18 UTC  CROP  P20 P20_c01.jpg scan_box=434,1563,1022,1726 size=700x194
2026-12-02 09:32:18 UTC  CROP  P20 P20_c02.jpg scan_box=1162,1543,1649,1669 size=700x181 on=page.jpg
2026-12-02 09:32:18 UTC  CROP  P23 P23_c01.jpg scan_box=737,1885,830,1968 size=700x625
2026-12-02 09:32:18 UTC  CROP  P24 P24_c01.jpg scan_box=1338,1852,1436,1906 size=700x386 on=G04
2026-12-02 09:32:18 UTC  CROP  P26 P26_c01.jpg scan_box=957,2054,1140,2112 size=700x222
2026-12-02 09:32:18 UTC  CROP  P27 P27_c01.jpg scan_box=1145,2046,1195,2095 size=700x686
2026-12-02 09:32:19 UTC  CROP  P28 P28_c01.jpg scan_box=1011,2093,1087,2132 size=700x359
2026-12-02 09:32:19 UTC  CROP  P29 P29_c01.jpg scan_box=1207,2072,1483,2132 size=700x152
2026-12-02 09:32:19 UTC  CROP  P30 P30_c01.jpg scan_box=1494,2093,1610,2128 size=700x211
2026-12-02 09:33:44 UTC  READINGS  places=17 letters=34 seen_sha256=70ada7cae7771b73dcd5a2836075eafcb14c589dd5c0bc91507587c12b85c978
2026-12-02 09:37:13 UTC  APPLY  places=17 changed=8 page_sha256=8de8f0fcc4d8db076cc0ca26c134b975b6b5c32cd8a7bf4232626d3cf760901a answers_sha256=baeaeafcc98f091450562c1770e8d726d164fc4fde68625ba70549e505a4dd5c unknown_commands=0
2026-12-02 09:37:13 UTC  DONE  all conditions hold
2026-12-02 09:46:34 UTC  DONE  all conditions hold
2026-12-02 09:50:04 UTC  DONE  all conditions hold
```
