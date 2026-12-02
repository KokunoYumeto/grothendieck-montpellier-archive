# How the run worked: Q121_12_121_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_12_121_022

Page: cote 121, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:53 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=26
2026-12-02 09:07:48 UTC  CROP  P01 P01_c01.jpg scan_box=808,41,1091,130 size=700x220
2026-12-02 09:07:48 UTC  CROP  P03 P03_c01.jpg scan_box=1444,216,1558,300 size=700x516
2026-12-02 09:07:49 UTC  CROP  P08 P08_c01.jpg scan_box=439,700,647,763 size=700x212
2026-12-02 09:07:49 UTC  CROP  P09 P09_c01.jpg scan_box=1155,874,1286,993 size=700x636
2026-12-02 09:07:49 UTC  CROP  P10 P10_c01.jpg scan_box=426,965,586,1059 size=700x411
2026-12-02 09:07:49 UTC  CROP  P13 P13_c01.jpg scan_box=893,1121,1170,1191 size=700x177
2026-12-02 09:07:49 UTC  CROP  P13 P13_c02.jpg scan_box=1423,1142,1601,1214 size=700x283
2026-12-02 09:07:49 UTC  CROP  P15 P15_c01.jpg scan_box=743,1323,881,1414 size=700x462
2026-12-02 09:07:49 UTC  CROP  P16 P16_c01.jpg scan_box=1002,1342,1664,1413 size=700x75
2026-12-02 09:07:50 UTC  CROP  P18 P18_c01.jpg scan_box=1362,1420,1491,1505 size=700x461
2026-12-02 09:07:50 UTC  CROP  P19 P19_c01.jpg scan_box=734,1570,1236,1649 size=700x110
2026-12-02 09:07:50 UTC  CROP  P19 P19_c02.jpg scan_box=975,1640,1176,1703 size=700x219
2026-12-02 09:07:50 UTC  CROP  P21 P21_c01.jpg scan_box=1033,1709,1268,1805 size=700x286
2026-12-02 09:07:50 UTC  CROP  P23 P23_c01.jpg scan_box=832,1842,1088,1934 size=700x252
2026-12-02 09:07:50 UTC  CROP  P24 P24_c01.jpg scan_box=1125,1858,1273,1935 size=700x364
2026-12-02 09:14:17 UTC  READINGS  places=14 letters=26 seen_sha256=5ee24c648130ee4cf3a3d1097d045bd264ca0f32e1b43f397f248a916806f19f
2026-12-02 09:15:55 UTC  CROP  X01 X01_c01.jpg scan_box=693,1524,750,1701 size=225x700 on=G05
2026-12-02 09:15:55 UTC  CROP  P07 P07_c01.jpg scan_box=1461,508,1638,578 size=700x277 on=G02
2026-12-02 09:17:36 UTC  APPLY  places=14 changed=10 page_sha256=7b66b454c5e919c01b3712d647b97b3b6c36bda4998778c7cd5cbf2e403c1eda answers_sha256=cc80614a462954c4a832ef659fc8ad8fd3dc69c0cd43792fdd1594910cc0134b unknown_commands=0
2026-12-02 09:17:37 UTC  DONE  all conditions hold
2026-12-02 09:51:24 UTC  DONE  all conditions hold
```
