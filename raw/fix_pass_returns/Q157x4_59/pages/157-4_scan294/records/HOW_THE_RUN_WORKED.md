# How the run worked: Q157x4_59_157-4_294

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_59_157-4_294

Page: cote 157-4, scan 294. Written by tools/done.py from out/progress.log, 2026-12-03 18:59:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:53:12 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=24
2026-12-03 18:54:02 UTC  CROP  P01 P01_c01.jpg scan_box=778,146,1657,225 size=700x63 on=G01
2026-12-03 18:54:02 UTC  CROP  P02 P02_c01.jpg scan_box=1440,291,1484,338 size=655x700 on=G01
2026-12-03 18:54:02 UTC  CROP  P03 P03_c01.jpg scan_box=742,482,970,681 size=700x611 on=G02
2026-12-03 18:54:02 UTC  CROP  P11 P11_c01.jpg scan_box=1256,1353,1509,1438 size=700x235 on=G03
2026-12-03 18:54:02 UTC  CROP  P12 P12_c01.jpg scan_box=268,1490,663,1627 size=700x243 on=G03
2026-12-03 18:54:02 UTC  CROP  P14 P14_c01.jpg scan_box=273,1582,581,1671 size=700x202 on=G03
2026-12-03 18:54:03 UTC  CROP  P16 P16_c01.jpg scan_box=916,1540,1299,1703 size=700x298 on=G04
2026-12-03 18:54:03 UTC  CROP  P19 P19_c01.jpg scan_box=523,1624,691,1700 size=700x317 on=G04
2026-12-03 18:54:03 UTC  CROP  P22 P22_c01.jpg scan_box=673,1678,801,1740 size=700x339 on=G04
2026-12-03 18:54:03 UTC  CROP  P23 P23_c01.jpg scan_box=677,2220,843,2281 size=700x257 on=G05
2026-12-03 18:54:03 UTC  CROP  P24 P24_c01.jpg scan_box=1480,2176,1626,2287 size=700x532 on=G05
2026-12-03 18:54:03 UTC  CROP  P25 P25_c01.jpg scan_box=27,127,415,526 size=681x700 on=page.jpg
2026-12-03 18:55:24 UTC  CROP  P11 P11_c02.jpg scan_box=1499,1380,1666,1446 size=700x277 on=G04
2026-12-03 18:56:15 UTC  READINGS  places=12 letters=12 seen_sha256=4219e91be0c8ed282e7dc21d6526527f4977a9715a7ee079d39451110c84434d
2026-12-03 18:57:19 UTC  CROP  P01 P01_c02.jpg scan_box=931,213,1067,279 size=700x340 on=G01
2026-12-03 18:57:19 UTC  CROP  P26 P26_c01.jpg scan_box=19,1514,327,2132 size=349x700 on=page.jpg
2026-12-03 18:58:10 UTC  CROP  X01 X01_c01.jpg scan_box=147,1673,235,1777 size=592x700 on=page.jpg
2026-12-03 18:59:43 UTC  APPLY  places=12 changed=8 page_sha256=daaa6e0ebe27027d363b929121a85c53a76903bcc2a748674fd8052610ae6322 answers_sha256=5b34b5bc94940b54548b3c52bc95d9d31aacd498d9f9f0961640794c71991106 unknown_commands=0
2026-12-03 18:59:43 UTC  DONE  all conditions hold
```
