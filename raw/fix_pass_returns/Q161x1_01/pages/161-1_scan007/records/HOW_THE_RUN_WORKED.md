# How the run worked: Q161x1_01_161-1_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_01_161-1_007

Page: cote 161-1, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:11 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=42
2026-12-02 08:47:14 UTC  CROP  P01 P01_c01.jpg scan_box=270,51,495,169 size=700x367 on=page.jpg
2026-12-02 08:47:14 UTC  CROP  P02 P02_c01.jpg scan_box=1067,96,1167,157 size=700x427
2026-12-02 08:47:14 UTC  CROP  P04 P04_c01.jpg scan_box=1273,252,1340,293 size=700x428
2026-12-02 08:47:14 UTC  CROP  P06 P06_c01.jpg scan_box=93,439,372,615 size=700x442
2026-12-02 08:47:14 UTC  CROP  P10 P10_c01.jpg scan_box=625,539,804,608 size=700x270
2026-12-02 08:47:14 UTC  CROP  P14 P14_c01.jpg scan_box=463,727,799,870 size=700x298
2026-12-02 08:47:15 UTC  CROP  P15 P15_c01.jpg scan_box=1227,697,1374,775 size=700x371
2026-12-02 08:47:15 UTC  CROP  P17 P17_c01.jpg scan_box=1344,813,1562,880 size=700x215
2026-12-02 08:47:15 UTC  CROP  P18 P18_c01.jpg scan_box=721,899,793,973 size=681x700
2026-12-02 08:47:15 UTC  CROP  P19 P19_c01.jpg scan_box=771,908,894,958 size=700x285
2026-12-02 08:47:15 UTC  CROP  P21 P21_c01.jpg scan_box=1499,979,1588,1035 size=700x440
2026-12-02 08:47:15 UTC  CROP  P23 P23_c01.jpg scan_box=480,1156,758,1240 size=700x212
2026-12-02 08:47:15 UTC  CROP  P24 P24_c01.jpg scan_box=782,1137,1162,1224 size=700x160
2026-12-02 08:47:16 UTC  CROP  P25 P25_c01.jpg scan_box=565,1356,858,1435 size=700x189
2026-12-02 08:47:16 UTC  CROP  P26 P26_c01.jpg scan_box=1035,1396,1100,1464 size=669x700
2026-12-02 08:47:16 UTC  CROP  P27 P27_c01.jpg scan_box=1206,1346,1508,1437 size=700x211
2026-12-02 08:47:16 UTC  CROP  P28 P28_c01.jpg scan_box=1497,1350,1663,1416 size=700x278
2026-12-02 08:47:16 UTC  CROP  P29 P29_c01.jpg scan_box=638,1639,754,1698 size=700x356
2026-12-02 08:47:16 UTC  CROP  P34 P34_c01.jpg scan_box=1315,1802,1531,1883 size=700x262
2026-12-02 08:47:16 UTC  CROP  P35 P35_c01.jpg scan_box=1007,1874,1448,1984 size=700x175
2026-12-02 08:47:17 UTC  CROP  P36 P36_c01.jpg scan_box=1323,1862,1407,1937 size=700x625
2026-12-02 08:47:17 UTC  CROP  P38 P38_c01.jpg scan_box=814,2061,921,2141 size=700x523
2026-12-02 08:47:17 UTC  CROP  P39 P39_c01.jpg scan_box=1232,1985,1484,2091 size=700x294
2026-12-02 08:48:35 UTC  CROP  P29 P29_c02.jpg scan_box=765,1631,844,1685 size=700x478
2026-12-02 08:48:35 UTC  CROP  P34 P34_c02.jpg scan_box=1486,1808,1602,1876 size=700x410
2026-12-02 08:48:35 UTC  CROP  P36 P36_c02.jpg scan_box=1250,1866,1322,1939 size=690x700
2026-12-02 08:48:35 UTC  CROP  P17 P17_c02.jpg scan_box=1445,802,1662,869 size=700x216
2026-12-02 08:49:30 UTC  READINGS  places=23 letters=46 seen_sha256=ab3beb50d152253ba3aef134085a239962a2f3716ab24796dd8da37f0248c2fa
2026-12-02 08:51:10 UTC  CROP  X01 X01_c01.jpg scan_box=1083,475,1243,532 size=700x249 on=G02
2026-12-02 08:52:32 UTC  APPLY  places=23 changed=10 page_sha256=f0dded72cd2c2e85915cb66c78435e3b25fbf672a6301ccf59d6ac4d8260b0e1 answers_sha256=42ee43cc15ad488f13efb0949ca4ec13fe011791461cbdae1734d1ed9319bae8 unknown_commands=0
2026-12-02 08:52:32 UTC  DONE  all conditions hold
2026-12-02 09:01:12 UTC  DONE  all conditions hold
```
