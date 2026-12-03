# How the run worked: Q29_14_29_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_14_29_084

Page: cote 29, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 15 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 1 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:21 UTC  PLACES  places=23 pictures=4 his=15 placed_by_map=30
2026-12-03 15:46:47 UTC  CROP  P02 P02_c01.jpg scan_box=319,81,466,153 size=700x343
2026-12-03 15:46:48 UTC  CROP  P03 P03_c01.jpg scan_box=523,71,839,158 size=700x193
2026-12-03 15:46:48 UTC  CROP  P05 P05_c01.jpg scan_box=572,140,719,255 size=700x548
2026-12-03 15:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=1252,179,1528,281 size=700x259
2026-12-03 15:46:50 UTC  CROP  P08 P08_c01.jpg scan_box=1257,250,1342,331 size=700x667
2026-12-03 15:46:50 UTC  CROP  P09 P09_c01.jpg scan_box=212,400,613,484 size=700x147
2026-12-03 15:46:51 UTC  CROP  P10 P10_c01.jpg scan_box=768,555,862,686 size=502x700
2026-12-03 15:46:52 UTC  CROP  P11 P11_c01.jpg scan_box=261,1030,375,1128 size=700x602
2026-12-03 15:46:52 UTC  CROP  P12 P12_c01.jpg scan_box=397,1034,492,1125 size=700x671
2026-12-03 15:46:53 UTC  CROP  P13 P13_c01.jpg scan_box=462,1111,546,1195 size=700x700
2026-12-03 15:46:53 UTC  CROP  P14 P14_c01.jpg scan_box=1235,1061,1600,1206 size=700x278
2026-12-03 15:46:54 UTC  CROP  P16 P16_c01.jpg scan_box=672,1304,834,1375 size=700x307
2026-12-03 15:46:55 UTC  CROP  P17 P17_c01.jpg scan_box=1518,1293,1681,1377 size=700x361 on=G03
2026-12-03 15:46:55 UTC  CROP  P18 P18_c01.jpg scan_box=497,1387,783,1464 size=700x188
2026-12-03 15:46:56 UTC  CROP  P20 P20_c01.jpg scan_box=516,1467,728,1543 size=700x251
2026-12-03 15:46:57 UTC  CROP  P21 P21_c01.jpg scan_box=785,1466,964,1543 size=700x301
2026-12-03 15:46:57 UTC  CROP  P24 P24_c01.jpg scan_box=517,1552,672,1623 size=700x321
2026-12-03 15:46:58 UTC  CROP  P27 P27_c01.jpg scan_box=1206,1587,1360,1682 size=700x432
2026-12-03 15:46:58 UTC  CROP  P28 P28_c01.jpg scan_box=899,1676,1320,1770 size=700x156
2026-12-03 15:46:59 UTC  CROP  P28 P28_c02.jpg scan_box=1408,1668,1545,1748 size=700x409
2026-12-03 15:47:00 UTC  CROP  P29 P29_c01.jpg scan_box=514,1618,847,1775 size=700x330
2026-12-03 15:47:01 UTC  CROP  P30 P30_c01.jpg scan_box=382,1818,845,2120 size=700x457 on=page
2026-12-03 15:47:02 UTC  CROP  P33 P33_c01.jpg scan_box=1385,1672,1702,2074 size=552x700 on=page
2026-12-03 15:49:49 UTC  READINGS  places=23 letters=46 seen_sha256=853005c07a35acd26053f30e323a39072b9ce73b3279baed35a7ac52195b8ffc
2026-12-03 15:51:54 UTC  CROP  P05 P05_c02.jpg scan_box=625,143,697,201 size=700x564
2026-12-03 15:51:55 UTC  CROP  P29 P29_c02.jpg scan_box=747,1651,837,1725 size=700x576
2026-12-03 15:51:55 UTC  CROP  X01 X01_c01.jpg scan_box=472,405,612,471 size=700x330 on=G01
2026-12-03 15:51:56 UTC  CROP  X02 X02_c01.jpg scan_box=863,557,1300,633 size=700x122 on=G01
2026-12-03 15:54:01 UTC  CROP-REFUSED  X02 used=27 cap=27
2026-12-03 15:55:39 UTC  CROP  P15 P15_c01.jpg scan_box=1345,1210,1588,1304 size=700x271 on=G02
2026-12-03 15:57:11 UTC  APPLY  places=23 changed=14 page_sha256=65f503e919bdf3d5884981c22db31f4440699d99c34e4f5eeef5008e9321bde7 answers_sha256=f53259c9a9643783a3712c29c46a0516f58a7b11675d6d4a38762b2feb30a6a9 unknown_commands=0
2026-12-03 15:57:12 UTC  DONE  all conditions hold
```
