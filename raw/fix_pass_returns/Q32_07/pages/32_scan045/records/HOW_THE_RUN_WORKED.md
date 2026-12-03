# How the run worked: Q32_07_32_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_07_32_045

Page: cote 32, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:09 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-03 20:39:23 UTC  CROP  P01 P01_c01.jpg scan_box=352,88,488,155 size=700x345
2026-12-03 20:39:23 UTC  CROP  P02 P02_c01.jpg scan_box=710,92,861,158 size=700x306
2026-12-03 20:39:23 UTC  CROP  P04 P04_c01.jpg scan_box=518,156,722,234 size=700x268
2026-12-03 20:39:23 UTC  CROP  P05 P05_c01.jpg scan_box=609,237,852,428 size=700x550
2026-12-03 20:39:24 UTC  CROP  P06 P06_c01.jpg scan_box=1256,399,1401,460 size=700x294
2026-12-03 20:39:24 UTC  CROP  P07 P07_c01.jpg scan_box=489,447,901,518 size=700x121
2026-12-03 20:39:24 UTC  CROP  P08 P08_c01.jpg scan_box=377,516,525,602 size=700x407
2026-12-03 20:39:24 UTC  CROP  P08 P08_c02.jpg scan_box=767,504,966,605 size=700x355
2026-12-03 20:39:24 UTC  CROP  P08 P08_c03.jpg scan_box=967,505,1105,603 size=700x497
2026-12-03 20:39:24 UTC  CROP  P08 P08_c04.jpg scan_box=1090,509,1236,596 size=700x417
2026-12-03 20:39:24 UTC  CROP  P10 P10_c01.jpg scan_box=1121,592,1667,673 size=700x104
2026-12-03 20:39:24 UTC  CROP  P11 P11_c01.jpg scan_box=563,684,786,756 size=700x226
2026-12-03 20:39:24 UTC  CROP  P12 P12_c01.jpg scan_box=13,636,339,1015 size=602x700 on=page.jpg
2026-12-03 20:39:24 UTC  CROP  P13 P13_c01.jpg scan_box=487,730,836,829 size=700x199
2026-12-03 20:39:24 UTC  CROP  P14 P14_c01.jpg scan_box=622,838,888,918 size=700x211
2026-12-03 20:39:24 UTC  CROP  P14 P14_c02.jpg scan_box=894,829,1064,922 size=700x383
2026-12-03 20:39:24 UTC  CROP  P14 P14_c03.jpg scan_box=1063,828,1325,923 size=700x254
2026-12-03 20:39:25 UTC  CROP  P15 P15_c01.jpg scan_box=384,922,637,1013 size=700x252
2026-12-03 20:39:25 UTC  CROP  P16 P16_c01.jpg scan_box=627,995,755,1074 size=700x432
2026-12-03 20:39:25 UTC  CROP  P17 P17_c01.jpg scan_box=751,1000,1251,1061 size=700x85
2026-12-03 20:39:25 UTC  CROP  P17 P17_c02.jpg scan_box=1231,981,1670,1075 size=700x150
2026-12-03 20:39:25 UTC  CROP  P25 P25_c01.jpg scan_box=1078,500,1276,645 size=700x513 on=page.jpg
2026-12-03 20:39:25 UTC  CROP  P26 P26_c01.jpg scan_box=1473,717,1679,943 size=638x700 on=page.jpg
2026-12-03 20:41:06 UTC  CROP  P25 P25_c02.jpg scan_box=16,673,300,1001 size=606x700 on=page.jpg
2026-12-03 20:41:36 UTC  READINGS  places=17 letters=32 seen_sha256=83925e7e4bf11b01cb4bdbbeaac57708e575d19e5b6eed3b1698ce9e1ea1ef84
2026-12-03 20:41:45 UTC  CROP  X01 X01_c01.jpg scan_box=1157,912,1290,986 size=700x389 on=G04
2026-12-03 20:42:18 UTC  APPLY  places=17 changed=4 page_sha256=9850309c71db3d6801af4ad323f6e249912c64b3303a89f4318a8943c8e16bc2 answers_sha256=66f46f5ecd3efce247c11b90dea0b80286c3b6a7b6a499b099a5018e6dff57ba unknown_commands=0
2026-12-03 20:42:18 UTC  DONE  all conditions hold
2026-12-03 20:44:46 UTC  DONE  all conditions hold
```
