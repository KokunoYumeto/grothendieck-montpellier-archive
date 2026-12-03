# How the run worked: Q57_18_57_220

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_18_57_220

Page: cote 57, scan 220. Written by tools/done.py from out/progress.log, 2026-12-03 14:16:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:56 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=30
2026-12-03 14:12:59 UTC  CROP  P01 P01_c01.jpg scan_box=1097,21,1479,116 size=700x174
2026-12-03 14:13:00 UTC  CROP  P02 P02_c01.jpg scan_box=803,106,986,201 size=700x363
2026-12-03 14:13:00 UTC  CROP  P06 P06_c01.jpg scan_box=1436,275,1561,343 size=700x381
2026-12-03 14:13:00 UTC  CROP  P07 P07_c01.jpg scan_box=1563,269,1617,354 size=445x700
2026-12-03 14:13:00 UTC  CROP  P08 P08_c01.jpg scan_box=1600,281,1637,345 size=405x700
2026-12-03 14:13:00 UTC  CROP  P11 P11_c01.jpg scan_box=934,383,1078,482 size=700x481
2026-12-03 14:13:00 UTC  CROP  P12 P12_c01.jpg scan_box=683,578,879,663 size=700x304
2026-12-03 14:13:01 UTC  CROP  P12 P12_c02.jpg scan_box=1094,580,1264,671 size=700x375
2026-12-03 14:13:01 UTC  CROP  P13 P13_c01.jpg scan_box=247,704,392,801 size=700x468
2026-12-03 14:13:01 UTC  CROP  P14 P14_c01.jpg scan_box=575,694,954,792 size=700x181
2026-12-03 14:13:01 UTC  CROP  P15 P15_c01.jpg scan_box=355,855,510,936 size=700x366
2026-12-03 14:13:01 UTC  CROP  P16 P16_c01.jpg scan_box=513,846,575,944 size=443x700
2026-12-03 14:13:01 UTC  CROP  P18 P18_c01.jpg scan_box=549,945,749,1036 size=700x318
2026-12-03 14:13:02 UTC  CROP  P21 P21_c01.jpg scan_box=856,1045,972,1134 size=700x537
2026-12-03 14:13:02 UTC  CROP  P22 P22_c01.jpg scan_box=1208,1042,1463,1158 size=700x318
2026-12-03 14:13:02 UTC  CROP  P23 P23_c01.jpg scan_box=348,1178,1016,1270 size=700x96
2026-12-03 14:13:02 UTC  CROP  P24 P24_c01.jpg scan_box=763,1256,893,1336 size=700x431
2026-12-03 14:13:02 UTC  CROP  P26 P26_c01.jpg scan_box=799,1457,1041,1548 size=700x263
2026-12-03 14:13:02 UTC  CROP  P26 P26_c02.jpg scan_box=1084,1455,1298,1580 size=700x409
2026-12-03 14:13:03 UTC  CROP  P27 P27_c01.jpg scan_box=371,1615,556,1672 size=700x216
2026-12-03 14:13:03 UTC  CROP  P30 P30_c01.jpg scan_box=661,1829,957,1921 size=700x218
2026-12-03 14:13:03 UTC  CROP  P30 P30_c02.jpg scan_box=1384,1818,1637,1926 size=700x299
2026-12-03 14:14:08 UTC  READINGS  places=22 letters=42 seen_sha256=335858bf67ed00834ddd21722f44b69616df5b91f595413b08ccb986ab6c6c9e
2026-12-03 14:15:04 UTC  CROP  P06 P06_c02.jpg scan_box=1348,271,1554,344 size=700x248
2026-12-03 14:15:04 UTC  CROP  X01 X01_c01.jpg scan_box=1141,1614,1248,1694 size=700x523 on=G04
2026-12-03 14:15:04 UTC  CROP  X02 X02_c01.jpg scan_box=870,1728,985,1800 size=700x438 on=G04
2026-12-03 14:16:40 UTC  APPLY  places=22 changed=9 page_sha256=73c424f99444f8fce9b72aec11e3bfd28f260ecb4240c726868295c49e5dd399 answers_sha256=b4957a8135cd871cb8c059a5760d0846d73d52a2a8de3597dabcd483036e7947 unknown_commands=0
2026-12-03 14:16:40 UTC  DONE  all conditions hold
```
