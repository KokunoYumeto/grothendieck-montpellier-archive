# How the run worked: P70_13_70_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_13_70_121

Page: cote 70, scan 121. Written by tools/done.py from out/progress.log, 2026-12-01 18:37:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 9 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:31:02 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=36
2026-12-01 18:32:34 UTC  CROP  P01 P01_c01.jpg scan_box=584,14,793,71 size=700x191
2026-12-01 18:32:34 UTC  CROP  P01 P01_c02.jpg scan_box=841,62,917,128 size=700x608
2026-12-01 18:32:34 UTC  CROP  P03 P03_c01.jpg scan_box=1293,158,1441,252 size=700x445
2026-12-01 18:32:35 UTC  CROP  P03 P03_c02.jpg scan_box=1462,152,1619,284 size=700x589
2026-12-01 18:32:35 UTC  CROP  P04 P04_c01.jpg scan_box=1005,764,1491,912 size=700x213
2026-12-01 18:32:35 UTC  CROP  P05 P05_c01.jpg scan_box=192,531,432,641 size=700x321
2026-12-01 18:32:36 UTC  CROP  P08 P08_c01.jpg scan_box=146,708,481,902 size=700x405
2026-12-01 18:32:38 UTC  CROP  P09 P09_c01.jpg scan_box=661,961,853,1036 size=700x273
2026-12-01 18:32:38 UTC  CROP  P10 P10_c01.jpg scan_box=920,1018,1160,1145 size=700x370
2026-12-01 18:32:40 UTC  CROP  P12 P12_c01.jpg scan_box=426,1189,530,1253 size=700x431
2026-12-01 18:32:40 UTC  CROP  P14 P14_c01.jpg scan_box=887,1279,1141,1340 size=700x168
2026-12-01 18:32:41 UTC  CROP  P19 P19_c01.jpg scan_box=656,1456,757,1515 size=700x409
2026-12-01 18:32:41 UTC  CROP  P20 P20_c01.jpg scan_box=1473,1466,1655,1534 size=700x262
2026-12-01 18:32:42 UTC  CROP  P21 P21_c01.jpg scan_box=1483,1414,1677,1491 size=700x278
2026-12-01 18:32:42 UTC  CROP  P22 P22_c01.jpg scan_box=719,1539,1037,1634 size=700x209
2026-12-01 18:32:42 UTC  CROP  P24 P24_c01.jpg scan_box=1071,1645,1264,1739 size=700x341
2026-12-01 18:32:43 UTC  CROP  P25 P25_c01.jpg scan_box=1539,1681,1648,1763 size=700x527 on=G05
2026-12-01 18:32:44 UTC  CROP  P27 P27_c01.jpg scan_box=951,1714,1284,1788 size=700x156
2026-12-01 18:32:44 UTC  CROP  P27 P27_c02.jpg scan_box=1279,1711,1648,1787 size=700x144
2026-12-01 18:32:46 UTC  CROP  P28 P28_c01.jpg scan_box=1563,1786,1667,1853 size=700x451
2026-12-01 18:32:46 UTC  CROP  P33 P33_c01.jpg scan_box=297,2134,406,2243 size=700x700
2026-12-01 18:32:47 UTC  CROP  P34 P34_c01.jpg scan_box=979,2130,1102,2240 size=700x626
2026-12-01 18:32:48 UTC  CROP  P35 P35_c01.jpg scan_box=697,2241,844,2295 size=700x257
2026-12-01 18:33:11 UTC  CROP  P04 P04_c02.jpg scan_box=902,366,1288,490 size=700x225
2026-12-01 18:33:11 UTC  CROP  P01 P01_c03.jpg scan_box=196,50,270,236 size=278x700
2026-12-01 18:33:12 UTC  CROP  P04 P04_c03.jpg scan_box=714,377,812,470 size=700x664
2026-12-01 18:34:16 UTC  READINGS  places=23 letters=46 seen_sha256=4cecb2b50a2a7665a0ef66495373684f37a84ef728b689d680c87be95222fc48
2026-12-01 18:35:17 UTC  CROP  P25 P25_c02.jpg scan_box=991,625,1071,702 size=700x674 on=G02
2026-12-01 18:35:17 UTC  CROP  P28 P28_c02.jpg scan_box=465,1762,603,1847 size=700x431
2026-12-01 18:37:18 UTC  APPLY  places=23 changed=6 page_sha256=ca207307f836df836d98c9c844202b5fee3097e30dfdab811bd46a51563beacf answers_sha256=15a014868e683fe99354a707fa3f5bd434dedc8ea8c7b0d6cad1512bc8eadf52 unknown_commands=0
2026-12-01 18:37:18 UTC  DONE  all conditions hold
```
