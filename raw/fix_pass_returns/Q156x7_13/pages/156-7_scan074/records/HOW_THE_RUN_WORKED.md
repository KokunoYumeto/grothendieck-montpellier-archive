# How the run worked: Q156x7_13_156-7_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_13_156-7_074

Page: cote 156-7, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 12:17:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:05:21 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=24
2026-12-03 12:07:01 UTC  CROP  P01 P01_c01.jpg scan_box=496,155,902,244 size=700x153
2026-12-03 12:07:01 UTC  CROP  P01 P01_c02.jpg scan_box=1047,170,1388,247 size=700x158
2026-12-03 12:07:01 UTC  CROP  P02 P02_c01.jpg scan_box=334,390,651,464 size=700x163
2026-12-03 12:07:01 UTC  CROP  P03 P03_c01.jpg scan_box=453,436,597,510 size=700x360
2026-12-03 12:07:01 UTC  CROP  P03 P03_c02.jpg scan_box=1045,422,1247,509 size=700x301
2026-12-03 12:07:02 UTC  CROP  P04 P04_c01.jpg scan_box=321,483,615,582 size=700x236
2026-12-03 12:07:02 UTC  CROP  P05 P05_c01.jpg scan_box=334,585,746,681 size=700x163
2026-12-03 12:07:02 UTC  CROP  P06 P06_c01.jpg scan_box=713,647,992,730 size=700x208
2026-12-03 12:07:02 UTC  CROP  P06 P06_c02.jpg scan_box=346,673,527,741 size=700x263
2026-12-03 12:07:02 UTC  CROP  P07 P07_c01.jpg scan_box=455,684,864,862 size=700x305
2026-12-03 12:07:02 UTC  CROP  P07 P07_c02.jpg scan_box=1270,649,1638,783 size=700x255
2026-12-03 12:07:02 UTC  CROP  P08 P08_c01.jpg scan_box=458,739,849,855 size=700x208
2026-12-03 12:07:03 UTC  CROP  P09 P09_c01.jpg scan_box=284,814,605,925 size=700x242
2026-12-03 12:07:03 UTC  CROP  P11 P11_c01.jpg scan_box=318,1380,565,1479 size=700x281
2026-12-03 12:07:03 UTC  CROP  P12 P12_c01.jpg scan_box=919,1331,1071,1417 size=700x396
2026-12-03 12:07:03 UTC  CROP  P13 P13_c01.jpg scan_box=332,1460,608,1550 size=700x228
2026-12-03 12:07:03 UTC  CROP  P14 P14_c01.jpg scan_box=339,1539,577,1621 size=700x241
2026-12-03 12:07:03 UTC  CROP  P15 P15_c01.jpg scan_box=615,1523,816,1606 size=700x289
2026-12-03 12:07:03 UTC  CROP  P16 P16_c01.jpg scan_box=1261,1447,1650,1541 size=700x169
2026-12-03 12:07:04 UTC  CROP  P17 P17_c01.jpg scan_box=484,1615,610,1693 size=700x433
2026-12-03 12:07:04 UTC  CROP  P18 P18_c01.jpg scan_box=1084,1563,1172,1636 size=700x581
2026-12-03 12:07:04 UTC  CROP  P19 P19_c01.jpg scan_box=692,1628,1070,1745 size=700x217
2026-12-03 12:07:04 UTC  CROP  P20 P20_c01.jpg scan_box=1033,1632,1239,1722 size=700x306
2026-12-03 12:07:04 UTC  CROP  P21 P21_c01.jpg scan_box=903,1744,1052,1835 size=700x428 on=G04
2026-12-03 12:07:04 UTC  CROP  P22 P22_c01.jpg scan_box=1069,1665,1661,1807 size=700x168
2026-12-03 12:07:05 UTC  CROP  P23 P23_c01.jpg scan_box=1207,1983,1669,2154 size=700x259
2026-12-03 12:07:05 UTC  CROP  P24 P24_c01.jpg scan_box=824,2154,1023,2240 size=700x303
2026-12-03 12:07:05 UTC  CROP  P26 P26_c01.jpg scan_box=34,506,331,695 size=700x445 on=G01
2026-12-03 12:08:49 UTC  READINGS  places=24 letters=47 seen_sha256=dba7096a32e4d0211b3fa2c6b49c2bccf6de715194fd010f0e8db4f295eba9d6
2026-12-03 12:09:16 UTC  CROP  P05 P05_c02.jpg scan_box=697,600,893,705 size=700x375
2026-12-03 12:09:16 UTC  CROP  P07 P07_c03.jpg scan_box=327,681,466,783 size=700x514 on=G02
2026-12-03 12:09:16 UTC  CROP  P23 P23_c02.jpg scan_box=879,2071,1624,2163 size=700x86
2026-12-03 12:09:16 UTC  CROP  X01 X01_c01.jpg scan_box=708,61,889,141 size=700x309 on=G01
2026-12-03 12:12:42 UTC  CROP  X02 X02_c01.jpg scan_box=1244,383,1672,498 size=700x188 on=G01
2026-12-03 12:16:13 UTC  APPLY  places=24 changed=16 page_sha256=6804949c337fed7d76b60b8df4fa1eeabcc47befda0f9e042a84839baf2ad75f answers_sha256=40e04a2c549f252f23dc416a60227b515d1497b3f4ac669cca404e0971b30875 unknown_commands=1
2026-12-03 12:16:13 UTC  DONE  all conditions hold
2026-12-03 12:17:02 UTC  APPLY  places=24 changed=16 page_sha256=302ffcd6357d64a48ea6079647e2d4f132b85d9b19e38161f1810710a44d51d0 answers_sha256=1ac65ea016c59208f3efd18ecf96dfcf410e513049ed18de4aeef662b4eef9cc unknown_commands=0
2026-12-03 12:17:02 UTC  DONE  all conditions hold
```
