# How the run worked: Q157x5a_06_157-5_559

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_06_157-5_559

Page: cote 157-5, scan 559. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:51 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-03 15:50:38 UTC  CROP  P01 P01_c01.jpg scan_box=1237,90,1394,198 size=700x482
2026-12-03 15:50:38 UTC  CROP  P02 P02_c01.jpg scan_box=626,269,746,367 size=700x572
2026-12-03 15:50:38 UTC  CROP  P03 P03_c01.jpg scan_box=239,383,571,478 size=700x200
2026-12-03 15:50:39 UTC  CROP  P05 P05_c01.jpg scan_box=646,450,763,544 size=700x562
2026-12-03 15:50:39 UTC  CROP  P06 P06_c01.jpg scan_box=1354,440,1642,553 size=700x275
2026-12-03 15:50:39 UTC  CROP  P07 P07_c01.jpg scan_box=596,641,900,767 size=700x290
2026-12-03 15:50:40 UTC  CROP  P09 P09_c01.jpg scan_box=1287,719,1509,827 size=700x341
2026-12-03 15:50:40 UTC  CROP  P15 P15_c01.jpg scan_box=1132,1505,1226,1612 size=615x700
2026-12-03 15:50:40 UTC  CROP  P16 P16_c01.jpg scan_box=1406,1478,1600,1613 size=700x487
2026-12-03 15:50:40 UTC  CROP  P18 P18_c01.jpg scan_box=1230,1888,1583,2000 size=700x222
2026-12-03 15:50:40 UTC  CROP  P19 P19_c01.jpg scan_box=253,2207,687,2342 size=700x218
2026-12-03 15:51:29 UTC  CROP  P16 P16_c02.jpg scan_box=615,769,822,876 size=700x362 on=G02
2026-12-03 15:51:29 UTC  CROP  P18 P18_c02.jpg scan_box=1460,1900,1584,1981 size=700x457
2026-12-03 15:51:44 UTC  READINGS  places=11 letters=11 seen_sha256=2036d6308daf785339a39a6ba41dd752bef4f83443d739387dc04947aca3ab8b
2026-12-03 15:52:53 UTC  CROP  X01 X01_c01.jpg scan_box=1114,345,1240,438 size=700x517 on=G02
2026-12-03 15:52:53 UTC  CROP  X02 X02_c01.jpg scan_box=496,659,612,754 size=700x573 on=G02
2026-12-03 15:52:53 UTC  CROP  X03 X03_c01.jpg scan_box=239,897,358,993 size=700x565 on=G02
2026-12-03 15:52:54 UTC  CROP  X04 X04_c01.jpg scan_box=923,833,1027,928 size=700x639 on=G02
2026-12-03 15:52:54 UTC  CROP  X05 X05_c01.jpg scan_box=892,1133,1026,1244 size=700x580 on=G03
2026-12-03 15:52:54 UTC  CROP  X06 X06_c01.jpg scan_box=751,1613,882,1742 size=700x689 on=G03
2026-12-03 15:52:54 UTC  CROP  X07 X07_c01.jpg scan_box=1582,1567,1670,1684 size=526x700 on=G03
2026-12-03 15:52:55 UTC  CROP  X08 X08_c01.jpg scan_box=718,1920,1093,2035 size=700x215 on=G04
2026-12-03 15:52:55 UTC  CROP  X09 X09_c01.jpg scan_box=1163,1990,1421,2067 size=700x209 on=G04
2026-12-03 15:52:55 UTC  CROP  X10 X10_c01.jpg scan_box=400,861,527,984 size=700x678 on=G02
2026-12-03 15:55:24 UTC  APPLY  places=11 changed=19 page_sha256=ba31ba8e2d064f2ab0e5fc7e4d195afb5105cdbea89787e6134b63da51eb20ca answers_sha256=8fb5ae89b00a5dc275a058556c01f3070b58282bf23119f101a0d7e45519bef2 unknown_commands=0
2026-12-03 15:55:24 UTC  DONE  all conditions hold
2026-12-03 15:55:51 UTC  DONE  all conditions hold
```
