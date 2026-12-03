# How the run worked: Q137_05_137_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_05_137_020

Page: cote 137, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 12:10:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:05:18 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=24
2026-12-03 12:06:14 UTC  CROP  P01 P01_c01.jpg scan_box=673,64,769,133 size=700x503
2026-12-03 12:06:14 UTC  CROP  P02 P02_c01.jpg scan_box=799,24,1306,158 size=700x185
2026-12-03 12:06:14 UTC  CROP  P03 P03_c01.jpg scan_box=270,218,474,331 size=700x388
2026-12-03 12:06:14 UTC  CROP  P04 P04_c01.jpg scan_box=495,175,1062,304 size=700x159
2026-12-03 12:06:14 UTC  CROP  P05 P05_c01.jpg scan_box=899,237,1126,314 size=700x237
2026-12-03 12:06:14 UTC  CROP  P06 P06_c01.jpg scan_box=1134,243,1328,309 size=700x238
2026-12-03 12:06:14 UTC  CROP  P07 P07_c01.jpg scan_box=288,344,966,433 size=700x92
2026-12-03 12:06:15 UTC  CROP  P08 P08_c01.jpg scan_box=286,433,879,521 size=700x104
2026-12-03 12:06:15 UTC  CROP  P09 P09_c01.jpg scan_box=921,417,1296,514 size=700x181
2026-12-03 12:06:15 UTC  CROP  P10 P10_c01.jpg scan_box=402,509,850,590 size=700x127
2026-12-03 12:06:15 UTC  CROP  P11 P11_c01.jpg scan_box=305,606,536,709 size=700x312
2026-12-03 12:06:15 UTC  CROP  P12 P12_c01.jpg scan_box=593,602,860,697 size=700x249
2026-12-03 12:06:15 UTC  CROP  P13 P13_c01.jpg scan_box=897,568,1053,672 size=700x467
2026-12-03 12:06:15 UTC  CROP  P14 P14_c01.jpg scan_box=938,620,1294,690 size=700x138
2026-12-03 12:06:16 UTC  CROP  P15 P15_c01.jpg scan_box=468,720,736,823 size=700x269
2026-12-03 12:06:16 UTC  CROP  P16 P16_c01.jpg scan_box=762,729,941,820 size=700x356
2026-12-03 12:06:16 UTC  CROP  P18 P18_c01.jpg scan_box=286,1069,457,1156 size=700x356 on=G03
2026-12-03 12:06:16 UTC  CROP  P19 P19_c01.jpg scan_box=1182,1245,1401,1314 size=700x221
2026-12-03 12:06:16 UTC  CROP  P20 P20_c01.jpg scan_box=402,1395,797,1515 size=700x213
2026-12-03 12:06:16 UTC  CROP  P20 P20_c02.jpg scan_box=908,1397,1391,1516 size=700x172
2026-12-03 12:06:16 UTC  CROP  P21 P21_c01.jpg scan_box=572,1477,1031,1659 size=700x278 on=page.jpg
2026-12-03 12:06:16 UTC  CROP  P22 P22_c01.jpg scan_box=1075,1744,1227,1805 size=700x281
2026-12-03 12:06:17 UTC  CROP  P23 P23_c01.jpg scan_box=957,1813,1111,1893 size=700x364 on=G04
2026-12-03 12:07:39 UTC  READINGS  places=20 letters=40 seen_sha256=255af020b730544f946265da0e67a683665eda6ee5cd12bc5c25e6b4815016c7
2026-12-03 12:10:32 UTC  APPLY  places=20 changed=7 page_sha256=2883049ce796c2416be92ca0b958152586991164bdf3bdb70feb06fc166bec60 answers_sha256=6386d031f65c5d945a8bfcd213f0ec093abf750aafd8fafd33d827471f9083f7 unknown_commands=0
2026-12-03 12:10:32 UTC  DONE  all conditions hold
```
