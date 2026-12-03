# How the run worked: Q157x2_52_157-2_261

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_52_157-2_261

Page: cote 157-2, scan 261. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:21 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=23
2026-12-03 15:47:08 UTC  CROP  P01 P01_c01.jpg scan_box=1122,162,1198,222 size=700x553
2026-12-03 15:47:09 UTC  CROP  P06 P06_c01.jpg scan_box=1386,528,1484,591 size=700x450
2026-12-03 15:47:09 UTC  CROP  P08 P08_c01.jpg scan_box=571,788,706,866 size=700x404
2026-12-03 15:47:09 UTC  CROP  P09 P09_c01.jpg scan_box=910,772,1055,860 size=700x425
2026-12-03 15:47:10 UTC  CROP  P10 P10_c01.jpg scan_box=202,1093,426,1178 size=700x266
2026-12-03 15:47:10 UTC  CROP  P13 P13_c01.jpg scan_box=340,1334,441,1418 size=700x582
2026-12-03 15:47:10 UTC  CROP  P15 P15_c01.jpg scan_box=1211,1334,1393,1421 size=700x335
2026-12-03 15:47:11 UTC  CROP  P16 P16_c01.jpg scan_box=932,1445,1096,1550 size=700x448
2026-12-03 15:47:11 UTC  CROP  P18 P18_c01.jpg scan_box=330,1857,464,1937 size=700x418
2026-12-03 15:47:11 UTC  CROP  P19 P19_c01.jpg scan_box=1306,1913,1405,2035 size=568x700
2026-12-03 15:47:12 UTC  CROP  P22 P22_c01.jpg scan_box=458,2129,853,2204 size=700x133 on=G07
2026-12-03 15:48:00 UTC  CROP  X01 X01_c01.jpg scan_box=1222,2242,1327,2300 size=700x387 on=G07
2026-12-03 15:48:15 UTC  CROP  X01 X01_c02.jpg scan_box=1317,2225,1397,2291 size=700x578 on=G07
2026-12-03 15:48:33 UTC  READINGS  places=11 letters=11 seen_sha256=8b08b2c7f984c39278f7b8a682de0c63676418dab5d16f69b2cef563df940450
2026-12-03 15:49:48 UTC  CROP  X02 X02_c01.jpg scan_box=1411,1890,1563,1967 size=700x355 on=G07
2026-12-03 15:50:59 UTC  APPLY  places=11 changed=9 page_sha256=5e78d197ca6d2487752d06104199477c0576ebeea461a81cf830e788d63dc936 answers_sha256=7ee362d291542ff38a00d1e46992ca2d53006be65110dbcdfdded6cc51785e48 unknown_commands=0
2026-12-03 15:50:59 UTC  DONE  all conditions hold
2026-12-03 15:58:32 UTC  DONE  all conditions hold
```
