# How the run worked: Q31_11_31_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_11_31_042

Page: cote 31, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:17:16 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=35
2026-12-03 08:18:42 UTC  CROP  P03 P03_c01.jpg scan_box=1310,218,1518,282 size=700x215
2026-12-03 08:18:42 UTC  CROP  P04 P04_c01.jpg scan_box=336,516,500,582 size=700x282
2026-12-03 08:18:42 UTC  CROP  P04 P04_c02.jpg scan_box=761,289,857,350 size=700x445
2026-12-03 08:18:42 UTC  CROP  P06 P06_c01.jpg scan_box=1227,620,1380,676 size=700x256
2026-12-03 08:18:42 UTC  CROP  P10 P10_c01.jpg scan_box=760,784,880,846 size=700x362
2026-12-03 08:18:43 UTC  CROP  P16 P16_c01.jpg scan_box=832,985,1003,1033 size=700x196
2026-12-03 08:18:43 UTC  CROP  P17 P17_c01.jpg scan_box=765,1025,904,1068 size=700x217
2026-12-03 08:18:43 UTC  CROP  P19 P19_c01.jpg scan_box=780,1083,1087,1154 size=700x162
2026-12-03 08:18:43 UTC  CROP  P20 P20_c01.jpg scan_box=1061,1144,1109,1182 size=700x554
2026-12-03 08:18:43 UTC  CROP  P28 P28_c01.jpg scan_box=807,1439,881,1507 size=700x643
2026-12-03 08:18:43 UTC  CROP  P29 P29_c01.jpg scan_box=446,1540,642,1593 size=700x189
2026-12-03 08:18:43 UTC  CROP  P31 P31_c01.jpg scan_box=737,1659,992,1735 size=700x209
2026-12-03 08:18:44 UTC  CROP  P32 P32_c01.jpg scan_box=1211,1634,1445,1733 size=700x296
2026-12-03 08:18:44 UTC  CROP  P33 P33_c01.jpg scan_box=449,1791,1612,1970 size=700x108
2026-12-03 08:18:44 UTC  CROP  P34 P34_c01.jpg scan_box=464,1969,572,2023 size=700x350
2026-12-03 08:18:44 UTC  CROP  P35 P35_c01.jpg scan_box=565,1969,648,2023 size=700x455
2026-12-03 08:18:44 UTC  CROP  P36 P36_c01.jpg scan_box=95,107,322,578 size=337x700 on=page.jpg
2026-12-03 08:18:44 UTC  CROP  P37 P37_c01.jpg scan_box=95,459,337,861 size=421x700 on=page.jpg
2026-12-03 08:19:58 UTC  CROP  P19 P19_c02.jpg scan_box=789,1123,984,1167 size=700x158
2026-12-03 08:19:58 UTC  CROP  P37 P37_c02.jpg scan_box=84,141,310,861 size=220x700 on=page.jpg
2026-12-03 08:20:43 UTC  READINGS  places=22 letters=44 seen_sha256=175acf42e6cfa2c5639cc734981d76b87a941c8c6701c59585604b886ca45617
2026-12-03 08:21:57 UTC  CROP  P04 P04_c03.jpg scan_box=697,443,920,510 size=700x210
2026-12-03 08:21:57 UTC  CROP  P16 P16_c02.jpg scan_box=789,982,995,1032 size=700x170
2026-12-03 08:21:57 UTC  CROP  P19 P19_c03.jpg scan_box=711,1080,835,1131 size=700x288
2026-12-03 08:21:57 UTC  CROP  X01 X01_c01.jpg scan_box=542,1395,764,1449 size=700x170 on=G04
2026-12-03 08:21:58 UTC  CROP  X02 X02_c01.jpg scan_box=1083,1385,1204,1440 size=700x318 on=G05
2026-12-03 08:23:16 UTC  CROP  P19 P19_c04.jpg scan_box=770,1122,989,1185 size=700x201
2026-12-03 08:25:02 UTC  APPLY  places=22 changed=8 page_sha256=72d9b95e605600489d83492cdfeafbc9d2bc3c87d412614cbbe86f71b5bc6604 answers_sha256=8ec0e44394e0d69e17d35866610ae15909d20680c005c700fd6c9ff248164cde unknown_commands=0
2026-12-03 08:25:02 UTC  DONE  all conditions hold
```
