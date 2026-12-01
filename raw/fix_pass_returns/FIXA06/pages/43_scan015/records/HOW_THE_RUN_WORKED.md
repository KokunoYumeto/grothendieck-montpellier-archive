# How the run worked: FIXA06_43_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA06_43_015

Page: cote 43, scan 15. Written by tools/done.py from out/progress.log, 2026-12-01 10:39:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:32:35 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=0
2026-12-01 10:32:58 UTC  CROP  P01 P01_c01.jpg scan_box=381,57,713,172 size=700x242 on=page.jpg
2026-12-01 10:32:58 UTC  CROP  P02 P02_c01.jpg scan_box=19,118,496,358 size=700x352 on=page.jpg
2026-12-01 10:32:58 UTC  CROP  P02 P02_c02.jpg scan_box=465,255,938,477 size=700x329 on=page.jpg
2026-12-01 10:32:59 UTC  CROP  P02 P02_c03.jpg scan_box=926,350,1529,534 size=700x214 on=page.jpg
2026-12-01 10:32:59 UTC  CROP  P03 P03_c01.jpg scan_box=930,160,1358,457 size=700x486 on=page.jpg
2026-12-01 10:32:59 UTC  CROP  P03 P03_c02.jpg scan_box=1331,68,1678,297 size=700x462 on=page.jpg
2026-12-01 10:33:08 UTC  CROP  P04 P04_c01.jpg scan_box=102,804,675,1064 size=700x318 on=page.jpg
2026-12-01 10:33:08 UTC  CROP  P04 P04_c02.jpg scan_box=648,934,1167,1193 size=700x349 on=page.jpg
2026-12-01 10:33:08 UTC  CROP  P04 P04_c03.jpg scan_box=1163,930,1667,1262 size=700x461 on=page.jpg
2026-12-01 10:33:08 UTC  CROP  P05 P05_c01.jpg scan_box=247,1311,610,1456 size=700x280 on=page.jpg
2026-12-01 10:33:08 UTC  CROP  P06 P06_c01.jpg scan_box=195,1584,541,1681 size=700x196
2026-12-01 10:33:08 UTC  CROP  P07 P07_c01.jpg scan_box=250,1697,559,1798 size=700x229
2026-12-01 10:33:24 UTC  CROP  P08 P08_c01.jpg scan_box=664,1847,1023,1923 size=700x148
2026-12-01 10:33:24 UTC  CROP  P09 P09_c01.jpg scan_box=304,1957,570,2049 size=700x242
2026-12-01 10:33:24 UTC  CROP  P09 P09_c02.jpg scan_box=1263,1897,1434,1970 size=700x299
2026-12-01 10:33:24 UTC  CROP  P10 P10_c01.jpg scan_box=303,2050,612,2131 size=700x183
2026-12-01 10:33:24 UTC  CROP  P11 P11_c01.jpg scan_box=1296,34,1674,313 size=700x517 on=page.jpg
2026-12-01 10:33:24 UTC  CROP  P12 P12_c01.jpg scan_box=7,2039,488,2143 size=700x151 on=page.jpg
2026-12-01 10:33:36 UTC  CROP  P02 P02_c04.jpg scan_box=476,365,957,545 size=700x262 on=page.jpg
2026-12-01 10:33:36 UTC  CROP  P02 P02_c05.jpg scan_box=366,545,1144,644 size=700x89 on=page.jpg
2026-12-01 10:33:36 UTC  CROP  P03 P03_c03.jpg scan_box=1270,331,1568,450 size=700x280 on=page.jpg
2026-12-01 10:33:36 UTC  CROP  P04 P04_c04.jpg scan_box=583,1052,1068,1254 size=700x292 on=page.jpg
2026-12-01 10:33:36 UTC  CROP  P07 P07_c02.jpg scan_box=241,1805,721,1893 size=700x128
2026-12-01 10:33:37 UTC  CROP  P01 P01_c02.jpg scan_box=141,57,488,210 size=700x309 on=page.jpg
2026-12-01 10:34:08 UTC  READINGS  places=12 letters=24 seen_sha256=779cdc2f26fef5dc072d22e7162ac9c2828ae34a0b15f3e81bab3d35c82079b0
2026-12-01 10:34:21 UTC  CROP  P03 P03_c04.jpg scan_box=968,343,1110,438 size=700x468 on=page.jpg
2026-12-01 10:34:22 UTC  CROP  P12 P12_c02.jpg scan_box=1258,945,1415,1060 size=700x513 on=page.jpg
2026-12-01 10:34:22 UTC  CROP  P02 P02_c06.jpg scan_box=331,266,465,362 size=700x501 on=page.jpg
2026-12-01 10:34:22 UTC  CROP  P04 P04_c05.jpg scan_box=385,956,675,1056 size=700x241 on=page.jpg
2026-12-01 10:34:22 UTC  CROP  P09 P09_c03.jpg scan_box=863,1941,968,2001 size=700x400
2026-12-01 10:34:22 UTC  CROP  P07 P07_c03.jpg scan_box=871,1669,1231,1743 size=700x144
2026-12-01 10:34:50 UTC  CROP  P04 P04_c06.jpg scan_box=148,968,420,1079 size=700x286 on=page.jpg
2026-12-01 10:34:50 UTC  CROP  P04 P04_c07.jpg scan_box=667,964,995,1064 size=700x213 on=page.jpg
2026-12-01 10:34:50 UTC  CROP  P02 P02_c07.jpg scan_box=457,243,824,374 size=700x250 on=page.jpg
2026-12-01 10:34:50 UTC  CROP  P02 P02_c08.jpg scan_box=377,545,790,644 size=700x168 on=page.jpg
2026-12-01 10:34:50 UTC  CROP  P02 P02_c09.jpg scan_box=774,545,1137,648 size=700x199 on=page.jpg
2026-12-01 10:35:35 UTC  APPLY  places=12 changed=6 page_sha256=09731b0454c3b4bc6918db568324636dabc21e7b5b8fb0547eae9653d32eec79 answers_sha256=af8fb4f18edcf8422ea04da8d90b518c2ab4fd10de444bf435155a375e5754dd unknown_commands=0
2026-12-01 10:35:55 UTC  DONE  all conditions hold
2026-12-01 10:39:51 UTC  DONE  all conditions hold
```
