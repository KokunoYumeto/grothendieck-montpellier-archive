# How the run worked: P79_04_79_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_04_79_139

Page: cote 79, scan 139. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:38:05 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=26
2026-12-01 18:39:04 UTC  CROP  P01 P01_c01.jpg scan_box=502,55,697,127 size=700x258
2026-12-01 18:39:04 UTC  CROP  P02 P02_c01.jpg scan_box=746,61,832,116 size=700x448
2026-12-01 18:39:05 UTC  CROP  P03 P03_c01.jpg scan_box=1302,167,1503,231 size=700x223
2026-12-01 18:39:05 UTC  CROP  P06 P06_c01.jpg scan_box=599,433,973,530 size=700x182
2026-12-01 18:39:05 UTC  CROP  P06 P06_c02.jpg scan_box=1008,420,1575,537 size=700x144
2026-12-01 18:39:05 UTC  CROP  P08 P08_c01.jpg scan_box=638,743,833,860 size=700x420
2026-12-01 18:39:06 UTC  CROP  P09 P09_c01.jpg scan_box=287,877,352,940 size=700x678
2026-12-01 18:39:06 UTC  CROP  P10 P10_c01.jpg scan_box=1379,822,1636,908 size=700x234
2026-12-01 18:39:06 UTC  CROP  P13 P13_c01.jpg scan_box=878,1401,985,1470 size=700x451
2026-12-01 18:39:07 UTC  CROP  P17 P17_c01.jpg scan_box=877,1583,956,1659 size=700x673
2026-12-01 18:39:07 UTC  CROP  P18 P18_c01.jpg scan_box=1123,1547,1436,1657 size=700x246
2026-12-01 18:39:07 UTC  CROP  P19 P19_c01.jpg scan_box=296,1692,554,1803 size=700x301
2026-12-01 18:39:08 UTC  CROP  P20 P20_c01.jpg scan_box=995,1655,1378,1750 size=700x174 on=G05
2026-12-01 18:39:08 UTC  CROP  P21 P21_c01.jpg scan_box=293,1796,386,1865 size=700x519
2026-12-01 18:39:08 UTC  CROP  P23 P23_c01.jpg scan_box=926,1920,1048,2041 size=700x694
2026-12-01 18:39:08 UTC  CROP  P25 P25_c01.jpg scan_box=972,2112,1151,2204 size=700x360
2026-12-01 18:39:09 UTC  CROP  P26 P26_c01.jpg scan_box=1426,2135,1669,2234 size=700x285
2026-12-01 18:39:09 UTC  CROP  P27 P27_c01.jpg scan_box=152,2067,553,2342 size=700x480 on=G05
2026-12-01 18:40:25 UTC  READINGS  places=16 letters=32 seen_sha256=117f0e5ed5a1b97525d281a3c56c4481baaf2f571851aadd81e4fb304692c9e6
2026-12-01 18:41:29 UTC  CROP  P10 P10_c02.jpg scan_box=745,1030,856,1102 size=700x454 on=G04
2026-12-01 18:42:38 UTC  APPLY  places=16 changed=3 page_sha256=cde7521f0de2f8e00197fc75e01bac34afbd4d447b72df1520dc1ff059785d83 answers_sha256=ef07fb05c65ebb6f9306590530a5839ba8ee14b5ed478d3718b9207d3d276128 unknown_commands=0
2026-12-01 18:42:38 UTC  DONE  all conditions hold
```
