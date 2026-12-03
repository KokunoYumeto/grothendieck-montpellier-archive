# How the run worked: Q157x1_45_157-1_227

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_45_157-1_227

Page: cote 157-1, scan 227. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:34 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-03 15:25:48 UTC  CROP  P01 P01_c01.jpg scan_box=894,27,975,125 size=579x700
2026-12-03 15:25:48 UTC  CROP  P01 P01_c02.jpg scan_box=703,15,834,122 size=700x572
2026-12-03 15:25:48 UTC  CROP  P02 P02_c01.jpg scan_box=535,194,780,280 size=700x246
2026-12-03 15:25:49 UTC  CROP  P03 P03_c01.jpg scan_box=1276,191,1540,262 size=700x188
2026-12-03 15:25:49 UTC  CROP  P04 P04_c01.jpg scan_box=860,278,1117,360 size=700x223
2026-12-03 15:25:49 UTC  CROP  P05 P05_c01.jpg scan_box=248,373,526,476 size=700x259
2026-12-03 15:25:49 UTC  CROP  P06 P06_c01.jpg scan_box=888,327,1070,396 size=700x265
2026-12-03 15:25:50 UTC  CROP  P07 P07_c01.jpg scan_box=659,417,960,488 size=700x165
2026-12-03 15:25:50 UTC  CROP  P08 P08_c01.jpg scan_box=1119,824,1228,934 size=694x700
2026-12-03 15:25:50 UTC  CROP  P09 P09_c01.jpg scan_box=532,952,795,1061 size=700x290
2026-12-03 15:25:51 UTC  CROP  P10 P10_c01.jpg scan_box=250,1217,678,1349 size=700x216
2026-12-03 15:25:51 UTC  CROP  P11 P11_c01.jpg scan_box=1224,1136,1675,1267 size=700x203
2026-12-03 15:25:51 UTC  CROP  P12 P12_c01.jpg scan_box=593,1465,817,1546 size=700x253
2026-12-03 15:25:51 UTC  CROP  P13 P13_c01.jpg scan_box=1042,1627,1216,1722 size=700x382
2026-12-03 15:25:52 UTC  CROP  P14 P14_c01.jpg scan_box=272,1779,448,1897 size=700x469
2026-12-03 15:25:52 UTC  CROP  P16 P16_c01.jpg scan_box=813,2030,1103,2123 size=700x224
2026-12-03 15:25:52 UTC  CROP  P17 P17_c01.jpg scan_box=294,2274,597,2344 size=700x162
2026-12-03 15:27:51 UTC  READINGS  places=16 letters=16 seen_sha256=f8141d8f7c1c1a787142da685f54a551fb438038c9cb2c8cfb3f50ae112a2207
2026-12-03 15:30:02 UTC  CROP  P03 P03_c02.jpg scan_box=231,286,597,375 size=700x170
2026-12-03 15:30:03 UTC  CROP  X01 X01_c01.jpg scan_box=443,213,530,281 size=700x547 on=G02
2026-12-03 15:30:03 UTC  CROP  X02 X02_c01.jpg scan_box=955,473,1436,572 size=700x144 on=G02
2026-12-03 15:31:49 UTC  CROP  X03 X03_c01.jpg scan_box=976,1542,1072,1608 size=700x481 on=G04
2026-12-03 15:33:09 UTC  APPLY  places=16 changed=17 page_sha256=6568b41f62eb20121f725499ecc5bf837cab0808fea4e20c9fcb346975059347 answers_sha256=35068aa71422f9bba1a1224ecae3d2fe0a6f268c0a5101a1f15fda3ff2a08e69 unknown_commands=0
2026-12-03 15:33:09 UTC  DONE  all conditions hold
```
