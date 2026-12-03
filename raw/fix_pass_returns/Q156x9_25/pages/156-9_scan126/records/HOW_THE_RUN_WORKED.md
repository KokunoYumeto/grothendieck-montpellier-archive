# How the run worked: Q156x9_25_156-9_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_25_156-9_126

Page: cote 156-9, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:19:28 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=16
2026-12-03 14:21:06 UTC  CROP  P01 P01_c01.jpg scan_box=447,89,833,162 size=700x132
2026-12-03 14:21:06 UTC  CROP  P02 P02_c01.jpg scan_box=1020,672,1318,770 size=700x230
2026-12-03 14:21:06 UTC  CROP  P03 P03_c01.jpg scan_box=927,775,1174,883 size=700x306
2026-12-03 14:21:06 UTC  CROP  P04 P04_c01.jpg scan_box=293,969,597,1071 size=700x235
2026-12-03 14:21:06 UTC  CROP  P05 P05_c01.jpg scan_box=332,1274,899,1406 size=700x163
2026-12-03 14:21:07 UTC  CROP  P06 P06_c01.jpg scan_box=888,1240,990,1321 size=700x556
2026-12-03 14:21:07 UTC  CROP  P07 P07_c01.jpg scan_box=1087,1351,1189,1421 size=700x480
2026-12-03 14:21:07 UTC  CROP  P08 P08_c01.jpg scan_box=795,1765,992,1856 size=700x323 on=G04
2026-12-03 14:21:07 UTC  CROP  P10 P10_c01.jpg scan_box=1528,1708,1666,1831 size=700x624 on=G04
2026-12-03 14:21:07 UTC  CROP  P11 P11_c01.jpg scan_box=775,1905,884,1969 size=700x411 on=G04
2026-12-03 14:21:07 UTC  CROP  P12 P12_c01.jpg scan_box=733,1990,825,2081 size=700x692
2026-12-03 14:21:07 UTC  CROP  P13 P13_c01.jpg scan_box=1402,2030,1665,2167 size=700x365
2026-12-03 14:21:08 UTC  CROP  P14 P14_c01.jpg scan_box=830,2157,996,2265 size=700x455
2026-12-03 14:21:08 UTC  CROP  P15 P15_c01.jpg scan_box=1175,2144,1512,2270 size=700x262
2026-12-03 14:21:08 UTC  CROP  P16 P16_c01.jpg scan_box=768,2241,1202,2347 size=700x171
2026-12-03 14:22:06 UTC  READINGS  places=15 letters=19 seen_sha256=4a8720526ee28af1cabe3fe3c6484eae7d6241087902bd8318615a6a81147ed7
2026-12-03 14:22:07 UTC  CROP  P09 P09_c01.jpg scan_box=1192,1711,1469,1818 size=700x270 on=G04
2026-12-03 14:23:33 UTC  CROP  X01 X01_c01.jpg scan_box=1223,1114,1415,1196 size=700x299 on=G02
2026-12-03 14:24:58 UTC  APPLY  places=15 changed=14 page_sha256=a87526e6bc4b5a208b1de2b19f1769c4cc091c4d6d7643ec4798697359dbdade answers_sha256=80244238cbc6d16fe957ab6339753fe92aee673e3648c2c172335c948adb53e2 unknown_commands=0
2026-12-03 14:24:59 UTC  DONE  all conditions hold
```
