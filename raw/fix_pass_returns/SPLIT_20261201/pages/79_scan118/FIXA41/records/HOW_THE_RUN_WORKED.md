# How the run worked: FIXA41_79_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_118

Page: cote 79, scan 118. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:23:10 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=11
2026-12-01 15:23:32 UTC  CROP  P01 P01_c01.jpg scan_box=539,274,722,366 size=700x352
2026-12-01 15:23:32 UTC  CROP  P02 P02_c01.jpg scan_box=666,540,1180,634 size=700x128
2026-12-01 15:23:32 UTC  CROP  P03 P03_c01.jpg scan_box=705,643,1141,738 size=700x153
2026-12-01 15:23:32 UTC  CROP  P04 P04_c01.jpg scan_box=1181,637,1300,715 size=700x459
2026-12-01 15:23:32 UTC  CROP  P05 P05_c01.jpg scan_box=337,766,700,874 size=700x208
2026-12-01 15:23:32 UTC  CROP  P07 P07_c01.jpg scan_box=1046,840,1165,921 size=700x476
2026-12-01 15:23:32 UTC  CROP  P08 P08_c01.jpg scan_box=1345,820,1503,896 size=700x337
2026-12-01 15:23:32 UTC  CROP  P13 P13_c01.jpg scan_box=1466,1225,1615,1338 size=700x531
2026-12-01 15:23:33 UTC  CROP  P14 P14_c01.jpg scan_box=274,1557,625,1684 size=700x253
2026-12-01 15:23:33 UTC  CROP  P14 P14_c02.jpg scan_box=718,1523,1011,1633 size=700x263
2026-12-01 15:23:33 UTC  CROP  P14 P14_c03.jpg scan_box=711,1651,1062,1760 size=700x217
2026-12-01 15:23:33 UTC  CROP  P14 P14_c04.jpg scan_box=733,1747,1042,1852 size=700x238
2026-12-01 15:23:33 UTC  CROP  P14 P14_c05.jpg scan_box=1393,1593,1651,1684 size=700x247
2026-12-01 15:23:33 UTC  CROP  P15 P15_c01.jpg scan_box=1086,1920,1414,2066 size=700x312
2026-12-01 15:23:33 UTC  CROP  P16 P16_c01.jpg scan_box=567,2165,903,2273 size=700x225
2026-12-01 15:23:33 UTC  CROP  P16 P16_c02.jpg scan_box=962,2133,1225,2236 size=700x274
2026-12-01 15:23:33 UTC  CROP  P16 P16_c03.jpg scan_box=1238,2103,1656,2225 size=700x204
2026-12-01 15:23:33 UTC  CROP  P16 P16_c04.jpg scan_box=1307,2221,1670,2341 size=700x231
2026-12-01 15:23:33 UTC  CROP  P17 P17_c01.jpg scan_box=31,688,542,1175 size=700x667 on=page.jpg
2026-12-01 15:23:33 UTC  CROP  P17 P17_c02.jpg scan_box=19,1122,538,1616 size=700x666 on=page.jpg
2026-12-01 15:24:06 UTC  CROP  P17 P17_c03.jpg scan_box=374,692,674,1075 size=548x700 on=page.jpg
2026-12-01 15:24:06 UTC  CROP  P17 P17_c04.jpg scan_box=267,947,694,1298 size=700x575 on=page.jpg
2026-12-01 15:24:06 UTC  CROP  P17 P17_c05.jpg scan_box=123,1278,411,1612 size=604x700 on=page.jpg
2026-12-01 15:24:06 UTC  CROP  P04 P04_c02.jpg scan_box=1185,653,1289,710 size=700x384
2026-12-01 15:24:06 UTC  CROP  P14 P14_c06.jpg scan_box=1382,1590,1648,1682 size=700x242
2026-12-01 15:24:40 UTC  READINGS  places=12 letters=16 seen_sha256=23c1d9dbe40332b0d800404fbffd7a4140702c46329c1c02d1f6fe770f60dfde
2026-12-01 15:25:02 UTC  CROP  P17 P17_c06.jpg scan_box=279,716,682,1123 size=693x700 on=page.jpg
2026-12-01 15:25:02 UTC  CROP  P17 P17_c07.jpg scan_box=51,983,331,1318 size=585x700 on=page.jpg
2026-12-01 15:25:02 UTC  CROP  P17 P17_c08.jpg scan_box=438,545,705,820 size=680x700 on=page.jpg
2026-12-01 15:25:50 UTC  APPLY  places=12 changed=2 page_sha256=199f038bf32c8b5a41a9c74eda5d823aea11053d141b9c5244aab14328d76035 answers_sha256=69cb5da6bcd1d0cd7fdaa5c54f1eaf058ecf0797c98a29c5cf773cc10a402945 unknown_commands=0
2026-12-01 15:26:00 UTC  DONE  all conditions hold
2026-12-01 15:43:49 UTC  DONE  all conditions hold
```
