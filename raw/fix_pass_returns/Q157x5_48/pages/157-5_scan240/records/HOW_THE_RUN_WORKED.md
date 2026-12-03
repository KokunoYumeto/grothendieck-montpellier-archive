# How the run worked: Q157x5_48_157-5_240

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_48_157-5_240

Page: cote 157-5, scan 240. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:43 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=16
2026-12-03 15:23:01 UTC  CROP  P02 P02_c01.jpg scan_box=1289,26,1391,81 size=700x377
2026-12-03 15:23:02 UTC  CROP  P03 P03_c01.jpg scan_box=528,323,771,430 size=700x308
2026-12-03 15:23:02 UTC  CROP  P04 P04_c01.jpg scan_box=1030,314,1333,404 size=700x208
2026-12-03 15:23:03 UTC  CROP  P05 P05_c01.jpg scan_box=1318,402,1662,526 size=700x252
2026-12-03 15:23:04 UTC  CROP  P06 P06_c01.jpg scan_box=645,615,866,731 size=700x367
2026-12-03 15:23:04 UTC  CROP  P07 P07_c01.jpg scan_box=1316,704,1639,790 size=700x186
2026-12-03 15:23:04 UTC  CROP  P08 P08_c01.jpg scan_box=687,815,953,947 size=700x347
2026-12-03 15:23:04 UTC  CROP  P13 P13_c01.jpg scan_box=1412,1416,1592,1521 size=700x408
2026-12-03 15:23:05 UTC  CROP  P14 P14_c01.jpg scan_box=1179,1547,1397,1642 size=700x305
2026-12-03 15:23:05 UTC  CROP  P15 P15_c01.jpg scan_box=257,1762,532,1906 size=700x367
2026-12-03 15:23:05 UTC  CROP  P16 P16_c01.jpg scan_box=609,1956,928,2080 size=700x272
2026-12-03 15:24:22 UTC  READINGS  places=11 letters=11 seen_sha256=83be7748dece342d54c4ba7df83ed129513b4c8f832f80dc157bc63bbefc0c1f
2026-12-03 15:25:44 UTC  CROP  P05 P05_c02.jpg scan_box=213,522,576,641 size=700x229
2026-12-03 15:25:44 UTC  CROP  P14 P14_c02.jpg scan_box=1368,1516,1608,1621 size=700x306
2026-12-03 15:25:45 UTC  CROP  P14 P14_c03.jpg scan_box=257,1635,685,1764 size=700x211
2026-12-03 15:29:01 UTC  APPLY  places=11 changed=10 page_sha256=b33843a2d5c27370025269b8c1ee0a6e836973151a2fc11a9414a1adb8cecf9c answers_sha256=9d0a42a2c2d5f2610bbb13d00347848013526197ce88e8fe9ecfd645ae19b33b unknown_commands=0
2026-12-03 15:29:01 UTC  DONE  all conditions hold
2026-12-03 16:04:33 UTC  APPLY  places=11 changed=10 page_sha256=432a1da10886f2484d445327e243abfa9a07d5012c439c13b89d496a32837269 answers_sha256=62dca2e9ae306a4c2f827c640fa8e1b9fc7d29d73880e4eb6212048f5765cced unknown_commands=0
2026-12-03 16:04:33 UTC  DONE  all conditions hold
2026-12-03 16:06:58 UTC  DONE  all conditions hold
```
