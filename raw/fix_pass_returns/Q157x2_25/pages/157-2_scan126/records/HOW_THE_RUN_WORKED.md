# How the run worked: Q157x2_25_157-2_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_25_157-2_126

Page: cote 157-2, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:20 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=29
2026-12-03 15:39:44 UTC  CROP  P01 P01_c01.jpg scan_box=1094,105,1287,235 size=700x472
2026-12-03 15:39:44 UTC  CROP  P02 P02_c01.jpg scan_box=1227,239,1534,311 size=700x164
2026-12-03 15:39:44 UTC  CROP  P03 P03_c01.jpg scan_box=343,323,629,405 size=700x201
2026-12-03 15:39:45 UTC  CROP  P04 P04_c01.jpg scan_box=687,331,926,412 size=700x237
2026-12-03 15:39:45 UTC  CROP  P07 P07_c01.jpg scan_box=652,450,805,530 size=700x366
2026-12-03 15:39:45 UTC  CROP  P13 P13_c01.jpg scan_box=816,691,1015,771 size=700x281
2026-12-03 15:39:45 UTC  CROP  P14 P14_c01.jpg scan_box=602,792,766,870 size=700x333
2026-12-03 15:39:46 UTC  CROP  P17 P17_c01.jpg scan_box=644,934,727,1034 size=581x700
2026-12-03 15:39:46 UTC  CROP  P21 P21_c01.jpg scan_box=1395,935,1616,1025 size=700x285
2026-12-03 15:39:46 UTC  CROP  P26 P26_c01.jpg scan_box=1412,1272,1604,1349 size=700x281
2026-12-03 15:39:47 UTC  CROP  P27 P27_c01.jpg scan_box=736,1365,1321,1504 size=700x166
2026-12-03 15:39:47 UTC  CROP  P27 P27_c02.jpg scan_box=508,1504,1112,1761 size=700x298
2026-12-03 15:39:47 UTC  CROP  P27 P27_c03.jpg scan_box=1154,1479,1661,1745 size=700x367
2026-12-03 15:39:47 UTC  CROP  P28 P28_c01.jpg scan_box=1203,2052,1439,2157 size=700x311
2026-12-03 15:39:48 UTC  CROP  P30 P30_c01.jpg scan_box=3,809,355,1353 size=453x700 on=page.jpg
2026-12-03 15:42:03 UTC  READINGS  places=13 letters=13 seen_sha256=d900be5777266113858e5bd214ab2249a663aa06f97759071613e2ae3edecc02
2026-12-03 15:44:45 UTC  APPLY  places=13 changed=7 page_sha256=5413b87299bb1fb828c38876cc5d871ca1a99d92c328225026e0c2155e60fbd6 answers_sha256=b81d8b7dc87557953a44aed8e94b27df840a342a030b0d6faad8f414a1d6323c unknown_commands=0
2026-12-03 15:44:45 UTC  DONE  all conditions hold
2026-12-03 15:55:29 UTC  DONE  all conditions hold
```
