# How the run worked: P78_07_78_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_07_78_033

Page: cote 78, scan 33. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:37:15 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=19
2026-12-01 18:38:38 UTC  CROP  P01 P01_c01.jpg scan_box=638,60,780,131 size=700x350
2026-12-01 18:38:39 UTC  CROP  P02 P02_c01.jpg scan_box=724,172,822,249 size=700x550
2026-12-01 18:38:39 UTC  CROP  P03 P03_c01.jpg scan_box=926,340,1136,448 size=700x360
2026-12-01 18:38:39 UTC  CROP  P04 P04_c01.jpg scan_box=626,503,878,579 size=700x211
2026-12-01 18:38:40 UTC  CROP  P06 P06_c01.jpg scan_box=1193,700,1371,768 size=700x267
2026-12-01 18:38:40 UTC  CROP  P07 P07_c01.jpg scan_box=642,765,984,878 size=700x231
2026-12-01 18:38:40 UTC  CROP  P08 P08_c01.jpg scan_box=323,862,542,940 size=700x249
2026-12-01 18:38:41 UTC  CROP  P09 P09_c01.jpg scan_box=544,837,945,954 size=700x204
2026-12-01 18:38:41 UTC  CROP  P10 P10_c01.jpg scan_box=655,1091,1283,1186 size=700x106
2026-12-01 18:38:42 UTC  CROP  P11 P11_c01.jpg scan_box=329,1364,491,1438 size=700x320
2026-12-01 18:38:42 UTC  CROP  P12 P12_c01.jpg scan_box=1083,1362,1330,1457 size=700x269
2026-12-01 18:38:42 UTC  CROP  P13 P13_c01.jpg scan_box=588,1497,704,1543 size=700x278
2026-12-01 18:38:43 UTC  CROP  P14 P14_c01.jpg scan_box=338,1742,513,1818 size=700x304
2026-12-01 18:38:43 UTC  CROP  P15 P15_c01.jpg scan_box=999,2074,1098,2139 size=700x460
2026-12-01 18:38:44 UTC  CROP  P16 P16_c01.jpg scan_box=1395,2078,1495,2138 size=700x420
2026-12-01 18:38:44 UTC  CROP  P17 P17_c01.jpg scan_box=409,2244,622,2327 size=700x273
2026-12-01 18:38:45 UTC  CROP  P19 P19_c01.jpg scan_box=545,2264,1034,2329 size=700x93
2026-12-01 18:38:45 UTC  CROP  P20 P20_c01.jpg scan_box=15,868,307,1362 size=414x700 on=page.jpg
2026-12-01 18:39:54 UTC  CROP  P12 P12_c02.jpg scan_box=1224,1369,1307,1422 size=700x447
2026-12-01 18:39:54 UTC  CROP  P18 P18_c01.jpg scan_box=450,2249,618,2323 size=700x308
2026-12-01 18:40:37 UTC  READINGS  places=19 letters=38 seen_sha256=eefc069eb95f540ec0ce1d33891611602fe8454a24908ea3b9ea6bdc04ea024d
2026-12-01 18:42:27 UTC  CROP  P13 P13_c02.jpg scan_box=330,1525,897,1609 size=700x104 on=page.jpg
2026-12-01 18:44:07 UTC  APPLY  places=19 changed=13 page_sha256=995eeab3b0bb84e6b4ca8c97cd59d77a27edd0a6737a6a2ccd295a73663fad2d answers_sha256=e393a742f978d7b2a9868b4db1d10879618b9004e08cbdf39121df5603fd7905 unknown_commands=0
2026-12-01 18:44:08 UTC  DONE  all conditions hold
```
