# How the run worked: Q157x2_25_157-2_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_25_157-2_123

Page: cote 157-2, scan 123. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:55 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=26
2026-12-03 15:21:48 UTC  CROP  P01 P01_c01.jpg scan_box=1163,145,1295,202 size=700x302
2026-12-03 15:21:49 UTC  CROP  P02 P02_c01.jpg scan_box=655,282,795,365 size=700x415
2026-12-03 15:21:49 UTC  CROP  P02 P02_c02.jpg scan_box=977,276,1118,364 size=700x437
2026-12-03 15:21:49 UTC  CROP  P03 P03_c01.jpg scan_box=1161,391,1240,453 size=700x549
2026-12-03 15:21:50 UTC  CROP  P08 P08_c01.jpg scan_box=258,815,370,886 size=700x444
2026-12-03 15:21:50 UTC  CROP  P11 P11_c01.jpg scan_box=269,838,643,970 size=700x247
2026-12-03 15:21:50 UTC  CROP  P15 P15_c01.jpg scan_box=1244,881,1364,959 size=700x455
2026-12-03 15:21:50 UTC  CROP  P18 P18_c01.jpg scan_box=694,1193,1002,1288 size=700x216
2026-12-03 15:21:51 UTC  CROP  P18 P18_c02.jpg scan_box=1255,1146,1567,1254 size=700x242
2026-12-03 15:21:51 UTC  CROP  P21 P21_c01.jpg scan_box=558,1711,931,1812 size=700x190
2026-12-03 15:21:51 UTC  CROP  P21 P21_c02.jpg scan_box=1177,1666,1318,1735 size=700x343
2026-12-03 15:21:52 UTC  CROP  P22 P22_c01.jpg scan_box=1183,1765,1301,1843 size=700x463
2026-12-03 15:21:52 UTC  CROP  P23 P23_c01.jpg scan_box=830,1809,1266,1947 size=700x222
2026-12-03 15:21:52 UTC  CROP  P24 P24_c01.jpg scan_box=505,1983,696,2072 size=700x326
2026-12-03 15:21:53 UTC  CROP  P25 P25_c01.jpg scan_box=768,1921,1626,2022 size=700x82
2026-12-03 15:21:53 UTC  CROP  P25 P25_c02.jpg scan_box=1257,2020,1669,2197 size=700x301
2026-12-03 15:23:02 UTC  READINGS  places=12 letters=12 seen_sha256=826814d56bef5cdb03a12ac9b33498d3139defbe3ab64449f52d7b03ba406134
2026-12-03 15:24:27 UTC  CROP  X01 X01_c01.jpg scan_box=700,679,840,730 size=700x255 on=G02
2026-12-03 15:24:27 UTC  CROP  X02 X02_c01.jpg scan_box=532,887,673,941 size=700x268 on=G02
2026-12-03 15:25:46 UTC  APPLY  places=12 changed=10 page_sha256=c950f3a430c4a55d0b26eeac7fad6d49f6a7e6417de6f7272eb267910807f91c answers_sha256=52dd862c2bb760a8b99c838c25f0e05e06cce883093aff745a87d65c9f629a72 unknown_commands=0
2026-12-03 15:25:46 UTC  DONE  all conditions hold
```
