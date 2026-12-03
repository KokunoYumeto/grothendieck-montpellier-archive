# How the run worked: Q156x8_22_156-8_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_22_156-8_112

Page: cote 156-8, scan 112. Written by tools/done.py from out/progress.log, 2026-12-03 12:59:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:51:42 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=28
2026-12-03 12:53:01 UTC  CROP  P05 P05_c01.jpg scan_box=1043,212,1396,304 size=700x182
2026-12-03 12:53:01 UTC  CROP  P07 P07_c01.jpg scan_box=366,393,455,496 size=605x700
2026-12-03 12:53:02 UTC  CROP  P08 P08_c01.jpg scan_box=545,391,737,485 size=700x343
2026-12-03 12:53:02 UTC  CROP  P09 P09_c01.jpg scan_box=419,497,874,682 size=700x285
2026-12-03 12:53:02 UTC  CROP  P09 P09_c02.jpg scan_box=973,486,1130,629 size=700x638
2026-12-03 12:53:02 UTC  CROP  P11 P11_c01.jpg scan_box=797,799,1087,937 size=700x333
2026-12-03 12:53:02 UTC  CROP  P11 P11_c02.jpg scan_box=1156,863,1434,922 size=700x149
2026-12-03 12:53:02 UTC  CROP  P12 P12_c01.jpg scan_box=392,975,480,1070 size=648x700
2026-12-03 12:53:03 UTC  CROP  P15 P15_c01.jpg scan_box=602,1058,801,1163 size=700x369
2026-12-03 12:53:03 UTC  CROP  P15 P15_c02.jpg scan_box=865,1165,1187,1303 size=700x300
2026-12-03 12:53:03 UTC  CROP  P17 P17_c01.jpg scan_box=775,1364,1146,1476 size=700x211
2026-12-03 12:53:03 UTC  CROP  P18 P18_c01.jpg scan_box=1137,1367,1232,1440 size=700x538
2026-12-03 12:53:03 UTC  CROP  P19 P19_c01.jpg scan_box=1512,1357,1674,1437 size=700x346
2026-12-03 12:53:03 UTC  CROP  P20 P20_c01.jpg scan_box=1274,1485,1487,1578 size=700x306
2026-12-03 12:53:03 UTC  CROP  P21 P21_c01.jpg scan_box=1044,1619,1545,1774 size=700x217
2026-12-03 12:53:04 UTC  CROP  P23 P23_c01.jpg scan_box=998,1985,1480,2100 size=700x167
2026-12-03 12:53:04 UTC  CROP  P23 P23_c02.jpg scan_box=1257,1970,1605,2071 size=700x203
2026-12-03 12:53:04 UTC  CROP  P25 P25_c01.jpg scan_box=698,2219,811,2287 size=700x421
2026-12-03 12:53:04 UTC  CROP  P27 P27_c01.jpg scan_box=1305,2206,1660,2305 size=700x195
2026-12-03 12:53:04 UTC  CROP  P28 P28_c01.jpg scan_box=337,2283,647,2345 size=700x140
2026-12-03 12:53:04 UTC  CROP  P29 P29_c01.jpg scan_box=11,383,407,606 size=700x394 on=page.jpg
2026-12-03 12:53:05 UTC  CROP  P30 P30_c01.jpg scan_box=22,1829,396,2091 size=700x490 on=G04
2026-12-03 12:54:50 UTC  CROP  P30 P30_c02.jpg scan_box=184,1808,409,1971 size=700x507 on=G04
2026-12-03 12:54:50 UTC  CROP  P28 P28_c02.jpg scan_box=352,2289,429,2344 size=700x500
2026-12-03 12:55:39 UTC  READINGS  places=20 letters=38 seen_sha256=ebf3dd800fb46d9f15b12029dec3da0f8f6b13f0b29c3149c326a21699cfc2bc
2026-12-03 12:57:42 UTC  CROP  X01 X01_c01.jpg scan_box=444,1447,648,1522 size=700x257 on=G03
2026-12-03 12:59:11 UTC  APPLY  places=20 changed=15 page_sha256=a58bf357258acc193678ce810f97b319ad5258636a7b60d83cd02272a3f45bd1 answers_sha256=7ee50f82baad2c8178e34b7f44d7f5a3c365cd7614b1f73d63ef610a35e3361f unknown_commands=0
2026-12-03 12:59:11 UTC  DONE  all conditions hold
```
