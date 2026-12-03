# How the run worked: Q46_03_46_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_03_46_066

Page: cote 46, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:55 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=31
2026-12-03 15:36:45 UTC  CROP  P01 P01_c01.jpg scan_box=215,27,602,128 size=700x183
2026-12-03 15:36:45 UTC  CROP  P02 P02_c01.jpg scan_box=969,120,1542,222 size=700x125
2026-12-03 15:36:47 UTC  CROP  P03 P03_c01.jpg scan_box=1097,213,1277,293 size=700x311
2026-12-03 15:36:48 UTC  CROP  P05 P05_c01.jpg scan_box=1290,300,1455,393 size=700x395
2026-12-03 15:36:49 UTC  CROP  P05 P05_c02.jpg scan_box=1561,309,1753,411 size=700x372
2026-12-03 15:36:50 UTC  CROP  P06 P06_c01.jpg scan_box=775,394,1098,487 size=700x202
2026-12-03 15:36:51 UTC  CROP  P09 P09_c01.jpg scan_box=675,692,783,762 size=700x454
2026-12-03 15:36:51 UTC  CROP  P10 P10_c01.jpg scan_box=803,678,1204,766 size=700x154
2026-12-03 15:36:52 UTC  CROP  P11 P11_c01.jpg scan_box=236,764,558,860 size=700x209
2026-12-03 15:36:52 UTC  CROP  P13 P13_c01.jpg scan_box=1303,732,1572,834 size=700x265
2026-12-03 15:36:53 UTC  CROP  P14 P14_c01.jpg scan_box=1433,731,1620,835 size=700x389
2026-12-03 15:36:53 UTC  CROP  P15 P15_c01.jpg scan_box=432,854,721,945 size=700x220
2026-12-03 15:36:54 UTC  CROP  P17 P17_c01.jpg scan_box=661,924,857,1016 size=700x329
2026-12-03 15:36:55 UTC  CROP  P19 P19_c01.jpg scan_box=1145,1018,1565,1128 size=700x183
2026-12-03 15:36:55 UTC  CROP  P20 P20_c01.jpg scan_box=1603,1182,1688,1280 size=607x700
2026-12-03 15:36:56 UTC  CROP  P21 P21_c01.jpg scan_box=430,1351,675,1430 size=700x226
2026-12-03 15:36:57 UTC  CROP  P21 P21_c02.jpg scan_box=1280,1348,1667,1450 size=700x184
2026-12-03 15:36:57 UTC  CROP  P25 P25_c01.jpg scan_box=858,1669,1216,1750 size=700x158
2026-12-03 15:36:58 UTC  CROP  P26 P26_c01.jpg scan_box=318,1780,431,1853 size=700x452
2026-12-03 15:36:59 UTC  CROP  P28 P28_c01.jpg scan_box=560,1960,1043,2055 size=700x138
2026-12-03 15:36:59 UTC  CROP  P29 P29_c01.jpg scan_box=685,2031,745,2107 size=553x700
2026-12-03 15:37:00 UTC  CROP  P32 P32_c01.jpg scan_box=1518,398,1763,557 size=700x454 on=G01
2026-12-03 15:39:18 UTC  READINGS  places=20 letters=37 seen_sha256=aa04a84236d659de7f91cb05bd52b1d40107fbd5c97592f11e40d97584038710
2026-12-03 15:41:40 UTC  CROP  P14 P14_c02.jpg scan_box=225,854,307,949 size=604x700
2026-12-03 15:41:40 UTC  CROP  X02 X02_c01.jpg scan_box=1128,387,1566,485 size=700x157 on=G01
2026-12-03 15:43:41 UTC  APPLY  places=20 changed=14 page_sha256=595acef485c832b429d892453522e8bab5ab8fc2f4cd3e867e7c18c402b03234 answers_sha256=168d06a12315aa6d2dafc7ce2cca1e456a656866d2f41fcae9e7bb72b8f22781 unknown_commands=0
2026-12-03 15:43:41 UTC  DONE  all conditions hold
2026-12-03 15:49:41 UTC  DONE  all conditions hold
2026-12-03 16:00:06 UTC  DONE  all conditions hold
```
