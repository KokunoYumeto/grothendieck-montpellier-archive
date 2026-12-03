# How the run worked: Q47_02_47_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_02_47_009

Page: cote 47, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 15:07:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:01 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=24
2026-12-03 15:02:03 UTC  CROP  P01 P01_c01.jpg scan_box=303,42,373,94 size=700x520
2026-12-03 15:02:03 UTC  CROP  P02 P02_c01.jpg scan_box=409,25,469,89 size=656x700
2026-12-03 15:02:04 UTC  CROP  P03 P03_c01.jpg scan_box=475,12,718,110 size=700x282
2026-12-03 15:02:04 UTC  CROP  P06 P06_c01.jpg scan_box=1064,380,1240,461 size=700x322
2026-12-03 15:02:04 UTC  CROP  P07 P07_c01.jpg scan_box=308,475,594,588 size=700x277
2026-12-03 15:02:04 UTC  CROP  P08 P08_c01.jpg scan_box=994,467,1144,530 size=700x294
2026-12-03 15:02:04 UTC  CROP  P09 P09_c01.jpg scan_box=309,566,446,662 size=700x491
2026-12-03 15:02:05 UTC  CROP  P14 P14_c01.jpg scan_box=383,804,679,916 size=700x265
2026-12-03 15:02:05 UTC  CROP  P15 P15_c01.jpg scan_box=879,855,1121,968 size=700x327
2026-12-03 15:02:05 UTC  CROP  P17 P17_c01.jpg scan_box=432,1112,652,1212 size=700x318
2026-12-03 15:02:05 UTC  CROP  P17 P17_c02.jpg scan_box=1253,1148,1607,1261 size=700x223
2026-12-03 15:02:05 UTC  CROP  P18 P18_c01.jpg scan_box=1003,1417,1507,1528 size=700x154
2026-12-03 15:02:06 UTC  CROP  P18 P18_c02.jpg scan_box=1298,1534,1639,1645 size=700x228
2026-12-03 15:02:06 UTC  CROP  P19 P19_c01.jpg scan_box=804,1749,932,1819 size=700x383
2026-12-03 15:02:06 UTC  CROP  P21 P21_c01.jpg scan_box=522,1936,950,2017 size=700x132
2026-12-03 15:02:07 UTC  CROP  P22 P22_c01.jpg scan_box=1425,1989,1508,2048 size=700x498
2026-12-03 15:02:07 UTC  CROP  P23 P23_c01.jpg scan_box=381,2080,525,2128 size=700x233
2026-12-03 15:02:07 UTC  CROP  P24 P24_c01.jpg scan_box=598,2044,1074,2137 size=700x137
2026-12-03 15:02:07 UTC  CROP  P25 P25_c01.jpg scan_box=43,600,277,770 size=700x509
2026-12-03 15:02:08 UTC  CROP  P26 P26_c01.jpg scan_box=35,1137,267,1282 size=700x438 on=G03
2026-12-03 15:03:19 UTC  READINGS  places=18 letters=35 seen_sha256=5febb97bbef22a5cec5d838171a33d426c63443b327102f0163d0a47f55f2dc5
2026-12-03 15:04:41 UTC  CROP  X01 X01_c01.jpg scan_box=832,32,1050,108 size=700x244 on=G01
2026-12-03 15:04:42 UTC  CROP  P18 P18_c03.jpg scan_box=1229,1247,1588,1323 size=700x148 on=G04
2026-12-03 15:07:31 UTC  APPLY  places=18 changed=4 page_sha256=1f8371adf1fdab19cac1be2e740f86688b903c9b299cda531161d0c86133ebab answers_sha256=214a6ef3dafa285a5d8dd3f7337dbc82a5fe240eec01de24759d4d02f2cf9e0a unknown_commands=0
2026-12-03 15:07:31 UTC  DONE  all conditions hold
```
