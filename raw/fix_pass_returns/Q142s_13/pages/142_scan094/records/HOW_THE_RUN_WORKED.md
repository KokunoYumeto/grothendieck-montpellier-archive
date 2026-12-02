# How the run worked: Q142s_13_142_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_13_142_094

Page: cote 142, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:59 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=27
2026-12-02 15:42:47 UTC  CROP  P03 P03_c01.jpg scan_box=661,158,741,232 size=700x648
2026-12-02 15:42:47 UTC  CROP  P04 P04_c01.jpg scan_box=767,234,955,311 size=700x287
2026-12-02 15:42:47 UTC  CROP  P09 P09_c01.jpg scan_box=952,705,1034,822 size=491x700
2026-12-02 15:42:47 UTC  CROP  P14 P14_c01.jpg scan_box=906,886,1079,974 size=700x356
2026-12-02 15:42:48 UTC  CROP  P16 P16_c01.jpg scan_box=638,1181,734,1269 size=700x642
2026-12-02 15:42:48 UTC  CROP  P18 P18_c01.jpg scan_box=1295,1619,1406,1737 size=658x700
2026-12-02 15:42:48 UTC  CROP  P19 P19_c01.jpg scan_box=837,1763,1030,1880 size=700x424
2026-12-02 15:42:48 UTC  CROP  P22 P22_c01.jpg scan_box=505,1977,658,2099 size=700x558
2026-12-02 15:42:48 UTC  CROP  P24 P24_c01.jpg scan_box=722,2025,1104,2112 size=700x159
2026-12-02 15:42:48 UTC  CROP  P25 P25_c01.jpg scan_box=1508,2013,1657,2107 size=700x442
2026-12-02 15:42:48 UTC  CROP  P28 P28_c01.jpg scan_box=1307,742,1657,1374 size=388x700 on=M01
2026-12-02 15:42:49 UTC  CROP  P29 P29_c01.jpg scan_box=17,393,566,926 size=700x680
2026-12-02 15:42:49 UTC  CROP  P30 P30_c01.jpg scan_box=19,920,321,1616 size=304x700
2026-12-02 15:42:49 UTC  CROP  P31 P31_c01.jpg scan_box=228,864,491,1314 size=409x700
2026-12-02 15:42:49 UTC  CROP  P02 P02_c01.jpg scan_box=1062,67,1228,152 size=700x358
2026-12-02 15:42:49 UTC  CROP  X02 X02_c01.jpg scan_box=17,1437,589,1965 size=700x646 on=M01
2026-12-02 15:45:29 UTC  READINGS  places=14 letters=15 seen_sha256=d88c481c1e943f91eb5d03a52e3ffbb5d3de13c04dd5a7f14347b96befdb394d
2026-12-02 15:46:43 UTC  CROP  P32 P32_c01.jpg scan_box=1383,1551,1620,1627 size=700x224 on=G03
2026-12-02 15:46:43 UTC  CROP  X01 X01_c01.jpg scan_box=1062,67,1228,152 size=700x358 on=G01
2026-12-02 15:49:17 UTC  APPLY  places=14 changed=13 page_sha256=29a410b2bb16c6fc6ccac1c05509ab1cdd1391936b1309a7d104485c9412a0ad answers_sha256=ffd9ac38d9b917d41cfba386f9059ffd4ce964b12c0046bcd7cfbb0c29b9c306 unknown_commands=0
2026-12-02 15:49:17 UTC  DONE  all conditions hold
```
