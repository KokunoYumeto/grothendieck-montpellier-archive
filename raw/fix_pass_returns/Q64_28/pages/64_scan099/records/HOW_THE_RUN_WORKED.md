# How the run worked: Q64_28_64_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_28_64_099

Page: cote 64, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:18 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=20
2026-12-03 15:42:46 UTC  CROP  P01 P01_c01.jpg scan_box=514,155,1293,295 size=700x126 on=page.jpg
2026-12-03 15:42:47 UTC  CROP  P04 P04_c01.jpg scan_box=1255,571,1663,692 size=700x208
2026-12-03 15:42:47 UTC  CROP  P04 P04_c02.jpg scan_box=262,745,487,839 size=700x292
2026-12-03 15:42:47 UTC  CROP  P06 P06_c01.jpg scan_box=255,852,612,960 size=700x212
2026-12-03 15:42:47 UTC  CROP  P09 P09_c01.jpg scan_box=880,897,1458,1056 size=700x193
2026-12-03 15:42:48 UTC  CROP  P10 P10_c01.jpg scan_box=1407,905,1654,998 size=700x264
2026-12-03 15:42:48 UTC  CROP  P11 P11_c01.jpg scan_box=1278,978,1649,1082 size=700x196
2026-12-03 15:42:48 UTC  CROP  P12 P12_c01.jpg scan_box=474,1179,770,1270 size=700x215
2026-12-03 15:42:48 UTC  CROP  P13 P13_c01.jpg scan_box=352,1385,689,1483 size=700x204
2026-12-03 15:42:49 UTC  CROP  P14 P14_c01.jpg scan_box=913,1433,1369,1535 size=700x157
2026-12-03 15:42:49 UTC  CROP  P15 P15_c01.jpg scan_box=234,1560,608,1709 size=700x279
2026-12-03 15:42:49 UTC  CROP  P19 P19_c01.jpg scan_box=989,2194,1387,2283 size=700x157
2026-12-03 15:42:49 UTC  CROP  P21 P21_c01.jpg scan_box=1325,305,1664,471 size=700x343 on=G01
2026-12-03 15:42:50 UTC  CROP  P21 P21_c02.jpg scan_box=1284,465,1665,606 size=700x259 on=G01
2026-12-03 15:42:50 UTC  CROP  P21 P21_c03.jpg scan_box=1289,508,1666,676 size=700x312 on=G02
2026-12-03 15:44:42 UTC  CROP  P15 P15_c02.jpg scan_box=263,1588,353,1673 size=700x661
2026-12-03 15:44:43 UTC  CROP  P21 P21_c04.jpg scan_box=1313,566,1659,657 size=700x184 on=G02
2026-12-03 15:45:24 UTC  READINGS  places=12 letters=24 seen_sha256=fb14d90772feb3e07843f1015b4861abe542cb0f6507d98bd76779582cd28814
2026-12-03 15:49:15 UTC  APPLY  places=12 changed=7 page_sha256=b24df9d9301be22a59733ee7e4ba13054f6a67ca31f43047c072356c859cc878 answers_sha256=325da3d1049514c4756d6dbe859d229f4d29b3a5fd282273d3ada3fbde3176e9 unknown_commands=0
2026-12-03 15:49:15 UTC  DONE  all conditions hold
2026-12-03 16:08:00 UTC  DONE  all conditions hold
```
