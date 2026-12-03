# How the run worked: Q34_06_34_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_06_34_073

Page: cote 34, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:13:42 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=23
2026-12-03 12:14:41 UTC  CROP  P02 P02_c01.jpg scan_box=564,144,776,213 size=700x228
2026-12-03 12:14:41 UTC  CROP  P05 P05_c01.jpg scan_box=593,490,896,591 size=700x233
2026-12-03 12:14:41 UTC  CROP  P05 P05_c02.jpg scan_box=931,489,1183,587 size=700x272
2026-12-03 12:14:41 UTC  CROP  P05 P05_c03.jpg scan_box=1177,480,1666,602 size=700x175
2026-12-03 12:14:41 UTC  CROP  P06 P06_c01.jpg scan_box=290,653,752,791 size=700x209
2026-12-03 12:14:41 UTC  CROP  P07 P07_c01.jpg scan_box=304,805,428,869 size=700x361
2026-12-03 12:14:42 UTC  CROP  P09 P09_c01.jpg scan_box=652,932,922,1022 size=700x233
2026-12-03 12:14:42 UTC  CROP  P09 P09_c02.jpg scan_box=1182,921,1546,1038 size=700x225
2026-12-03 12:14:42 UTC  CROP  P11 P11_c01.jpg scan_box=681,1082,1103,1187 size=700x174
2026-12-03 12:14:42 UTC  CROP  P11 P11_c02.jpg scan_box=1172,1084,1558,1226 size=700x258
2026-12-03 12:14:42 UTC  CROP  P13 P13_c01.jpg scan_box=913,1306,1188,1424 size=700x300
2026-12-03 12:14:42 UTC  CROP  P16 P16_c01.jpg scan_box=854,1695,1049,1782 size=700x312
2026-12-03 12:14:42 UTC  CROP  P17 P17_c01.jpg scan_box=1199,1756,1314,1834 size=700x475
2026-12-03 12:14:43 UTC  CROP  P20 P20_c01.jpg scan_box=321,1944,584,2040 size=700x256
2026-12-03 12:14:43 UTC  CROP  P19 P19_c01.jpg scan_box=1203,1832,1387,1918 size=700x327
2026-12-03 12:15:59 UTC  CROP  P12 P12_c01.jpg scan_box=1367,1222,1511,1302 size=700x389 on=G03
2026-12-03 12:16:36 UTC  READINGS  places=13 letters=26 seen_sha256=0b74814655b779954984c54b095941d664e2eb983d1454f2bb6e28240b5277e8
2026-12-03 12:19:10 UTC  APPLY  places=13 changed=3 page_sha256=58395eb1f8705cf401abba479bcc6e03f775ffc8151f702d07d99de8a6605e4f answers_sha256=f640a4de093450fda4b5b09f18caef12ab72da01d5a26a0ee8f1e800ddab432c unknown_commands=0
2026-12-03 12:19:10 UTC  DONE  all conditions hold
2026-12-03 12:29:58 UTC  DONE  all conditions hold
```
