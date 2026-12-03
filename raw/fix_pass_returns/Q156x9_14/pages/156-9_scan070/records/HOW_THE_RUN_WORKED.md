# How the run worked: Q156x9_14_156-9_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_14_156-9_070

Page: cote 156-9, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:27 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=13
2026-12-03 15:30:45 UTC  CROP  P01 P01_c01.jpg scan_box=688,217,833,313 size=700x463
2026-12-03 15:30:46 UTC  CROP  P01 P01_c02.jpg scan_box=497,312,733,425 size=700x335
2026-12-03 15:30:46 UTC  CROP  P03 P03_c01.jpg scan_box=370,530,545,634 size=700x416
2026-12-03 15:30:47 UTC  CROP  P04 P04_c01.jpg scan_box=499,609,668,718 size=700x451
2026-12-03 15:30:48 UTC  CROP  P05 P05_c01.jpg scan_box=225,790,725,909 size=700x167
2026-12-03 15:30:49 UTC  CROP  P07 P07_c01.jpg scan_box=1383,864,1538,970 size=700x479
2026-12-03 15:30:49 UTC  CROP  P10 P10_c01.jpg scan_box=219,1259,535,1353 size=700x208
2026-12-03 15:30:50 UTC  CROP  P11 P11_c01.jpg scan_box=1027,1213,1368,1319 size=700x218
2026-12-03 15:30:50 UTC  CROP  P13 P13_c01.jpg scan_box=677,1806,1493,1916 size=700x94
2026-12-03 15:30:51 UTC  CROP  P13 P13_c02.jpg scan_box=787,1710,1078,1835 size=700x301
2026-12-03 15:30:52 UTC  CROP  P14 P14_c01.jpg scan_box=15,506,639,1089 size=700x654 on=page.jpg
2026-12-03 15:30:52 UTC  CROP  P14 P14_c02.jpg scan_box=11,985,655,1604 size=700x673 on=page.jpg
2026-12-03 15:33:47 UTC  CROP  P01 P01_c03.jpg scan_box=1214,303,1664,433 size=700x202
2026-12-03 15:33:47 UTC  CROP  P14 P14_c03.jpg scan_box=259,506,411,678 size=619x700 on=page.jpg
2026-12-03 15:35:27 UTC  READINGS  places=11 letters=21 seen_sha256=1865e02e7078086b735e184d8a1332df83989cabc2495e54b0e91c36df38d24b
2026-12-03 15:37:17 UTC  CROP  X01 X01_c01.jpg scan_box=1003,1210,1479,1425 size=700x316 on=G04
2026-12-03 15:39:51 UTC  APPLY  places=11 changed=6 page_sha256=a8fd6c2bc0b01925bc5bceb88e0cf0b2ed85eaddc38e5111d2668000d3ed2e80 answers_sha256=5e3794e6ef2e353a34fa9442959ebd3e4e1324c73a81c8ce771633f9429f1e32 unknown_commands=0
2026-12-03 15:39:51 UTC  DONE  all conditions hold
2026-12-03 15:51:02 UTC  DONE  all conditions hold
```
