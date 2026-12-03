# How the run worked: Q137_05_137_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_05_137_018

Page: cote 137, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:53:42 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=27
2026-12-03 11:54:36 UTC  CROP  P01 P01_c01.jpg scan_box=751,49,824,138 size=574x700
2026-12-03 11:54:36 UTC  CROP  P02 P02_c01.jpg scan_box=816,31,978,139 size=700x467
2026-12-03 11:54:36 UTC  CROP  P03 P03_c01.jpg scan_box=1173,35,1390,112 size=700x248
2026-12-03 11:54:36 UTC  CROP  P04 P04_c01.jpg scan_box=273,159,567,243 size=700x200
2026-12-03 11:54:37 UTC  CROP  P05 P05_c01.jpg scan_box=1007,149,1374,239 size=700x172
2026-12-03 11:54:37 UTC  CROP  P07 P07_c01.jpg scan_box=986,337,1378,429 size=700x164
2026-12-03 11:54:37 UTC  CROP  P09 P09_c01.jpg scan_box=255,602,426,848 size=487x700
2026-12-03 11:54:37 UTC  CROP  P09 P09_c02.jpg scan_box=643,601,994,797 size=700x391
2026-12-03 11:54:37 UTC  CROP  P10 P10_c01.jpg scan_box=472,887,674,974 size=700x301
2026-12-03 11:54:37 UTC  CROP  P12 P12_c01.jpg scan_box=460,1048,837,1147 size=700x184
2026-12-03 11:54:37 UTC  CROP  P13 P13_c01.jpg scan_box=254,1170,449,1246 size=700x273
2026-12-03 11:54:38 UTC  CROP  P14 P14_c01.jpg scan_box=714,1185,1276,1278 size=700x116
2026-12-03 11:54:38 UTC  CROP  P15 P15_c01.jpg scan_box=254,1332,437,1431 size=700x379
2026-12-03 11:54:38 UTC  CROP  P16 P16_c01.jpg scan_box=565,1433,897,1555 size=700x257
2026-12-03 11:54:38 UTC  CROP  P17 P17_c01.jpg scan_box=580,1553,900,1655 size=700x223
2026-12-03 11:54:38 UTC  CROP  P18 P18_c01.jpg scan_box=920,1549,1118,1644 size=700x336
2026-12-03 11:54:38 UTC  CROP  P19 P19_c01.jpg scan_box=666,1728,912,1813 size=700x242
2026-12-03 11:54:38 UTC  CROP  P20 P20_c01.jpg scan_box=405,1853,524,1940 size=700x512
2026-12-03 11:54:38 UTC  CROP  P22 P22_c01.jpg scan_box=736,1837,837,1915 size=700x541
2026-12-03 11:54:39 UTC  CROP  P23 P23_c01.jpg scan_box=1002,1824,1306,1900 size=700x175
2026-12-03 11:54:39 UTC  CROP  P25 P25_c01.jpg scan_box=532,1989,771,2092 size=700x302
2026-12-03 11:54:39 UTC  CROP  P26 P26_c01.jpg scan_box=981,2101,1351,2173 size=700x136
2026-12-03 11:54:39 UTC  CROP  P27 P27_c01.jpg scan_box=1359,2130,1470,2200 size=700x441
2026-12-03 11:55:44 UTC  CROP  P24 P24_c01.jpg scan_box=661,1904,887,2008 size=700x322
2026-12-03 11:55:44 UTC  CROP  P28 P28_c01.jpg scan_box=25,320,249,435 size=700x359 on=G01
2026-12-03 11:55:44 UTC  CROP  P29 P29_c01.jpg scan_box=1137,1418,1469,1557 size=700x293 on=G04
2026-12-03 11:56:22 UTC  READINGS  places=22 letters=43 seen_sha256=a82034abd8b8c3e7cc7bcf0f53600e1e1bab3b226e5bf3b7a0ee5c7dc5ab9843
2026-12-03 11:58:01 UTC  CROP  X01 X01_c01.jpg scan_box=968,1188,1269,1276 size=700x205 on=G03
2026-12-03 11:59:16 UTC  APPLY  places=22 changed=10 page_sha256=cddbdac165b969bef09fad3cc9d7c2fda5c43deef0d3d9700e9fcceb45801e5d answers_sha256=b6a66c553e0fa22606747b0812b2daff56ec4d337f439186f94d754dec9020ea unknown_commands=0
2026-12-03 11:59:16 UTC  DONE  all conditions hold
```
