# How the run worked: Q157x2_34_157-2_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_34_157-2_168

Page: cote 157-2, scan 168. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:01 UTC.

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
| a letter | 1 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:17 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=26
2026-12-03 15:44:08 UTC  CROP  P01 P01_c01.jpg scan_box=907,87,1035,194 size=700x585
2026-12-03 15:44:08 UTC  CROP  P02 P02_c01.jpg scan_box=670,263,763,340 size=700x580
2026-12-03 15:44:08 UTC  CROP  P03 P03_c01.jpg scan_box=546,433,643,501 size=700x491
2026-12-03 15:44:08 UTC  CROP  P05 P05_c01.jpg scan_box=1247,404,1396,471 size=700x315
2026-12-03 15:44:09 UTC  CROP  P06 P06_c01.jpg scan_box=1434,363,1640,465 size=700x347
2026-12-03 15:44:09 UTC  CROP  P09 P09_c01.jpg scan_box=1313,446,1585,523 size=700x198
2026-12-03 15:44:09 UTC  CROP  P13 P13_c01.jpg scan_box=1510,635,1608,700 size=700x464
2026-12-03 15:44:10 UTC  CROP  P14 P14_c01.jpg scan_box=450,776,514,834 size=700x634
2026-12-03 15:44:10 UTC  CROP  P16 P16_c01.jpg scan_box=799,1243,1089,1327 size=700x203
2026-12-03 15:44:10 UTC  CROP  P16 P16_c02.jpg scan_box=1409,1227,1646,1350 size=700x363
2026-12-03 15:44:10 UTC  CROP  P17 P17_c01.jpg scan_box=633,1466,839,1549 size=700x282
2026-12-03 15:44:10 UTC  CROP  P19 P19_c01.jpg scan_box=869,1622,1054,1706 size=700x318
2026-12-03 15:44:11 UTC  CROP  P21 P21_c01.jpg scan_box=1506,1617,1634,1694 size=700x421
2026-12-03 15:44:11 UTC  CROP  P22 P22_c01.jpg scan_box=713,1985,816,2038 size=700x360
2026-12-03 15:44:11 UTC  CROP  P23 P23_c01.jpg scan_box=360,2066,440,2125 size=700x516
2026-12-03 15:44:11 UTC  CROP  P24 P24_c01.jpg scan_box=1547,2017,1619,2087 size=700x681
2026-12-03 15:45:51 UTC  READINGS  places=15 letters=15 seen_sha256=80734e5d68b1e5e0887c83fd1da9e8333e9a12873ddf54987bd9f2a2b7d8adc7
2026-12-03 15:47:25 UTC  CROP  P17 P17_c02.jpg scan_box=856,1467,991,1526 size=700x306
2026-12-03 15:47:25 UTC  CROP  P23 P23_c02.jpg scan_box=479,2055,727,2111 size=700x158
2026-12-03 15:49:01 UTC  APPLY  places=15 changed=10 page_sha256=f12b16b27047dea02488434d3d24a720920afb68fc393041749909d83937edb7 answers_sha256=eff87f986e9dad92bc38a622b042035834b2fe0d29b0238fa98ad6c1ad3f0911 unknown_commands=0
2026-12-03 15:49:01 UTC  DONE  all conditions hold
```
