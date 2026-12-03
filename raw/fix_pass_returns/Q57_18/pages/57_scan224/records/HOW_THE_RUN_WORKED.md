# How the run worked: Q57_18_57_224

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_18_57_224

Page: cote 57, scan 224. Written by tools/done.py from out/progress.log, 2026-12-03 14:37:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:27:07 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-03 14:27:53 UTC  CROP  P01 P01_c01.jpg scan_box=1132,218,1232,287 size=700x483
2026-12-03 14:27:53 UTC  CROP  P03 P03_c01.jpg scan_box=391,386,568,486 size=700x395
2026-12-03 14:27:53 UTC  CROP  P04 P04_c01.jpg scan_box=653,404,893,482 size=700x228
2026-12-03 14:27:53 UTC  CROP  P05 P05_c01.jpg scan_box=1410,420,1629,492 size=700x230
2026-12-03 14:27:54 UTC  CROP  P06 P06_c01.jpg scan_box=808,511,971,576 size=700x279
2026-12-03 14:27:54 UTC  CROP  P07 P07_c01.jpg scan_box=710,573,941,665 size=700x279
2026-12-03 14:27:54 UTC  CROP  P08 P08_c01.jpg scan_box=962,566,1264,674 size=700x250
2026-12-03 14:27:54 UTC  CROP  P09 P09_c01.jpg scan_box=607,694,734,765 size=700x391
2026-12-03 14:27:54 UTC  CROP  P10 P10_c01.jpg scan_box=1143,670,1615,777 size=700x159
2026-12-03 14:27:54 UTC  CROP  P11 P11_c01.jpg scan_box=938,803,1057,877 size=700x435
2026-12-03 14:27:54 UTC  CROP  P12 P12_c01.jpg scan_box=683,883,835,952 size=700x318
2026-12-03 14:27:55 UTC  CROP  P13 P13_c01.jpg scan_box=961,1006,1244,1086 size=700x198
2026-12-03 14:27:55 UTC  CROP  P15 P15_c01.jpg scan_box=638,1307,1200,1420 size=700x141
2026-12-03 14:27:55 UTC  CROP  P16 P16_c01.jpg scan_box=627,1661,1181,1797 size=700x172
2026-12-03 14:27:55 UTC  CROP  P16 P16_c02.jpg scan_box=1332,1678,1678,1854 size=700x356
2026-12-03 14:27:55 UTC  CROP  P16 P16_c03.jpg scan_box=606,1442,1152,1535 size=700x119
2026-12-03 14:27:55 UTC  CROP  P17 P17_c01.jpg scan_box=807,1965,1418,2043 size=700x89
2026-12-03 14:27:56 UTC  CROP  P18 P18_c01.jpg scan_box=1425,1961,1671,2046 size=700x242
2026-12-03 14:27:56 UTC  CROP  P19 P19_c01.jpg scan_box=87,1290,566,1435 size=700x212 on=page.jpg
2026-12-03 14:28:50 UTC  CROP  P18 P18_c02.jpg scan_box=492,2019,1085,2149 size=700x153 on=page.jpg
2026-12-03 14:28:50 UTC  CROP  P18 P18_c03.jpg scan_box=1085,2019,1674,2149 size=700x154 on=page.jpg
2026-12-03 14:28:50 UTC  CROP  P16 P16_c04.jpg scan_box=1188,1565,1532,1662 size=700x197
2026-12-03 14:29:20 UTC  READINGS  places=18 letters=35 seen_sha256=483576defbef1857437774e2be5c5ee5d28d656cb11748d7f191cf1908cdcd8f
2026-12-03 14:31:16 UTC  APPLY  places=18 changed=7 page_sha256=03aeb8f57402645345ef539c369458c6fc9cb8c412d5b66c21a429a4ca31e53f answers_sha256=1561f157620ee81bef06bb6691975ea38651d415567dd73eaebfe311c045a005 unknown_commands=0
2026-12-03 14:31:16 UTC  DONE  all conditions hold
2026-12-03 14:37:52 UTC  DONE  all conditions hold
```
