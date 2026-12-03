# How the run worked: Q156x9_06_156-9_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_06_156-9_029

Page: cote 156-9, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 15:01:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:57 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-03 14:59:03 UTC  CROP  P02 P02_c01.jpg scan_box=497,225,730,326 size=700x303
2026-12-03 14:59:03 UTC  CROP  P03 P03_c01.jpg scan_box=710,506,974,629 size=700x326
2026-12-03 14:59:04 UTC  CROP  P04 P04_c01.jpg scan_box=570,759,669,837 size=700x552
2026-12-03 14:59:04 UTC  CROP  P05 P05_c01.jpg scan_box=461,866,551,945 size=700x614
2026-12-03 14:59:04 UTC  CROP  P06 P06_c01.jpg scan_box=1033,844,1194,978 size=700x583
2026-12-03 14:59:04 UTC  CROP  P06 P06_c02.jpg scan_box=1304,833,1659,1045 size=700x418
2026-12-03 14:59:05 UTC  CROP  P07 P07_c01.jpg scan_box=1327,1168,1641,1281 size=700x252
2026-12-03 14:59:05 UTC  CROP  P09 P09_c01.jpg scan_box=444,1401,721,1523 size=700x308
2026-12-03 14:59:05 UTC  CROP  P09 P09_c02.jpg scan_box=451,1523,888,1651 size=700x205
2026-12-03 14:59:05 UTC  CROP  P09 P09_c03.jpg scan_box=922,1526,1306,1661 size=700x246
2026-12-03 14:59:05 UTC  CROP  P11 P11_c01.jpg scan_box=710,1856,950,1944 size=700x257
2026-12-03 14:59:06 UTC  CROP  P11 P11_c02.jpg scan_box=970,1862,1192,1948 size=700x271
2026-12-03 14:59:06 UTC  CROP  P12 P12_c01.jpg scan_box=1383,1877,1552,1960 size=700x344
2026-12-03 14:59:06 UTC  CROP  P13 P13_c01.jpg scan_box=660,2003,1005,2151 size=700x300
2026-12-03 14:59:06 UTC  CROP  P14 P14_c01.jpg scan_box=1411,2112,1539,2210 size=700x536
2026-12-03 14:59:07 UTC  CROP  P14 P14_c02.jpg scan_box=293,2207,559,2306 size=700x261
2026-12-03 14:59:51 UTC  READINGS  places=11 letters=20 seen_sha256=d42e6fa2c36906e91cae71f61d73b93794bfe91a721876b4032cefe464180be3
2026-12-03 15:01:19 UTC  APPLY  places=11 changed=4 page_sha256=390a04c9561827291d7c2d2d664f2e8e6eeb43753edce4d6a38e9313e88999bc answers_sha256=b0692ea8e10b146925f897a8548b23b66a7a5156083b189d840fcd3f769de057 unknown_commands=0
2026-12-03 15:01:19 UTC  DONE  all conditions hold
```
