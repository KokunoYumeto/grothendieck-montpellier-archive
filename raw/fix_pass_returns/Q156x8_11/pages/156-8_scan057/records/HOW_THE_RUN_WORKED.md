# How the run worked: Q156x8_11_156-8_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_11_156-8_057

Page: cote 156-8, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 14:28:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: P01 (none (G01 x0.82)).

## The log

```
2026-12-03 14:23:48 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=36
2026-12-03 14:24:43 UTC  CROP  P03 P03_c01.jpg scan_box=259,201,527,274 size=700x191
2026-12-03 14:24:44 UTC  CROP  P06 P06_c01.jpg scan_box=1000,422,1100,507 size=700x595
2026-12-03 14:24:44 UTC  CROP  P09 P09_c01.jpg scan_box=482,496,718,621 size=700x371
2026-12-03 14:24:44 UTC  CROP  P09 P09_c02.jpg scan_box=656,490,841,555 size=700x246
2026-12-03 14:24:44 UTC  CROP  P10 P10_c01.jpg scan_box=801,542,915,601 size=700x362
2026-12-03 14:24:44 UTC  CROP  P11 P11_c01.jpg scan_box=923,506,1059,591 size=700x438
2026-12-03 14:24:44 UTC  CROP  P12 P12_c01.jpg scan_box=291,643,725,723 size=700x129
2026-12-03 14:24:44 UTC  CROP  P13 P13_c01.jpg scan_box=804,714,953,790 size=700x357
2026-12-03 14:24:45 UTC  CROP  P14 P14_c01.jpg scan_box=1255,623,1580,719 size=700x207
2026-12-03 14:24:45 UTC  CROP  P15 P15_c01.jpg scan_box=983,763,1500,869 size=700x144
2026-12-03 14:24:45 UTC  CROP  P16 P16_c01.jpg scan_box=1097,1054,1200,1160 size=680x700
2026-12-03 14:24:45 UTC  CROP  P17 P17_c01.jpg scan_box=316,1218,528,1272 size=700x178
2026-12-03 14:24:45 UTC  CROP  P18 P18_c01.jpg scan_box=1343,1143,1495,1214 size=700x327
2026-12-03 14:24:45 UTC  CROP  P23 P23_c01.jpg scan_box=1195,1576,1303,1639 size=700x408
2026-12-03 14:24:45 UTC  CROP  P25 P25_c01.jpg scan_box=680,1687,800,1766 size=700x461
2026-12-03 14:24:46 UTC  CROP  P27 P27_c01.jpg scan_box=1013,1669,1120,1733 size=700x419
2026-12-03 14:24:46 UTC  CROP  P29 P29_c01.jpg scan_box=585,1772,857,1864 size=700x237
2026-12-03 14:24:46 UTC  CROP  P29 P29_c02.jpg scan_box=912,1738,1118,1822 size=700x285
2026-12-03 14:24:46 UTC  CROP  P30 P30_c01.jpg scan_box=1210,1816,1474,1894 size=700x207
2026-12-03 14:24:46 UTC  CROP  P33 P33_c01.jpg scan_box=511,2056,662,2142 size=700x399
2026-12-03 14:24:46 UTC  CROP  P36 P36_c01.jpg scan_box=680,2113,823,2228 size=700x563
2026-12-03 14:25:57 UTC  READINGS  places=23 letters=40 seen_sha256=e57313af33254f36171b250e4f92e547fd0d177d4ad371fbceecea6bdb70fe68
2026-12-03 14:27:11 UTC  CROP  P29 P29_c03.jpg scan_box=1196,1729,1285,1794 size=700x511
2026-12-03 14:27:11 UTC  CROP  X01 X01_c01.jpg scan_box=1122,1668,1202,1736 size=700x595 on=G04
2026-12-03 14:27:11 UTC  CROP  X02 X02_c01.jpg scan_box=448,2157,531,2224 size=700x565 on=G04
2026-12-03 14:28:30 UTC  APPLY  places=23 changed=9 page_sha256=ad8069aac041b858db2778b49ed5e66af3bf3af2808f48e77bd0f6fd619394d6 answers_sha256=1c2d16b69b6493d0a6e733cf0c312eb9d6fe68f2a4fae1067e2bb91bb8631674 unknown_commands=0
2026-12-03 14:28:30 UTC  DONE  all conditions hold
```
