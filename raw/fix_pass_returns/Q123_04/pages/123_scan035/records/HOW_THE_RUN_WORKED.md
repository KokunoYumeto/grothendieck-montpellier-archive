# How the run worked: Q123_04_123_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_04_123_035

Page: cote 123, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 12:06:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:00:44 UTC  PLACES  places=22 pictures=6 his=2 placed_by_map=34
2026-12-03 12:02:17 UTC  CROP  P01 P01_c01.jpg scan_box=807,77,1081,155 size=700x199
2026-12-03 12:02:17 UTC  CROP  P03 P03_c01.jpg scan_box=774,246,932,312 size=700x292
2026-12-03 12:02:17 UTC  CROP  P03 P03_c02.jpg scan_box=1287,267,1553,370 size=700x271
2026-12-03 12:02:17 UTC  CROP  P04 P04_c01.jpg scan_box=114,372,641,443 size=700x94
2026-12-03 12:02:18 UTC  CROP  P05 P05_c01.jpg scan_box=1438,466,1627,553 size=700x322
2026-12-03 12:02:18 UTC  CROP  P05 P05_c02.jpg scan_box=571,554,919,781 size=700x457
2026-12-03 12:02:18 UTC  CROP  P06 P06_c01.jpg scan_box=1197,759,1433,839 size=700x237
2026-12-03 12:02:18 UTC  CROP  P07 P07_c01.jpg scan_box=1024,812,1163,897 size=700x428
2026-12-03 12:02:18 UTC  CROP  P08 P08_c01.jpg scan_box=1301,964,1569,1045 size=700x212
2026-12-03 12:02:18 UTC  CROP  P09 P09_c01.jpg scan_box=1095,1065,1314,1131 size=700x211
2026-12-03 12:02:18 UTC  CROP  P10 P10_c01.jpg scan_box=296,1152,518,1343 size=700x602
2026-12-03 12:02:19 UTC  CROP  P10 P10_c02.jpg scan_box=999,1141,1382,1224 size=700x152
2026-12-03 12:02:19 UTC  CROP  P12 P12_c01.jpg scan_box=1170,1382,1348,1442 size=700x236
2026-12-03 12:02:19 UTC  CROP  P13 P13_c01.jpg scan_box=485,1469,699,1541 size=700x236
2026-12-03 12:02:19 UTC  CROP  P14 P14_c01.jpg scan_box=1338,1426,1461,1513 size=700x495
2026-12-03 12:02:19 UTC  CROP  P18 P18_c01.jpg scan_box=870,1609,969,1676 size=700x474
2026-12-03 12:02:19 UTC  CROP  P20 P20_c01.jpg scan_box=1131,1652,1336,1734 size=700x280
2026-12-03 12:02:20 UTC  CROP  P21 P21_c01.jpg scan_box=364,1790,551,1890 size=700x374
2026-12-03 12:02:20 UTC  CROP  P23 P23_c01.jpg scan_box=1111,1781,1358,1868 size=700x247
2026-12-03 12:02:20 UTC  CROP  P24 P24_c01.jpg scan_box=1470,1750,1646,1833 size=700x330
2026-12-03 12:02:20 UTC  CROP  P26 P26_c01.jpg scan_box=1406,1820,1578,1884 size=700x260
2026-12-03 12:02:20 UTC  CROP  P31 P31_c01.jpg scan_box=1429,1980,1486,2050 size=570x700
2026-12-03 12:02:20 UTC  CROP  P33 P33_c01.jpg scan_box=679,2221,878,2282 size=700x215
2026-12-03 12:02:21 UTC  CROP  P34 P34_c01.jpg scan_box=518,2294,671,2354 size=700x275
2026-12-03 12:03:58 UTC  READINGS  places=22 letters=43 seen_sha256=47635f76a751da9eb6ad0647b3e17e6233921e0ae4c3f30b27b7bbe16e36e350
2026-12-03 12:06:52 UTC  APPLY  places=22 changed=9 page_sha256=7982e563011f71e59c8e8614de39df10a3dac2c24459d05ee698984c845d9263 answers_sha256=9a7a619c1048a062cbedb267755388336c7b2b4f35802a3fdf9c6fd54b166c42 unknown_commands=0
2026-12-03 12:06:52 UTC  DONE  all conditions hold
```
