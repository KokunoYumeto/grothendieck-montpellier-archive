# How the run worked: Q46_08_46_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_08_46_093

Page: cote 46, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:15 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=25
2026-12-03 15:20:20 UTC  CROP  P01 P01_c01.jpg scan_box=286,52,633,113 size=700x123
2026-12-03 15:20:21 UTC  CROP  P02 P02_c01.jpg scan_box=722,121,825,182 size=700x415
2026-12-03 15:20:21 UTC  CROP  P02 P02_c02.jpg scan_box=928,113,1099,184 size=700x291
2026-12-03 15:20:21 UTC  CROP  P03 P03_c01.jpg scan_box=592,221,1101,295 size=700x102
2026-12-03 15:20:21 UTC  CROP  P04 P04_c01.jpg scan_box=607,511,1226,596 size=700x96
2026-12-03 15:20:22 UTC  CROP  P05 P05_c01.jpg scan_box=308,597,769,726 size=700x196 on=G02
2026-12-03 15:20:22 UTC  CROP  P07 P07_c01.jpg scan_box=969,746,1207,800 size=700x159
2026-12-03 15:20:22 UTC  CROP  P09 P09_c01.jpg scan_box=1002,918,1089,988 size=700x563
2026-12-03 15:20:22 UTC  CROP  P10 P10_c01.jpg scan_box=381,1022,572,1105 size=700x304
2026-12-03 15:20:22 UTC  CROP  P12 P12_c01.jpg scan_box=919,1233,1084,1293 size=700x255
2026-12-03 15:20:23 UTC  CROP  P13 P13_c01.jpg scan_box=1244,1208,1378,1290 size=700x428
2026-12-03 15:20:23 UTC  CROP  P13 P13_c02.jpg scan_box=1442,1208,1578,1289 size=700x417
2026-12-03 15:20:23 UTC  CROP  P14 P14_c01.jpg scan_box=1005,1406,1125,1486 size=700x467
2026-12-03 15:20:23 UTC  CROP  P15 P15_c01.jpg scan_box=403,1535,835,1633 size=700x159
2026-12-03 15:20:24 UTC  CROP  P16 P16_c01.jpg scan_box=1124,1512,1314,1575 size=700x232
2026-12-03 15:20:24 UTC  CROP  P17 P17_c01.jpg scan_box=405,1645,529,1717 size=700x406
2026-12-03 15:20:24 UTC  CROP  P20 P20_c01.jpg scan_box=425,1719,678,1809 size=700x249
2026-12-03 15:20:24 UTC  CROP  P21 P21_c01.jpg scan_box=614,1705,680,1760 size=700x583
2026-12-03 15:20:25 UTC  CROP  P22 P22_c01.jpg scan_box=1342,1665,1630,1740 size=700x182
2026-12-03 15:20:25 UTC  CROP  P23 P23_c01.jpg scan_box=879,1864,1154,1948 size=700x214
2026-12-03 15:20:25 UTC  CROP  P23 P23_c02.jpg scan_box=938,1950,1172,2029 size=700x236
2026-12-03 15:20:25 UTC  CROP  P24 P24_c01.jpg scan_box=1038,2035,1157,2100 size=700x382
2026-12-03 15:22:05 UTC  CROP  P09 P09_c02.jpg scan_box=303,306,373,366 size=700x600 on=G02
2026-12-03 15:22:57 UTC  READINGS  places=19 letters=37 seen_sha256=a96fc0ee71e5b4dff4a7d7aa5f8a33f105beaa14f7efa8a029e45e3aaca16f1a
2026-12-03 15:25:08 UTC  CROP  X01 X01_c01.jpg scan_box=959,1009,1178,1101 size=700x294 on=G04
2026-12-03 15:26:28 UTC  APPLY  places=19 changed=17 page_sha256=3d5b8436d82f647b8a30f14a882846c6eb9094de3ac08a970b918873057a69ec answers_sha256=bc009d6ab541e9f544de7ae6039cf2b72aace09bb871eea0fa608a4e6e3e13f6 unknown_commands=0
2026-12-03 15:26:38 UTC  DONE  all conditions hold
2026-12-03 15:37:04 UTC  DONE  all conditions hold
```
