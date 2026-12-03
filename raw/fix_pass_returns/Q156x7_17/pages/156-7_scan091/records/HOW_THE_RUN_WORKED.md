# How the run worked: Q156x7_17_156-7_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_17_156-7_091

Page: cote 156-7, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:19 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=37
2026-12-03 14:18:34 UTC  CROP  P01 P01_c01.jpg scan_box=197,44,517,315 size=700x593
2026-12-03 14:18:34 UTC  CROP  P02 P02_c01.jpg scan_box=759,49,907,137 size=700x416
2026-12-03 14:18:34 UTC  CROP  P02 P02_c02.jpg scan_box=683,132,1107,234 size=700x168
2026-12-03 14:18:34 UTC  CROP  P03 P03_c01.jpg scan_box=664,222,1068,311 size=700x154
2026-12-03 14:18:34 UTC  CROP  P05 P05_c01.jpg scan_box=337,397,1056,498 size=700x98
2026-12-03 14:18:34 UTC  CROP  P06 P06_c01.jpg scan_box=1205,384,1626,479 size=700x158
2026-12-03 14:18:35 UTC  CROP  P09 P09_c01.jpg scan_box=1396,506,1594,614 size=700x382
2026-12-03 14:18:35 UTC  CROP  P11 P11_c01.jpg scan_box=858,742,1126,818 size=700x199
2026-12-03 14:18:35 UTC  CROP  P13 P13_c01.jpg scan_box=243,1023,571,1144 size=700x258
2026-12-03 14:18:35 UTC  CROP  P19 P19_c01.jpg scan_box=662,1482,859,1588 size=700x377
2026-12-03 14:18:35 UTC  CROP  P22 P22_c01.jpg scan_box=392,1752,523,1854 size=700x545
2026-12-03 14:18:35 UTC  CROP  P24 P24_c01.jpg scan_box=1457,1676,1657,1766 size=700x315
2026-12-03 14:18:36 UTC  CROP  P26 P26_c01.jpg scan_box=502,1807,1156,1912 size=700x112
2026-12-03 14:18:36 UTC  CROP  P28 P28_c01.jpg scan_box=1408,1769,1575,1835 size=700x277
2026-12-03 14:18:36 UTC  CROP  P29 P29_c01.jpg scan_box=659,1907,837,2008 size=700x397
2026-12-03 14:18:36 UTC  CROP  P30 P30_c01.jpg scan_box=500,2006,1388,2098 size=700x73
2026-12-03 14:18:36 UTC  CROP  P32 P32_c01.jpg scan_box=1135,2053,1308,2145 size=700x372
2026-12-03 14:18:36 UTC  CROP  P34 P34_c01.jpg scan_box=617,2180,956,2259 size=700x163
2026-12-03 14:18:36 UTC  CROP  P35 P35_c01.jpg scan_box=1000,2160,1316,2244 size=700x186
2026-12-03 14:18:36 UTC  CROP  P36 P36_c01.jpg scan_box=265,2275,388,2338 size=700x359
2026-12-03 14:18:37 UTC  CROP  P37 P37_c01.jpg scan_box=1264,2239,1412,2305 size=700x312
2026-12-03 14:18:37 UTC  CROP  P38 P38_c01.jpg scan_box=46,925,620,1251 size=700x398 on=G03
2026-12-03 14:18:37 UTC  CROP  P38 P38_c02.jpg scan_box=2,1193,436,1575 size=700x616 on=G03
2026-12-03 14:19:17 UTC  CROP  P02 P02_c03.jpg scan_box=1145,136,1434,242 size=700x257
2026-12-03 14:19:17 UTC  CROP  P30 P30_c02.jpg scan_box=1224,1965,1379,2046 size=700x366
2026-12-03 14:19:18 UTC  CROP  P02 P02_c04.jpg scan_box=864,46,1465,136 size=700x105
2026-12-03 14:20:10 UTC  READINGS  places=25 letters=50 seen_sha256=ab4afcc501abaf3ca93ff89bfe26f6bffe97cbeaceb6b0242109ab2c832be45b
2026-12-03 14:21:35 UTC  CROP  P36 P36_c02.jpg scan_box=394,2256,598,2338 size=700x281
2026-12-03 14:21:35 UTC  CROP  P38 P38_c03.jpg scan_box=165,969,554,1345 size=700x677 on=G03
2026-12-03 14:24:12 UTC  APPLY  places=25 changed=8 page_sha256=4ac9d8bbb696b9ee483616f3e2ccc1a3d683fb9bb3d5ab3b94198da8ef6a7902 answers_sha256=314a54289669d656f7db9956a9dd16318310e9ad4dab8d81f05e229fef71d704 unknown_commands=0
2026-12-03 14:24:12 UTC  DONE  all conditions hold
```
