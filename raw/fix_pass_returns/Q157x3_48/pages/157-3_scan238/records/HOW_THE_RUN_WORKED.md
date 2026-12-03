# How the run worked: Q157x3_48_157-3_238

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_48_157-3_238

Page: cote 157-3, scan 238. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:09:06 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=23
2026-12-03 20:09:18 UTC  CROP  P01 P01_c01.jpg scan_box=485,86,678,196 size=700x399
2026-12-03 20:09:18 UTC  CROP  P03 P03_c01.jpg scan_box=675,491,854,602 size=700x434
2026-12-03 20:09:18 UTC  CROP  P04 P04_c01.jpg scan_box=1271,712,1515,823 size=700x318
2026-12-03 20:09:19 UTC  CROP  P06 P06_c01.jpg scan_box=1014,972,1203,1053 size=700x300
2026-12-03 20:09:19 UTC  CROP  P07 P07_c01.jpg scan_box=234,1111,510,1213 size=700x259
2026-12-03 20:09:20 UTC  CROP  P10 P10_c01.jpg scan_box=591,1225,1213,1356 size=700x147
2026-12-03 20:09:20 UTC  CROP  P11 P11_c01.jpg scan_box=1400,1182,1595,1282 size=700x359
2026-12-03 20:09:21 UTC  CROP  P13 P13_c01.jpg scan_box=1186,1302,1376,1403 size=700x372
2026-12-03 20:09:21 UTC  CROP  P20 P20_c01.jpg scan_box=1336,1971,1666,2083 size=700x238
2026-12-03 20:09:21 UTC  CROP  P22 P22_c01.jpg scan_box=1258,2041,1559,2149 size=700x251
2026-12-03 20:09:22 UTC  CROP  P23 P23_c01.jpg scan_box=1554,2100,1659,2207 size=687x700
2026-12-03 20:09:38 UTC  READINGS  places=11 letters=11 seen_sha256=f901564b9e76619b50d88aee6b96efa4021b9cca7287f574a1d153671449c65d
2026-12-03 20:09:47 UTC  CROP  P20 P20_c02.jpg scan_box=202,925,576,1047 size=700x228 on=G03
2026-12-03 20:09:47 UTC  CROP  P22 P22_c02.jpg scan_box=1447,1356,1636,1445 size=700x330 on=G04
2026-12-03 20:10:17 UTC  APPLY  places=11 changed=9 page_sha256=15d7cbe5ced0609195d33fda1ca5532be571bfe9f9c9c084ba3c5fd469940f1b answers_sha256=ac4d7af633cd691ec0333db3dc6ec1edd1672dcd927acbdb9c1d294a0080f8ec unknown_commands=0
2026-12-03 20:10:17 UTC  DONE  all conditions hold
2026-12-03 20:13:36 UTC  DONE  all conditions hold
```
