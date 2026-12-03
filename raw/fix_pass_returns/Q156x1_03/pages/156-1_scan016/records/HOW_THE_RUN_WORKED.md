# How the run worked: Q156x1_03_156-1_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_03_156-1_016

Page: cote 156-1, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:09 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=22
2026-12-03 15:43:49 UTC  CROP  P02 P02_c01.jpg scan_box=665,178,755,276 size=643x700
2026-12-03 15:43:49 UTC  CROP  P03 P03_c01.jpg scan_box=824,172,920,271 size=679x700
2026-12-03 15:43:49 UTC  CROP  P03 P03_c02.jpg scan_box=1092,180,1253,350 size=663x700
2026-12-03 15:43:50 UTC  CROP  P05 P05_c01.jpg scan_box=562,418,719,505 size=700x388
2026-12-03 15:43:50 UTC  CROP  P06 P06_c01.jpg scan_box=701,582,819,646 size=700x380
2026-12-03 15:43:50 UTC  CROP  P07 P07_c01.jpg scan_box=658,901,822,1107 size=557x700
2026-12-03 15:43:50 UTC  CROP  P07 P07_c02.jpg scan_box=826,888,1265,1022 size=700x214
2026-12-03 15:43:51 UTC  CROP  P08 P08_c01.jpg scan_box=1143,1329,1268,1412 size=700x465
2026-12-03 15:43:51 UTC  CROP  P10 P10_c01.jpg scan_box=1009,1416,1203,1492 size=700x274
2026-12-03 15:43:51 UTC  CROP  P11 P11_c01.jpg scan_box=587,1514,1004,1616 size=700x171
2026-12-03 15:43:51 UTC  CROP  P12 P12_c01.jpg scan_box=691,1694,1134,1794 size=700x158
2026-12-03 15:43:51 UTC  CROP  P13 P13_c01.jpg scan_box=1267,1689,1658,1831 size=700x254
2026-12-03 15:43:52 UTC  CROP  P14 P14_c01.jpg scan_box=1409,1837,1496,1906 size=700x555
2026-12-03 15:43:52 UTC  CROP  P17 P17_c01.jpg scan_box=1590,1993,1669,2059 size=700x585
2026-12-03 15:43:52 UTC  CROP  P18 P18_c01.jpg scan_box=1183,2089,1279,2154 size=700x474
2026-12-03 15:43:52 UTC  CROP  P20 P20_c01.jpg scan_box=918,2212,1134,2291 size=700x256
2026-12-03 15:43:53 UTC  CROP  P22 P22_c01.jpg scan_box=864,2273,972,2333 size=700x389
2026-12-03 15:43:53 UTC  CROP  X01 X01_c01.jpg scan_box=593,277,705,379 size=700x638 on=G01
2026-12-03 15:45:57 UTC  CROP  X02 X02_c01.jpg scan_box=43,1781,578,1997 size=700x283 on=page.jpg
2026-12-03 15:46:24 UTC  READINGS  places=16 letters=31 seen_sha256=d7f4b26df27661e167b8151f9ba78030b1e56d47af65309c6c557eb32e35664e
2026-12-03 15:49:38 UTC  APPLY  places=16 changed=10 page_sha256=6471e193903c193a5ce2d2c95e0c9ab7bbe9a3f6f3aa471446e3c166fe1d347d answers_sha256=9634f0e96e6ba3486fb8d25230419d1dc0526232119e15768b4d93c485a1db7f unknown_commands=0
2026-12-03 15:49:38 UTC  DONE  all conditions hold
```
