# How the run worked: Q157x2_71_157-2_354

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_71_157-2_354

Page: cote 157-2, scan 354. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:34 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=24
2026-12-03 15:43:24 UTC  CROP  P04 P04_c01.jpg scan_box=919,170,1162,257 size=700x251
2026-12-03 15:43:25 UTC  CROP  P05 P05_c01.jpg scan_box=1187,179,1449,275 size=700x256
2026-12-03 15:43:25 UTC  CROP  P08 P08_c01.jpg scan_box=752,624,871,699 size=700x441
2026-12-03 15:43:26 UTC  CROP  P09 P09_c01.jpg scan_box=1482,597,1564,652 size=700x470
2026-12-03 15:43:27 UTC  CROP  P12 P12_c01.jpg scan_box=227,1020,497,1101 size=700x210
2026-12-03 15:43:28 UTC  CROP  P14 P14_c01.jpg scan_box=131,1309,239,1397 size=700x570
2026-12-03 15:43:28 UTC  CROP  P16 P16_c01.jpg scan_box=1239,1360,1435,1438 size=700x279
2026-12-03 15:43:29 UTC  CROP  P19 P19_c01.jpg scan_box=268,1784,509,1907 size=700x357
2026-12-03 15:43:30 UTC  CROP  P20 P20_c01.jpg scan_box=600,1824,934,1919 size=700x199
2026-12-03 15:43:30 UTC  CROP  P06 P06_c01.jpg scan_box=1121,340,1369,413 size=700x206 on=G01
2026-12-03 15:44:27 UTC  CROP  P20 P20_c02.jpg scan_box=928,1809,1068,1878 size=700x345
2026-12-03 15:44:43 UTC  READINGS  places=9 letters=9 seen_sha256=3168cc9041ca0e66a10546b71230fd7f24316a8a8717c1b4d5035221ce60c541
2026-12-03 15:45:55 UTC  APPLY  places=9 changed=7 page_sha256=bb88754ae8992a6b75b453fce1565e85a4145702066de9350f1320d0799f5a8b answers_sha256=16e25fb41d623e90337d1c898be2cc4f71f498d837fa79ee9b200fa5421fabdc unknown_commands=0
2026-12-03 15:45:55 UTC  DONE  all conditions hold
2026-12-03 16:03:15 UTC  DONE  all conditions hold
```
