# How the run worked: Q137_09_137_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_09_137_037

Page: cote 137, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 19:05:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:57:21 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=28
2026-12-03 18:58:39 UTC  CROP  P01 P01_c01.jpg scan_box=250,66,362,161 size=700x594
2026-12-03 18:58:39 UTC  CROP  P01 P01_c02.jpg scan_box=562,76,846,199 size=700x303
2026-12-03 18:58:39 UTC  CROP  P02 P02_c01.jpg scan_box=599,297,1087,398 size=700x145
2026-12-03 18:58:40 UTC  CROP  P03 P03_c01.jpg scan_box=1108,315,1349,390 size=700x218
2026-12-03 18:58:40 UTC  CROP  P04 P04_c01.jpg scan_box=282,401,997,499 size=700x96
2026-12-03 18:58:40 UTC  CROP  P05 P05_c01.jpg scan_box=272,512,377,601 size=700x593
2026-12-03 18:58:40 UTC  CROP  P06 P06_c01.jpg scan_box=512,560,1025,678 size=700x161
2026-12-03 18:58:40 UTC  CROP  P07 P07_c01.jpg scan_box=599,752,970,832 size=700x151
2026-12-03 18:58:40 UTC  CROP  P08 P08_c01.jpg scan_box=1202,717,1316,816 size=700x608
2026-12-03 18:58:40 UTC  CROP  P09 P09_c01.jpg scan_box=1320,745,1430,826 size=700x515
2026-12-03 18:58:40 UTC  CROP  P10 P10_c01.jpg scan_box=636,815,1154,943 size=700x173
2026-12-03 18:58:41 UTC  CROP  P11 P11_c01.jpg scan_box=458,984,791,1112 size=700x269
2026-12-03 18:58:41 UTC  CROP  P12 P12_c01.jpg scan_box=740,1093,853,1167 size=700x458
2026-12-03 18:58:41 UTC  CROP  P13 P13_c01.jpg scan_box=644,1179,1093,1295 size=700x181
2026-12-03 18:58:41 UTC  CROP  P14 P14_c01.jpg scan_box=600,1401,773,1503 size=700x413
2026-12-03 18:58:41 UTC  CROP  P16 P16_c01.jpg scan_box=892,1498,984,1562 size=700x487
2026-12-03 18:58:41 UTC  CROP  P17 P17_c01.jpg scan_box=1166,1483,1409,1556 size=700x210
2026-12-03 18:58:41 UTC  CROP  P19 P19_c01.jpg scan_box=317,1625,438,1722 size=700x561
2026-12-03 18:58:42 UTC  CROP  P21 P21_c01.jpg scan_box=515,1605,697,1724 size=700x458
2026-12-03 18:58:42 UTC  CROP  P22 P22_c01.jpg scan_box=348,1728,418,1809 size=605x700
2026-12-03 18:58:42 UTC  CROP  P23 P23_c01.jpg scan_box=810,1702,936,1781 size=700x439
2026-12-03 18:58:42 UTC  CROP  P24 P24_c01.jpg scan_box=351,1799,559,1895 size=700x323
2026-12-03 18:58:42 UTC  CROP  P25 P25_c01.jpg scan_box=603,1803,715,1879 size=700x475
2026-12-03 18:58:42 UTC  CROP  P26 P26_c01.jpg scan_box=980,1759,1215,1854 size=700x283
2026-12-03 18:58:42 UTC  CROP  P28 P28_c01.jpg scan_box=388,2038,738,2173 size=700x270
2026-12-03 18:58:43 UTC  CROP  P28 P28_c02.jpg scan_box=955,2019,1290,2185 size=700x347
2026-12-03 18:58:43 UTC  CROP  P30 P30_c01.jpg scan_box=32,1674,332,1936 size=700x611 on=G04
2026-12-03 19:00:15 UTC  CROP  P01 P01_c03.jpg scan_box=838,82,1105,175 size=700x244
2026-12-03 19:00:15 UTC  CROP  P04 P04_c02.jpg scan_box=773,391,1281,461 size=700x96
2026-12-03 19:00:47 UTC  READINGS  places=25 letters=50 seen_sha256=3d2f3e1f4924c675152058eb095ff93d74df50820489377fe5eefe6f698503ae
2026-12-03 19:05:17 UTC  APPLY  places=25 changed=12 page_sha256=8523f3d3ee6ba3cf66b9fe0eabed9fd3a8c9ed6f92e2e12f779f8b7f518a5370 answers_sha256=88363d73984a34856096d7f4e78318d61398c37c90affc9f6ed09aa75a2a958c unknown_commands=0
2026-12-03 19:05:17 UTC  DONE  all conditions hold
```
