# How the run worked: Q134x2_04_134-2_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_04_134-2_054

Page: cote 134-2, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:26 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=24
2026-12-02 19:33:31 UTC  CROP  P01 P01_c01.jpg scan_box=824,105,926,177 size=700x494
2026-12-02 19:33:32 UTC  CROP  P02 P02_c01.jpg scan_box=1152,109,1243,173 size=700x492
2026-12-02 19:33:33 UTC  CROP  P03 P03_c01.jpg scan_box=437,165,530,237 size=700x542
2026-12-02 19:33:34 UTC  CROP  P05 P05_c01.jpg scan_box=667,580,714,624 size=700x655
2026-12-02 19:33:35 UTC  CROP  P06 P06_c01.jpg scan_box=729,582,773,625 size=700x684
2026-12-02 19:33:36 UTC  CROP  P07 P07_c01.jpg scan_box=569,644,629,705 size=689x700
2026-12-02 19:33:38 UTC  CROP  P07 P07_c02.jpg scan_box=1177,630,1301,722 size=700x519
2026-12-02 19:33:39 UTC  CROP  P11 P11_c01.jpg scan_box=1156,1170,1261,1264 size=700x627
2026-12-02 19:33:40 UTC  CROP  P11 P11_c02.jpg scan_box=1262,1185,1446,1257 size=700x274
2026-12-02 19:33:40 UTC  CROP  P12 P12_c01.jpg scan_box=572,1260,655,1323 size=700x531
2026-12-02 19:33:41 UTC  CROP  P14 P14_c01.jpg scan_box=1231,1320,1295,1383 size=700x689
2026-12-02 19:33:42 UTC  CROP  P15 P15_c01.jpg scan_box=293,1388,358,1450 size=700x668
2026-12-02 19:33:42 UTC  CROP  P16 P16_c01.jpg scan_box=1250,1427,1331,1515 size=644x700
2026-12-02 19:33:43 UTC  CROP  P16 P16_c02.jpg scan_box=1377,1429,1490,1513 size=700x520
2026-12-02 19:33:44 UTC  CROP  P17 P17_c01.jpg scan_box=652,1496,772,1587 size=700x531
2026-12-02 19:33:44 UTC  CROP  P18 P18_c01.jpg scan_box=834,1506,966,1587 size=700x430
2026-12-02 19:33:45 UTC  CROP  P19 P19_c01.jpg scan_box=319,1636,421,1698 size=700x425
2026-12-02 19:33:45 UTC  CROP  P20 P20_c01.jpg scan_box=592,1641,671,1715 size=700x656
2026-12-02 19:33:46 UTC  CROP  P21 P21_c01.jpg scan_box=667,1636,739,1719 size=607x700
2026-12-02 19:33:47 UTC  CROP  P22 P22_c01.jpg scan_box=732,1631,810,1705 size=700x664
2026-12-02 19:33:48 UTC  CROP  P25 P25_c01.jpg scan_box=32,1396,221,1561 size=700x611
2026-12-02 19:35:03 UTC  READINGS  places=18 letters=36 seen_sha256=36d33dde6ea6d2238ef570583819eda8d7af10375a9322d2c643f20711322aea
2026-12-02 19:37:54 UTC  APPLY-STOPPED  rows P05 and P06 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:38:20 UTC  APPLY  places=18 changed=11 page_sha256=5a50b4cdf627a91be07ee4a30d31b773714a798ebe6f741982ee13a1b8b5c824 answers_sha256=eb6c39abb24b18e5e9d0846cf395e6dae98c346c8435139148be1ac91500ebf9 unknown_commands=0
2026-12-02 19:38:20 UTC  DONE  all conditions hold
```
