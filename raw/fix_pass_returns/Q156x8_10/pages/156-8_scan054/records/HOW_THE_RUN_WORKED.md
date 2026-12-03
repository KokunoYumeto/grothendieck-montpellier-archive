# How the run worked: Q156x8_10_156-8_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_10_156-8_054

Page: cote 156-8, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 20:09:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:51:20 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-03 19:52:20 UTC  CROP  P01 P01_c01.jpg scan_box=729,92,806,150 size=700x527
2026-12-03 19:52:20 UTC  CROP  P03 P03_c01.jpg scan_box=376,257,702,323 size=700x142
2026-12-03 19:52:20 UTC  CROP  P05 P05_c01.jpg scan_box=642,359,1041,454 size=700x167
2026-12-03 19:52:20 UTC  CROP  P06 P06_c01.jpg scan_box=833,540,1293,631 size=700x138
2026-12-03 19:52:20 UTC  CROP  P07 P07_c01.jpg scan_box=646,646,832,732 size=700x324
2026-12-03 19:52:20 UTC  CROP  P08 P08_c01.jpg scan_box=1381,634,1641,715 size=700x218
2026-12-03 19:52:21 UTC  CROP  P09 P09_c01.jpg scan_box=853,741,1513,871 size=700x138
2026-12-03 19:52:21 UTC  CROP  P10 P10_c01.jpg scan_box=599,874,1234,968 size=700x104
2026-12-03 19:52:21 UTC  CROP  P11 P11_c01.jpg scan_box=379,973,691,1050 size=700x173
2026-12-03 19:52:21 UTC  CROP  P12 P12_c01.jpg scan_box=566,1013,1250,1125 size=700x115
2026-12-03 19:52:21 UTC  CROP  P13 P13_c01.jpg scan_box=372,1136,758,1234 size=700x178
2026-12-03 19:52:57 UTC  CROP  P14 P14_c01.jpg scan_box=686,1177,1109,1285 size=700x179
2026-12-03 19:52:57 UTC  CROP  P15 P15_c01.jpg scan_box=374,1330,639,1452 size=700x322
2026-12-03 19:52:57 UTC  CROP  P16 P16_c01.jpg scan_box=786,1305,1263,1407 size=700x150
2026-12-03 19:52:58 UTC  CROP  P19 P19_c01.jpg scan_box=767,1736,977,1820 size=700x280 on=G04
2026-12-03 19:52:58 UTC  CROP  P19 P19_c02.jpg scan_box=1019,1715,1380,1810 size=700x184 on=G04
2026-12-03 19:52:58 UTC  CROP  P20 P20_c01.jpg scan_box=999,1845,1572,1943 size=700x120
2026-12-03 19:52:58 UTC  CROP  P22 P22_c01.jpg scan_box=1190,1964,1327,2023 size=700x301
2026-12-03 19:53:49 UTC  READINGS  places=17 letters=33 seen_sha256=73d3b72be5bfe8fed33d4d2769432699acf7fc933cde7cfdb2c6a7358355352c
2026-12-03 19:55:50 UTC  CROP  P22 P22_c02.jpg scan_box=1237,1958,1323,2019 size=700x497
2026-12-03 19:55:51 UTC  CROP  P20 P20_c02.jpg scan_box=1467,1841,1570,1914 size=700x496
2026-12-03 19:55:51 UTC  CROP  P05 P05_c02.jpg scan_box=640,371,816,453 size=700x326
2026-12-03 19:55:51 UTC  CROP  P03 P03_c02.jpg scan_box=376,264,506,319 size=700x296
2026-12-03 20:01:02 UTC  APPLY  places=17 changed=7 page_sha256=cb9e300cbb97a288f4f4b180418e68ebe314ae25593927b48c41b749db9618df answers_sha256=6d6a7ab2bed0ecba649b0b75aa7fcfb00ebc5a662aebc01a057b0883db6dad1e unknown_commands=0
2026-12-03 20:01:02 UTC  DONE  all conditions hold
2026-12-03 20:09:09 UTC  DONE  all conditions hold
```
