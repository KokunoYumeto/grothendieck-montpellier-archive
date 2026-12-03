# How the run worked: Q64_17_64_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_17_64_034

Page: cote 64, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:15 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-03 15:35:23 UTC  CROP  P01 P01_c01.jpg scan_box=287,56,457,128 size=700x296
2026-12-03 15:35:24 UTC  CROP  P03 P03_c01.jpg scan_box=1247,536,1461,622 size=700x281
2026-12-03 15:35:25 UTC  CROP  P04 P04_c01.jpg scan_box=650,632,800,703 size=700x331
2026-12-03 15:35:25 UTC  CROP  P05 P05_c01.jpg scan_box=882,629,983,696 size=700x464
2026-12-03 15:35:26 UTC  CROP  P06 P06_c01.jpg scan_box=562,789,844,966 size=700x439
2026-12-03 15:35:26 UTC  CROP  P07 P07_c01.jpg scan_box=376,1066,519,1136 size=700x343
2026-12-03 15:35:27 UTC  CROP  P08 P08_c01.jpg scan_box=568,1171,910,1439 size=700x549
2026-12-03 15:35:27 UTC  CROP  P08 P08_c02.jpg scan_box=1258,1167,1655,1375 size=700x367
2026-12-03 15:35:28 UTC  CROP  P10 P10_c01.jpg scan_box=947,1484,1289,1585 size=700x207
2026-12-03 15:35:28 UTC  CROP  P13 P13_c01.jpg scan_box=659,1674,1053,1773 size=700x176
2026-12-03 15:35:28 UTC  CROP  P15 P15_c01.jpg scan_box=1233,1752,1455,1840 size=700x277
2026-12-03 15:35:29 UTC  CROP  P15 P15_c02.jpg scan_box=1440,1749,1668,1859 size=700x338
2026-12-03 15:35:29 UTC  CROP  P16 P16_c01.jpg scan_box=738,1964,1105,2070 size=700x202
2026-12-03 15:35:29 UTC  CROP  P17 P17_c01.jpg scan_box=1150,1974,1365,2037 size=700x205
2026-12-03 15:35:30 UTC  CROP  P19 P19_c01.jpg scan_box=25,821,434,1011 size=700x325 on=G02
2026-12-03 15:36:38 UTC  READINGS  places=13 letters=26 seen_sha256=760d8c231d09b6a76360afcbd495d84af8940f2eb1d4f9176089d15410c84983
2026-12-03 15:38:12 UTC  CROP  P19 P19_c02.jpg scan_box=49,934,254,1007 size=700x249 on=G02
2026-12-03 15:39:46 UTC  APPLY  places=13 changed=9 page_sha256=c565cef59411d891273a9c2385f1c08c6e58a4a515c00d5f7fef40d6c8796daf answers_sha256=697e9a50429adec6b7a521d8b3c22a9b22b1d0c92dba900ae80d9b543f92a1b3 unknown_commands=0
2026-12-03 15:39:46 UTC  DONE  all conditions hold
2026-12-03 16:04:10 UTC  DONE  all conditions hold
```
