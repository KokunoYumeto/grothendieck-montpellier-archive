# How the run worked: Q94_04_94_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_04_94_022

Page: cote 94, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:09 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=24
2026-12-02 11:51:08 UTC  CROP  P01 P01_c01.jpg scan_box=1401,23,1658,136 size=700x308
2026-12-02 11:51:08 UTC  CROP  P03 P03_c01.jpg scan_box=582,287,1008,376 size=700x146
2026-12-02 11:51:08 UTC  CROP  P04 P04_c01.jpg scan_box=1362,305,1462,369 size=700x448
2026-12-02 11:51:08 UTC  CROP  P05 P05_c01.jpg scan_box=533,375,1186,476 size=700x108
2026-12-02 11:51:08 UTC  CROP  P06 P06_c01.jpg scan_box=611,459,907,543 size=700x199
2026-12-02 11:51:08 UTC  CROP  P07 P07_c01.jpg scan_box=710,540,847,616 size=700x388
2026-12-02 11:51:09 UTC  CROP  P08 P08_c01.jpg scan_box=1185,531,1350,616 size=700x361
2026-12-02 11:51:09 UTC  CROP  P08 P08_c02.jpg scan_box=1370,539,1660,640 size=700x244
2026-12-02 11:51:09 UTC  CROP  P10 P10_c01.jpg scan_box=426,903,514,997 size=655x700
2026-12-02 11:51:09 UTC  CROP  P11 P11_c01.jpg scan_box=1308,902,1521,978 size=700x250
2026-12-02 11:51:09 UTC  CROP  P13 P13_c01.jpg scan_box=1247,1228,1333,1296 size=700x553
2026-12-02 11:51:09 UTC  CROP  P15 P15_c01.jpg scan_box=1329,1381,1663,1509 size=700x268
2026-12-02 11:51:10 UTC  CROP  P15 P15_c02.jpg scan_box=277,1580,494,1665 size=700x274
2026-12-02 11:51:10 UTC  CROP  P16 P16_c01.jpg scan_box=708,1546,1043,1650 size=700x217
2026-12-02 11:51:10 UTC  CROP  P17 P17_c01.jpg scan_box=942,1496,1279,1580 size=700x174
2026-12-02 11:51:10 UTC  CROP  P19 P19_c01.jpg scan_box=1259,1527,1452,1622 size=700x345
2026-12-02 11:51:10 UTC  CROP  P20 P20_c01.jpg scan_box=1219,1604,1662,1714 size=700x174
2026-12-02 11:51:10 UTC  CROP  P22 P22_c01.jpg scan_box=1095,1876,1200,1955 size=700x527
2026-12-02 11:51:11 UTC  CROP  P23 P23_c01.jpg scan_box=1465,1875,1606,1946 size=700x352
2026-12-02 11:51:11 UTC  CROP  P24 P24_c01.jpg scan_box=395,1980,596,2070 size=700x313
2026-12-02 11:52:31 UTC  CROP  P03 P03_c02.jpg scan_box=1023,287,1233,371 size=700x280
2026-12-02 11:52:31 UTC  CROP  P15 P15_c03.jpg scan_box=1320,1361,1670,1506 size=700x290 on=page.jpg
2026-12-02 11:52:32 UTC  CROP  P25 P25_c01.jpg scan_box=11,2045,122,2129 size=700x530
2026-12-02 11:53:04 UTC  CROP  P25 P25_c02.jpg scan_box=1316,1372,1670,1506 size=700x265
2026-12-02 11:53:37 UTC  READINGS  places=20 letters=40 seen_sha256=c1643fad7decf195d634274eb4bb1cc964ae0f158a5776b6f66d505a91361141
2026-12-02 11:55:40 UTC  APPLY  places=20 changed=8 page_sha256=6d2f4aa0e00567f2d62aec36af63aee457f80895cc83a93fcb74479db6e1d4e2 answers_sha256=a84bd9f224bfff9b8365c595554b1b5971ba054b3e1744b2d8c28ec509b398bf unknown_commands=0
2026-12-02 11:55:40 UTC  DONE  all conditions hold
2026-12-02 12:05:55 UTC  DONE  all conditions hold
```
