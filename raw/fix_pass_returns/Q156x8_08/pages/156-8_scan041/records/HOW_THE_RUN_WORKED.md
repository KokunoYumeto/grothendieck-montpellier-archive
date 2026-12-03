# How the run worked: Q156x8_08_156-8_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_08_156-8_041

Page: cote 156-8, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:29:00 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=13
2026-12-03 12:29:52 UTC  CROP  P01 P01_c01.jpg scan_box=757,238,1064,350 size=700x255
2026-12-03 12:29:52 UTC  CROP  P01 P01_c02.jpg scan_box=1280,236,1608,316 size=700x171
2026-12-03 12:29:52 UTC  CROP  P02 P02_c01.jpg scan_box=274,354,841,462 size=700x133
2026-12-03 12:29:52 UTC  CROP  P03 P03_c01.jpg scan_box=823,320,1292,411 size=700x136
2026-12-03 12:29:52 UTC  CROP  P05 P05_c01.jpg scan_box=921,598,1115,672 size=700x267
2026-12-03 12:29:52 UTC  CROP  P07 P07_c01.jpg scan_box=501,762,938,961 size=700x319
2026-12-03 12:29:53 UTC  CROP  P07 P07_c02.jpg scan_box=990,840,1240,911 size=700x199
2026-12-03 12:29:53 UTC  CROP  P08 P08_c01.jpg scan_box=1240,951,1667,1049 size=700x161
2026-12-03 12:29:53 UTC  CROP  P08 P08_c02.jpg scan_box=430,1026,746,1106 size=700x177
2026-12-03 12:29:53 UTC  CROP  P09 P09_c01.jpg scan_box=1207,1145,1489,1223 size=700x194
2026-12-03 12:29:53 UTC  CROP  P10 P10_c01.jpg scan_box=322,1333,887,1423 size=700x112
2026-12-03 12:29:53 UTC  CROP  P11 P11_c01.jpg scan_box=1177,1418,1637,1508 size=700x137
2026-12-03 12:29:53 UTC  CROP  P12 P12_c01.jpg scan_box=792,1824,978,1900 size=700x286
2026-12-03 12:29:54 UTC  CROP  P13 P13_c01.jpg scan_box=558,2056,891,2188 size=700x277
2026-12-03 12:29:54 UTC  CROP  P13 P13_c02.jpg scan_box=994,2044,1302,2152 size=700x245
2026-12-03 12:30:43 UTC  CROP  P03 P03_c02.jpg scan_box=1152,303,1587,393 size=700x145
2026-12-03 12:30:43 UTC  CROP  P04 P04_c01.jpg scan_box=866,486,1575,590 size=700x103
2026-12-03 12:31:18 UTC  READINGS  places=11 letters=22 seen_sha256=897d69ec72fba0d4424f0d11dcf07f699329506238ebd2700cb1827783b7d708
2026-12-03 12:32:46 UTC  APPLY  places=11 changed=6 page_sha256=fe4363010f69d332b615d88907f2b76b44765e9a1247e8660752f446028c5716 answers_sha256=b89f1d818b6ba285036debf8c1b580db089e7d100c8b4edeca2d5b1418d84567 unknown_commands=0
2026-12-03 12:32:46 UTC  DONE  all conditions hold
```
