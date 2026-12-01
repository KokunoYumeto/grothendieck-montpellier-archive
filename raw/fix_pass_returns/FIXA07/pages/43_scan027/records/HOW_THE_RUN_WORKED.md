# How the run worked: FIXA07_43_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_027

Page: cote 43, scan 27. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 12 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 10:49:18 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=0
2026-12-01 10:49:40 UTC  CROP  P02 P02_c01.jpg scan_box=1301,103,1442,191 size=700x437
2026-12-01 10:49:41 UTC  CROP  P03 P03_c01.jpg scan_box=407,180,676,254 size=700x193
2026-12-01 10:49:42 UTC  CROP  P07 P07_c01.jpg scan_box=1382,306,1516,381 size=700x392
2026-12-01 10:49:43 UTC  CROP  P01 P01_c01.jpg scan_box=377,87,688,169 size=700x185
2026-12-01 10:49:44 UTC  CROP  P01 P01_c02.jpg scan_box=734,86,921,198 size=700x419
2026-12-01 10:50:04 UTC  CROP  P04 P04_c01.jpg scan_box=816,194,1008,252 size=700x211
2026-12-01 10:50:05 UTC  CROP  P05 P05_c01.jpg scan_box=258,290,431,371 size=700x328
2026-12-01 10:50:06 UTC  CROP  P06 P06_c01.jpg scan_box=637,299,824,379 size=700x299
2026-12-01 10:50:07 UTC  CROP  P08 P08_c01.jpg scan_box=590,400,972,502 size=700x187
2026-12-01 10:50:08 UTC  CROP  P09 P09_c01.jpg scan_box=1146,399,1260,479 size=700x491
2026-12-01 10:50:21 UTC  CROP  P10 P10_c01.jpg scan_box=1247,403,1430,478 size=700x287
2026-12-01 10:50:22 UTC  CROP  P11 P11_c01.jpg scan_box=892,519,1176,579 size=700x148
2026-12-01 10:50:23 UTC  CROP  P12 P12_c01.jpg scan_box=1208,510,1289,578 size=700x588
2026-12-01 10:50:24 UTC  CROP  P13 P13_c01.jpg scan_box=1509,507,1656,573 size=700x314
2026-12-01 10:50:25 UTC  CROP  P13 P13_c02.jpg scan_box=764,587,1073,675 size=700x199
2026-12-01 10:50:52 UTC  CROP  P13 P13_c03.jpg scan_box=1071,588,1352,676 size=700x219
2026-12-01 10:50:53 UTC  CROP  P14 P14_c01.jpg scan_box=1506,591,1645,660 size=700x347
2026-12-01 10:50:54 UTC  CROP  P15 P15_c01.jpg scan_box=1007,688,1097,759 size=700x552
2026-12-01 10:50:55 UTC  CROP  P16 P16_c01.jpg scan_box=776,758,1058,838 size=700x199 on=G02
2026-12-01 10:50:56 UTC  CROP  P17 P17_c01.jpg scan_box=387,543,668,804 size=700x650 on=G02
2026-12-01 10:51:09 UTC  CROP  P17 P17_c02.jpg scan_box=90,538,330,804 size=632x700 on=G02
2026-12-01 10:51:10 UTC  CROP  P17 P17_c03.jpg scan_box=361,644,464,731 size=700x591 on=G02
2026-12-01 10:51:11 UTC  CROP  P18 P18_c01.jpg scan_box=2,853,437,964 size=700x179
2026-12-01 10:51:12 UTC  CROP  P19 P19_c01.jpg scan_box=1367,770,1602,883 size=700x337
2026-12-01 10:51:13 UTC  CROP  P20 P20_c01.jpg scan_box=1509,904,1724,989 size=700x277
2026-12-01 10:51:21 UTC  CROP  P21 P21_c01.jpg scan_box=562,1095,823,1232 size=700x367 on=G03
2026-12-01 10:51:22 UTC  CROP  P22 P22_c01.jpg scan_box=1257,1515,1473,1583 size=700x220
2026-12-01 10:51:23 UTC  CROP  P23 P23_c01.jpg scan_box=1518,1669,1716,1782 size=700x399
2026-12-01 10:51:24 UTC  CROP  P24 P24_c01.jpg scan_box=454,1882,805,2058 size=700x351 on=page.jpg
2026-12-01 10:51:25 UTC  CROP  P24 P24_c02.jpg scan_box=996,1882,1339,2058 size=700x359 on=page.jpg
2026-12-01 10:51:39 UTC  CROP  P24 P24_c03.jpg scan_box=1259,1898,1603,2062 size=700x334 on=page.jpg
2026-12-01 10:51:40 UTC  CROP  P03 P03_c02.jpg scan_box=540,189,680,252 size=700x315
2026-12-01 10:51:41 UTC  CROP  P02 P02_c02.jpg scan_box=1349,110,1441,165 size=700x418
2026-12-01 10:51:42 UTC  CROP  P07 P07_c02.jpg scan_box=1436,313,1511,358 size=700x420
2026-12-01 10:51:43 UTC  CROP  P12 P12_c02.jpg scan_box=1398,511,1476,572 size=700x547 on=G02
2026-12-01 10:53:44 UTC  READINGS  places=24 letters=43 seen_sha256=1dae5924c0b385fb0224f8b755ecda8b95d054d870679331ccc00ea7dc298841
2026-12-01 10:54:56 UTC  CROP  P05 P05_c02.jpg scan_box=344,293,428,369 size=700x633
2026-12-01 10:54:57 UTC  CROP  P08 P08_c02.jpg scan_box=906,412,967,484 size=593x700
2026-12-01 10:54:58 UTC  CROP  P12 P12_c03.jpg scan_box=1212,512,1284,582 size=700x681
2026-12-01 10:54:59 UTC  CROP  P14 P14_c02.jpg scan_box=1523,586,1640,666 size=700x479
2026-12-01 10:55:00 UTC  CROP  P19 P19_c02.jpg scan_box=1508,807,1600,885 size=700x593
2026-12-01 10:56:14 UTC  APPLY  places=24 changed=17 page_sha256=63659761f8a66f4137a284a7082ef3c607c720d07e893acecbca937fad3cdf72 answers_sha256=e066a451636339b7898f0231683fba160b207224209e1ceb7c5e82914247398f unknown_commands=0
2026-12-01 10:56:30 UTC  APPLY  places=24 changed=17 page_sha256=7eb302e3007eb6a90651d0f766e8d4eba59875bc70eb7262efee0283e6bf79a8 answers_sha256=0dd7892cae485b3216c8a2ab3b298867b7ae52b858e4e6df593d96686845c292 unknown_commands=0
2026-12-01 10:56:50 UTC  DONE  all conditions hold
2026-12-01 10:56:57 UTC  DONE  all conditions hold
2026-12-01 10:58:15 UTC  DONE  all conditions hold
```
