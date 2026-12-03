# How the run worked: Q46_09_46_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_09_46_005

Page: cote 46, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:56:46 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=15
2026-12-03 14:57:32 UTC  CROP  P01 P01_c01.jpg scan_box=172,115,245,186 size=700x681
2026-12-03 14:57:33 UTC  CROP  P02 P02_c01.jpg scan_box=472,104,841,199 size=700x180
2026-12-03 14:57:33 UTC  CROP  P06 P06_c01.jpg scan_box=820,571,905,641 size=700x576
2026-12-03 14:57:33 UTC  CROP  P08 P08_c01.jpg scan_box=1131,879,1364,983 size=700x312
2026-12-03 14:57:33 UTC  CROP  P09 P09_c01.jpg scan_box=639,1045,721,1089 size=700x376
2026-12-03 14:57:33 UTC  CROP  P10 P10_c01.jpg scan_box=710,1455,1255,1536 size=700x104
2026-12-03 14:57:34 UTC  CROP  P10 P10_c02.jpg scan_box=1244,1409,1717,1543 size=700x198
2026-12-03 14:57:34 UTC  CROP  P11 P11_c01.jpg scan_box=929,1519,1337,1592 size=700x125
2026-12-03 14:57:34 UTC  CROP  P12 P12_c01.jpg scan_box=250,1757,384,1839 size=700x428
2026-12-03 14:57:34 UTC  CROP  P13 P13_c01.jpg scan_box=1550,1795,1706,1875 size=700x359
2026-12-03 14:57:34 UTC  CROP  P14 P14_c01.jpg scan_box=561,1920,887,2007 size=700x187
2026-12-03 14:58:23 UTC  READINGS  places=11 letters=21 seen_sha256=426a183726f219ef94d54d65042c6830b60551358147373ca43cb72b1ff57644
2026-12-03 14:59:41 UTC  CROP  X01 X01_c01.jpg scan_box=1597,1382,1695,1475 size=700x664 on=G04
2026-12-03 15:00:16 UTC  APPLY  places=11 changed=10 page_sha256=9fa671f181928d309caf32b16d6f7bb34ef5d884cd4efa9ce76254ff90ae302f answers_sha256=28c51f09a3963e4add28e9c44842de7a8dca77f7319951db4bd80aac67b1d050 unknown_commands=0
2026-12-03 15:00:16 UTC  DONE  all conditions hold
```
