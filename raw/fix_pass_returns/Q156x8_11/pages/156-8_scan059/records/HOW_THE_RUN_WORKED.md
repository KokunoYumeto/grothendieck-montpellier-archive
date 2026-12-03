# How the run worked: Q156x8_11_156-8_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_11_156-8_059

Page: cote 156-8, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 14:47:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P13 (none (G02 x0.81)).

## The log

```
2026-12-03 14:35:48 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=29
2026-12-03 14:37:52 UTC  CROP  P01 P01_c01.jpg scan_box=801,109,1017,171 size=700x201
2026-12-03 14:37:52 UTC  CROP  P02 P02_c01.jpg scan_box=1185,190,1538,272 size=700x163
2026-12-03 14:37:52 UTC  CROP  P03 P03_c01.jpg scan_box=412,245,1045,308 size=700x70
2026-12-03 14:37:52 UTC  CROP  P04 P04_c01.jpg scan_box=298,361,1056,461 size=700x92
2026-12-03 14:37:52 UTC  CROP  P05 P05_c01.jpg scan_box=1058,566,1288,689 size=700x374
2026-12-03 14:37:52 UTC  CROP  P06 P06_c01.jpg scan_box=1425,551,1582,631 size=700x357
2026-12-03 14:37:52 UTC  CROP  P09 P09_c01.jpg scan_box=449,810,611,887 size=700x333
2026-12-03 14:37:53 UTC  CROP  P10 P10_c01.jpg scan_box=745,792,835,912 size=525x700
2026-12-03 14:37:53 UTC  CROP  P12 P12_c01.jpg scan_box=1107,849,1523,947 size=700x165
2026-12-03 14:37:53 UTC  CROP  P14 P14_c01.jpg scan_box=785,1083,1333,1189 size=700x135
2026-12-03 14:37:53 UTC  CROP  P15 P15_c01.jpg scan_box=317,1194,580,1314 size=700x319
2026-12-03 14:37:53 UTC  CROP  P16 P16_c01.jpg scan_box=476,1224,849,1326 size=700x191
2026-12-03 14:37:53 UTC  CROP  P17 P17_c01.jpg scan_box=996,1196,1130,1260 size=700x334
2026-12-03 14:37:54 UTC  CROP  P18 P18_c01.jpg scan_box=751,1325,906,1401 size=700x343
2026-12-03 14:37:54 UTC  CROP  P21 P21_c01.jpg scan_box=801,1436,914,1511 size=700x465
2026-12-03 14:37:54 UTC  CROP  P23 P23_c01.jpg scan_box=1045,1619,1146,1700 size=700x561
2026-12-03 14:37:54 UTC  CROP  P23 P23_c02.jpg scan_box=1161,1610,1538,1707 size=700x180
2026-12-03 14:37:54 UTC  CROP  P24 P24_c01.jpg scan_box=1150,1712,1307,1803 size=700x406
2026-12-03 14:37:54 UTC  CROP  P27 P27_c01.jpg scan_box=1317,1988,1583,2090 size=700x268
2026-12-03 14:37:55 UTC  CROP  P28 P28_c01.jpg scan_box=1177,2187,1421,2256 size=700x198
2026-12-03 14:37:55 UTC  CROP  P29 P29_c01.jpg scan_box=568,2289,1005,2343 size=700x86
2026-12-03 14:37:55 UTC  CROP  P29 P29_c02.jpg scan_box=973,2283,1597,2343 size=700x67
2026-12-03 14:39:18 UTC  READINGS  places=21 letters=40 seen_sha256=b92635b8e96ecb45d7af052cbe403e04a9c9f1d0d275d58344e653283075c35e
2026-12-03 14:40:48 UTC  CROP  P23 P23_c03.jpg scan_box=844,1541,958,1595 size=700x332
2026-12-03 14:40:48 UTC  CROP  P28 P28_c02.jpg scan_box=1276,2191,1422,2257 size=700x316
2026-12-03 14:40:49 UTC  CROP  P29 P29_c03.jpg scan_box=952,2292,1599,2360 size=700x74
2026-12-03 14:47:11 UTC  APPLY  places=21 changed=16 page_sha256=114981c52c1cd7ecc9ec6749bed7137d963e6c98496dc2680b24c5c53e924bdd answers_sha256=0315872dc22ebaf86a199e9aa7ef111d2a66667e9735451d10793e962d6541bf unknown_commands=0
2026-12-03 14:47:11 UTC  DONE  all conditions hold
```
