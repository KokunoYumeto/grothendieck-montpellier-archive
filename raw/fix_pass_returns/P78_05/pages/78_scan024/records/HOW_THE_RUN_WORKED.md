# How the run worked: P78_05_78_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_05_78_024

Page: cote 78, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:40:02 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=28
2026-12-01 18:40:59 UTC  CROP  P01 P01_c01.jpg scan_box=382,84,468,164 size=700x651
2026-12-01 18:40:59 UTC  CROP  P02 P02_c01.jpg scan_box=492,91,629,180 size=700x455
2026-12-01 18:40:59 UTC  CROP  P07 P07_c01.jpg scan_box=1198,419,1348,500 size=700x378
2026-12-01 18:41:00 UTC  CROP  P08 P08_c01.jpg scan_box=610,521,741,601 size=700x427
2026-12-01 18:41:00 UTC  CROP  P09 P09_c01.jpg scan_box=1018,626,1152,706 size=700x418
2026-12-01 18:41:00 UTC  CROP  P13 P13_c01.jpg scan_box=667,925,900,1017 size=700x276
2026-12-01 18:41:01 UTC  CROP  P13 P13_c02.jpg scan_box=918,923,1072,990 size=700x305
2026-12-01 18:41:01 UTC  CROP  P15 P15_c01.jpg scan_box=853,1025,1164,1105 size=700x180
2026-12-01 18:41:02 UTC  CROP  P17 P17_c01.jpg scan_box=361,1077,494,1139 size=700x326
2026-12-01 18:41:03 UTC  CROP  P18 P18_c01.jpg scan_box=1279,1110,1404,1215 size=700x588
2026-12-01 18:41:03 UTC  CROP  P20 P20_c01.jpg scan_box=648,1445,870,1546 size=700x318
2026-12-01 18:41:05 UTC  CROP  P20 P20_c02.jpg scan_box=864,1470,995,1524 size=700x289
2026-12-01 18:41:06 UTC  CROP  P21 P21_c01.jpg scan_box=662,1566,891,1667 size=700x309
2026-12-01 18:41:06 UTC  CROP  P23 P23_c01.jpg scan_box=887,1705,999,1781 size=700x475
2026-12-01 18:41:07 UTC  CROP  P24 P24_c01.jpg scan_box=1001,1826,1243,1923 size=700x281
2026-12-01 18:41:07 UTC  CROP  P26 P26_c01.jpg scan_box=547,2043,633,2130 size=692x700
2026-12-01 18:41:08 UTC  CROP  P28 P28_c01.jpg scan_box=717,2149,1169,2259 size=700x170
2026-12-01 18:41:08 UTC  CROP  P29 P29_c01.jpg scan_box=210,2198,464,2312 size=700x314 on=G05
2026-12-01 18:42:27 UTC  READINGS  places=18 letters=36 seen_sha256=ea333052bad767a48b97f05f1b16aa28c418a9827f0f8604e9ed2d756a652147
2026-12-01 18:43:37 UTC  CROP  P08 P08_c02.jpg scan_box=740,536,872,636 size=700x530
2026-12-01 18:43:37 UTC  CROP  P21 P21_c02.jpg scan_box=772,1555,947,1660 size=700x420
2026-12-02 08:04:35 UTC  APPLY  places=18 changed=9 page_sha256=a95b89919516aea32a1c30bbcde33b3ae0dc4d28f45d0e75f2f0754b4683b488 answers_sha256=9e75759b07db3b73b586a264ca3d881e2d4e034e00530a94838d3fb63645f6a0 unknown_commands=0
2026-12-02 08:04:35 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:05:50 UTC  CROP  P22 P22_c01.jpg scan_box=843,1544,953,1643 size=700x630
2026-12-02 08:06:09 UTC  APPLY  places=18 changed=9 page_sha256=a95b89919516aea32a1c30bbcde33b3ae0dc4d28f45d0e75f2f0754b4683b488 answers_sha256=9e75759b07db3b73b586a264ca3d881e2d4e034e00530a94838d3fb63645f6a0 unknown_commands=0
2026-12-02 08:06:09 UTC  DONE  all conditions hold
2026-12-02 08:24:18 UTC  DONE  all conditions hold
```
