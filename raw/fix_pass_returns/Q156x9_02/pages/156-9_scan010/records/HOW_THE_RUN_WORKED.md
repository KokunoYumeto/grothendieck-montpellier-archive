# How the run worked: Q156x9_02_156-9_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_02_156-9_010

Page: cote 156-9, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 10:24:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 2 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P26 (none (G04 x0.78)), P29 (none (G04 x0.78)).

## The log

```
2026-12-03 09:57:35 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=31
2026-12-03 09:59:20 UTC  CROP  P01 P01_c01.jpg scan_box=440,39,739,134 size=700x222
2026-12-03 09:59:20 UTC  CROP  P01 P01_c02.jpg scan_box=727,117,1353,228 size=700x124
2026-12-03 09:59:20 UTC  CROP  P02 P02_c01.jpg scan_box=330,254,574,341 size=700x250
2026-12-03 09:59:20 UTC  CROP  P03 P03_c01.jpg scan_box=825,235,984,332 size=700x427
2026-12-03 09:59:20 UTC  CROP  P04 P04_c01.jpg scan_box=1374,186,1597,270 size=700x264
2026-12-03 09:59:21 UTC  CROP  P05 P05_c01.jpg scan_box=244,351,390,434 size=700x398
2026-12-03 09:59:21 UTC  CROP  P06 P06_c01.jpg scan_box=405,334,934,418 size=700x111
2026-12-03 09:59:21 UTC  CROP  P07 P07_c01.jpg scan_box=531,559,906,653 size=700x175
2026-12-03 09:59:21 UTC  CROP  P08 P08_c01.jpg scan_box=1389,656,1501,730 size=700x462
2026-12-03 09:59:21 UTC  CROP  P09 P09_c01.jpg scan_box=606,789,829,883 size=700x295
2026-12-03 09:59:21 UTC  CROP  P10 P10_c01.jpg scan_box=1287,726,1660,859 size=700x250
2026-12-03 09:59:21 UTC  CROP  P11 P11_c01.jpg scan_box=261,866,1034,974 size=700x98
2026-12-03 09:59:22 UTC  CROP  P12 P12_c01.jpg scan_box=263,965,680,1055 size=700x151
2026-12-03 09:59:22 UTC  CROP  P14 P14_c01.jpg scan_box=1284,1014,1654,1110 size=700x182
2026-12-03 09:59:22 UTC  CROP  P17 P17_c01.jpg scan_box=257,1204,725,1286 size=700x123
2026-12-03 09:59:22 UTC  CROP  P18 P18_c01.jpg scan_box=192,1297,534,1392 size=700x194
2026-12-03 10:00:04 UTC  CROP  P19 P19_c01.jpg scan_box=522,1294,910,1385 size=700x164
2026-12-03 10:00:04 UTC  CROP  P20 P20_c01.jpg scan_box=826,1388,1093,1466 size=700x204
2026-12-03 10:00:04 UTC  CROP  P21 P21_c01.jpg scan_box=1122,1379,1626,1449 size=700x97
2026-12-03 10:00:04 UTC  CROP  P22 P22_c01.jpg scan_box=263,1492,410,1572 size=700x381
2026-12-03 10:00:04 UTC  CROP  P23 P23_c01.jpg scan_box=611,1451,1083,1527 size=700x113
2026-12-03 10:00:04 UTC  CROP  P23 P23_c02.jpg scan_box=1132,1423,1503,1580 size=700x296
2026-12-03 10:00:05 UTC  CROP  P24 P24_c01.jpg scan_box=251,1654,670,1754 size=700x167
2026-12-03 10:00:05 UTC  CROP  P27 P27_c01.jpg scan_box=224,1901,929,1998 size=700x96
2026-12-03 10:00:05 UTC  CROP  P28 P28_c01.jpg scan_box=940,1846,1353,1961 size=700x195
2026-12-03 10:00:05 UTC  CROP  P31 P31_c01.jpg scan_box=951,2058,1370,2188 size=700x217
2026-12-03 10:00:05 UTC  CROP  P31 P31_c02.jpg scan_box=1341,2051,1612,2320 size=700x695
2026-12-03 10:00:05 UTC  CROP  P32 P32_c01.jpg scan_box=3,27,371,543 size=499x700
2026-12-03 10:00:05 UTC  CROP  P32 P32_c02.jpg scan_box=3,442,223,1005 size=274x700
2026-12-03 10:00:06 UTC  CROP  P33 P33_c01.jpg scan_box=3,1695,227,1947 size=622x700
2026-12-03 10:01:38 UTC  CROP  P23 P23_c03.jpg scan_box=617,1495,1148,1592 size=700x128
2026-12-03 10:03:03 UTC  READINGS  places=29 letters=56 seen_sha256=bbeb6cacd66f969eb309698b9e21784a8c3c5d3ac3c02c8c2b3dcc712a42b4a9
2026-12-03 10:07:53 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 10:08:20 UTC  APPLY  places=29 changed=19 page_sha256=d580fac1f404974df460a12c7291949d3d3e920f5b5a2cb18fe58ed80ee41f4c answers_sha256=a2a51bc01d4a05ca3f655ee2901fde94fe1dd0cb1e3836344877685c5b073005 unknown_commands=0
2026-12-03 10:08:21 UTC  DONE  all conditions hold
2026-12-03 10:17:05 UTC  APPLY  places=29 changed=19 page_sha256=45dd4aa33c5460496bc05209bebc4da9cf2062c61be37aeee2a98c2391db9b72 answers_sha256=94247d0527da4a797e700e81e3b982abb12fd09c5529e29d865d01cda3e827d7 unknown_commands=0
2026-12-03 10:17:06 UTC  DONE  all conditions hold
2026-12-03 10:24:09 UTC  DONE  all conditions hold
```
