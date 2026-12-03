# How the run worked: Q46_13_46_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_13_46_030

Page: cote 46, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 14:23:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:10:33 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-03 14:12:49 UTC  CROP  P01 P01_c01.jpg scan_box=164,71,392,155 size=700x258
2026-12-03 14:12:49 UTC  CROP  P04 P04_c01.jpg scan_box=669,299,875,393 size=700x319
2026-12-03 14:12:49 UTC  CROP  P06 P06_c01.jpg scan_box=840,727,1075,815 size=700x262
2026-12-03 14:12:49 UTC  CROP  P08 P08_c01.jpg scan_box=744,821,1080,914 size=700x194
2026-12-03 14:12:50 UTC  CROP  P13 P13_c01.jpg scan_box=482,1090,596,1180 size=700x553
2026-12-03 14:12:50 UTC  CROP  P13 P13_c02.jpg scan_box=864,1067,1022,1185 size=700x523
2026-12-03 14:12:50 UTC  CROP  P14 P14_c01.jpg scan_box=182,1283,305,1392 size=700x620
2026-12-03 14:12:50 UTC  CROP  P14 P14_c02.jpg scan_box=587,1260,701,1365 size=700x645
2026-12-03 14:12:50 UTC  CROP  P15 P15_c01.jpg scan_box=1369,1263,1633,1367 size=700x276
2026-12-03 14:12:50 UTC  CROP  P16 P16_c01.jpg scan_box=316,1432,464,1491 size=700x279
2026-12-03 14:12:51 UTC  CROP  P17 P17_c01.jpg scan_box=606,1440,1239,1525 size=700x94
2026-12-03 14:12:51 UTC  CROP  P17 P17_c02.jpg scan_box=1200,1426,1666,1495 size=700x104
2026-12-03 14:12:51 UTC  CROP  P18 P18_c01.jpg scan_box=711,1561,835,1626 size=700x367
2026-12-03 14:12:51 UTC  CROP  P20 P20_c01.jpg scan_box=447,1631,705,1753 size=700x331
2026-12-03 14:12:51 UTC  CROP  P21 P21_c01.jpg scan_box=370,1747,636,1863 size=700x305
2026-12-03 14:12:51 UTC  CROP  P22 P22_c01.jpg scan_box=485,1877,605,1944 size=700x391
2026-12-03 14:12:52 UTC  CROP  P23 P23_c01.jpg scan_box=1477,2014,1678,2098 size=700x293
2026-12-03 14:12:52 UTC  CROP  P24 P24_c01.jpg scan_box=3,2061,115,2153 size=700x575
2026-12-03 14:15:09 UTC  READINGS  places=16 letters=31 seen_sha256=5ceaa8e47e3b4406945c8c761f13ec217597c43f1a4c7db7dbdd7ac092694fdf
2026-12-03 14:15:42 UTC  CROP  P17 P17_c03.jpg scan_box=752,1486,814,1543 size=700x644
2026-12-03 14:15:42 UTC  CROP  P24 P24_c02.jpg scan_box=600,1435,1182,1501 size=700x79 on=G03
2026-12-03 14:15:42 UTC  CROP  P24 P24_c03.jpg scan_box=1119,1428,1664,1493 size=700x83 on=G03
2026-12-03 14:18:34 UTC  CROP  X01 X01_c01.jpg scan_box=563,419,674,533 size=682x700 on=G01
2026-12-03 14:18:35 UTC  CROP  X02 X02_c01.jpg scan_box=1386,824,1486,920 size=700x672 on=G02
2026-12-03 14:18:35 UTC  CROP  X03 X03_c01.jpg scan_box=1525,819,1616,927 size=590x700 on=G02
2026-12-03 14:23:01 UTC  APPLY  places=16 changed=17 page_sha256=baa05f2ec7a5acb63546e89ec38b5eae5660f8c8cef69fc4cbaba74824e7a100 answers_sha256=7c50381abc1d62852234f6e6f4a88fb662e9eb2c72519675e8f71800f5ddd74d unknown_commands=0
2026-12-03 14:23:01 UTC  DONE  all conditions hold
```
