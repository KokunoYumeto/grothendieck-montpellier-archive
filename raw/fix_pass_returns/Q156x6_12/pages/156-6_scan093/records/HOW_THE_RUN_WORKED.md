# How the run worked: Q156x6_12_156-6_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_12_156-6_093

Page: cote 156-6, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 09:52:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 12 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:33:25 UTC  PLACES  places=23 pictures=5 his=12 placed_by_map=30
2026-12-03 09:34:03 UTC  CROP  P01 P01_c01.jpg scan_box=680,138,915,240 size=700x304
2026-12-03 09:34:03 UTC  CROP  P02 P02_c01.jpg scan_box=564,225,703,299 size=700x373
2026-12-03 09:34:03 UTC  CROP  P03 P03_c01.jpg scan_box=1139,196,1276,298 size=700x521
2026-12-03 09:34:03 UTC  CROP  P04 P04_c01.jpg scan_box=1262,190,1493,252 size=700x188
2026-12-03 09:34:03 UTC  CROP  P06 P06_c01.jpg scan_box=424,608,703,687 size=700x198
2026-12-03 09:34:03 UTC  CROP  P07 P07_c01.jpg scan_box=1012,555,1410,649 size=700x165
2026-12-03 09:34:03 UTC  CROP  P08 P08_c01.jpg scan_box=1285,693,1655,784 size=700x172
2026-12-03 09:34:04 UTC  CROP  P09 P09_c01.jpg scan_box=286,878,423,954 size=700x388
2026-12-03 09:34:04 UTC  CROP  P10 P10_c01.jpg scan_box=553,854,751,938 size=700x297
2026-12-03 09:34:04 UTC  CROP  P11 P11_c01.jpg scan_box=851,805,1221,926 size=700x229
2026-12-03 09:34:04 UTC  CROP  P13 P13_c01.jpg scan_box=397,1051,783,1139 size=700x160
2026-12-03 09:34:04 UTC  CROP  P15 P15_c01.jpg scan_box=649,1160,896,1259 size=700x281
2026-12-03 09:34:04 UTC  CROP  P18 P18_c01.jpg scan_box=1114,1341,1225,1404 size=700x397
2026-12-03 09:34:04 UTC  CROP  P21 P21_c01.jpg scan_box=321,1607,665,1663 size=700x114
2026-12-03 09:34:05 UTC  CROP  P22 P22_c01.jpg scan_box=313,1549,770,1634 size=700x130
2026-12-03 09:35:50 UTC  CROP  P03 P03_c02.jpg scan_box=1193,226,1253,291 size=646x700
2026-12-03 09:35:51 UTC  CROP  P08 P08_c02.jpg scan_box=1013,648,1488,728 size=700x118
2026-12-03 09:35:51 UTC  CROP  P24 P24_c01.jpg scan_box=613,1904,712,1965 size=700x431
2026-12-03 09:35:51 UTC  CROP  P25 P25_c01.jpg scan_box=609,1991,869,2053 size=700x167
2026-12-03 09:35:51 UTC  CROP  P26 P26_c01.jpg scan_box=297,2088,535,2194 size=700x312
2026-12-03 09:35:51 UTC  CROP  P27 P27_c01.jpg scan_box=493,2089,612,2191 size=700x600
2026-12-03 09:35:51 UTC  CROP  P29 P29_c01.jpg scan_box=902,2158,1008,2249 size=700x601
2026-12-03 09:35:51 UTC  CROP  P30 P30_c01.jpg scan_box=1334,2168,1420,2276 size=557x700
2026-12-03 09:35:52 UTC  CROP  P31 P31_c01.jpg scan_box=0,2094,383,2358 size=700x483
2026-12-03 09:35:52 UTC  CROP  P32 P32_c01.jpg scan_box=243,1963,671,2246 size=700x463
2026-12-03 09:37:18 UTC  CROP  P31 P31_c02.jpg scan_box=304,996,467,1090 size=700x404 on=G03
2026-12-03 09:37:18 UTC  CROP  P06 P06_c02.jpg scan_box=1312,464,1578,556 size=700x242
2026-12-03 09:38:16 UTC  READINGS  places=23 letters=40 seen_sha256=1f72911273fcb2ea53485f5ccf3d1731a6b05020011819a720e9215324793190
2026-12-03 09:41:17 UTC  CROP  P03 P03_c03.jpg scan_box=264,318,337,396 size=655x700 on=G01
2026-12-03 09:46:23 UTC  APPLY  places=23 changed=16 page_sha256=9d2fe7362f3fff9d1cc32a8c1fdb67f199bcb31cf3a41d17469a9d1712f59fb4 answers_sha256=2f9c0f43d4804231d419f8a69d754217b051dd5d94e89b36ff6ab9da30eb35d7 unknown_commands=0
2026-12-03 09:46:23 UTC  DONE  all conditions hold
2026-12-03 09:48:05 UTC  DONE  all conditions hold
2026-12-03 09:52:07 UTC  DONE  all conditions hold
```
