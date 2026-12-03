# How the run worked: Q157x3_32_157-3_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_32_157-3_160

Page: cote 157-3, scan 160. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:06 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=27
2026-12-03 15:49:23 UTC  CROP  P02 P02_c01.jpg scan_box=415,206,646,286 size=700x242
2026-12-03 15:49:23 UTC  CROP  P04 P04_c01.jpg scan_box=1289,458,1533,538 size=700x230
2026-12-03 15:49:24 UTC  CROP  P06 P06_c01.jpg scan_box=674,786,948,869 size=700x212
2026-12-03 15:49:24 UTC  CROP  P08 P08_c01.jpg scan_box=672,956,838,1041 size=700x358
2026-12-03 15:49:25 UTC  CROP  P09 P09_c01.jpg scan_box=513,1279,774,1389 size=700x295
2026-12-03 15:49:26 UTC  CROP  P11 P11_c01.jpg scan_box=629,1488,782,1568 size=700x366
2026-12-03 15:49:26 UTC  CROP  P15 P15_c01.jpg scan_box=1406,1544,1524,1622 size=700x463
2026-12-03 15:49:27 UTC  CROP  P16 P16_c01.jpg scan_box=240,1662,390,1770 size=700x504
2026-12-03 15:49:27 UTC  CROP  P17 P17_c01.jpg scan_box=449,1668,809,1776 size=700x210
2026-12-03 15:49:28 UTC  CROP  P18 P18_c01.jpg scan_box=548,1765,939,1880 size=700x206
2026-12-03 15:49:29 UTC  CROP  P20 P20_c01.jpg scan_box=658,1856,912,1938 size=700x226
2026-12-03 15:49:29 UTC  CROP  P22 P22_c01.jpg scan_box=1416,1784,1669,1885 size=700x279
2026-12-03 15:49:30 UTC  CROP  P24 P24_c01.jpg scan_box=241,2050,693,2147 size=700x150
2026-12-03 15:49:31 UTC  CROP  P26 P26_c01.jpg scan_box=425,2110,794,2209 size=700x188 on=G05
2026-12-03 15:49:32 UTC  CROP  P27 P27_c01.jpg scan_box=659,2206,1212,2323 size=700x148
2026-12-03 15:50:29 UTC  CROP  P17 P17_c02.jpg scan_box=713,1675,1097,1735 size=700x109
2026-12-03 15:50:30 UTC  CROP  X01 X01_c01.jpg scan_box=1182,95,1416,174 size=700x236 on=G01
2026-12-03 15:50:31 UTC  CROP  X02 X02_c01.jpg scan_box=913,1817,1263,1928 size=700x222 on=G04
2026-12-03 15:51:11 UTC  READINGS  places=15 letters=15 seen_sha256=526b16591ba20cbce696cdb506e19d03b21bf48e85710bcfac48edbb4f0795d9
2026-12-03 15:53:27 UTC  CROP  X03 X03_c01.jpg scan_box=536,106,705,202 size=700x398 on=G01
2026-12-03 15:53:28 UTC  CROP  X04 X04_c01.jpg scan_box=1259,1123,1553,1231 size=700x257 on=G03
2026-12-03 15:53:28 UTC  CROP  X05 X05_c01.jpg scan_box=1232,1623,1558,1731 size=700x232 on=G04
2026-12-03 15:55:03 UTC  APPLY  places=15 changed=17 page_sha256=8c0f213b5f66f83cc393a00ff8e8548e30bce32d1dcd0d66545472d56a4c5e02 answers_sha256=3ec4bf72441921cc847120b449c5232787dcb78f819896f5edb17c5790f9a526 unknown_commands=0
2026-12-03 15:55:03 UTC  DONE  all conditions hold
```
