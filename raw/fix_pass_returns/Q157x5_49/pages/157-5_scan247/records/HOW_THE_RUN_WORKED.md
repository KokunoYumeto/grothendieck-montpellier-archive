# How the run worked: Q157x5_49_157-5_247

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_49_157-5_247

Page: cote 157-5, scan 247. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:20 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=33
2026-12-03 15:48:46 UTC  CROP  P02 P02_c01.jpg scan_box=339,181,530,260 size=700x290
2026-12-03 15:48:46 UTC  CROP  P03 P03_c01.jpg scan_box=177,268,296,339 size=700x418
2026-12-03 15:48:46 UTC  CROP  P04 P04_c01.jpg scan_box=1286,243,1497,323 size=700x265
2026-12-03 15:48:46 UTC  CROP  P05 P05_c01.jpg scan_box=1494,254,1557,334 size=551x700
2026-12-03 15:48:46 UTC  CROP  P09 P09_c01.jpg scan_box=1256,523,1556,602 size=700x184
2026-12-03 15:48:47 UTC  CROP  P10 P10_c01.jpg scan_box=927,584,1288,716 size=700x256
2026-12-03 15:48:47 UTC  CROP  P14 P14_c01.jpg scan_box=129,912,430,1007 size=700x221
2026-12-03 15:48:47 UTC  CROP  P15 P15_c01.jpg scan_box=1060,870,1652,1000 size=700x154
2026-12-03 15:48:47 UTC  CROP  P16 P16_c01.jpg scan_box=494,964,925,1084 size=700x195
2026-12-03 15:48:47 UTC  CROP  P16 P16_c02.jpg scan_box=1000,983,1455,1077 size=700x145
2026-12-03 15:48:48 UTC  CROP  P20 P20_c01.jpg scan_box=198,1263,552,1341 size=700x154
2026-12-03 15:48:48 UTC  CROP  P26 P26_c01.jpg scan_box=1144,1590,1256,1670 size=700x500
2026-12-03 15:48:48 UTC  CROP  P27 P27_c01.jpg scan_box=810,1689,1013,1778 size=700x307
2026-12-03 15:48:48 UTC  CROP  P28 P28_c01.jpg scan_box=209,1838,369,1928 size=700x394
2026-12-03 15:48:48 UTC  CROP  P31 P31_c01.jpg scan_box=1080,2005,1377,2114 size=700x257
2026-12-03 15:48:49 UTC  CROP  P33 P33_c01.jpg scan_box=1043,2104,1614,2291 size=700x229
2026-12-03 15:51:18 UTC  READINGS  places=15 letters=15 seen_sha256=20badec40a6b9b52b2765e06720fd0bd685aee049e50a1adbc33ff00b2ac44ca
2026-12-03 15:53:31 UTC  CROP  P26 P26_c02.jpg scan_box=592,1628,729,1727 size=700x506
2026-12-03 15:53:31 UTC  CROP  X01 X01_c01.jpg scan_box=1138,1588,1263,1676 size=700x493 on=G04
2026-12-03 15:55:16 UTC  APPLY  places=15 changed=13 page_sha256=7b8fd7e8bd71361e15106691ddda2ea7b379f87a67485df9df1ce83e471aeb69 answers_sha256=fa90b03dbbebc6b2f05e84b061c2ae6b799bb9dc24bbae9740f2f96eda00d224 unknown_commands=0
2026-12-03 15:55:17 UTC  DONE  all conditions hold
```
