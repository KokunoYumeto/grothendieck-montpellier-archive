# How the run worked: Q156x6_07_156-6_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_07_156-6_065

Page: cote 156-6, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: P21 (none (G04 x0.95)).

## The log

```
2026-12-03 11:52:53 UTC  PLACES  places=20 pictures=6 his=4 placed_by_map=24
2026-12-03 11:55:14 UTC  CROP  P01 P01_c01.jpg scan_box=283,139,801,242 size=700x139
2026-12-03 11:55:14 UTC  CROP  P02 P02_c01.jpg scan_box=656,238,752,318 size=700x583
2026-12-03 11:55:15 UTC  CROP  P05 P05_c01.jpg scan_box=708,299,1384,533 size=700x242
2026-12-03 11:55:15 UTC  CROP  P07 P07_c01.jpg scan_box=798,892,880,987 size=604x700
2026-12-03 11:55:15 UTC  CROP  P08 P08_c01.jpg scan_box=1350,856,1511,967 size=700x483
2026-12-03 11:55:15 UTC  CROP  P09 P09_c01.jpg scan_box=255,1042,444,1144 size=700x378
2026-12-03 11:55:15 UTC  CROP  P14 P14_c01.jpg scan_box=1399,1166,1560,1262 size=700x417
2026-12-03 11:55:15 UTC  CROP  P15 P15_c01.jpg scan_box=635,1283,943,1504 size=700x502
2026-12-03 11:55:16 UTC  CROP  P16 P16_c01.jpg scan_box=508,1567,904,1710 size=700x253
2026-12-03 11:55:16 UTC  CROP  P16 P16_c02.jpg scan_box=1188,1515,1473,1671 size=700x383
2026-12-03 11:55:16 UTC  CROP  P18 P18_c01.jpg scan_box=1261,1699,1504,1813 size=700x328
2026-12-03 11:55:16 UTC  CROP  P26 P26_c01.jpg scan_box=0,0,626,634 size=691x700 on=page.jpg
2026-12-03 11:56:17 UTC  CROP  P27 P27_c01.jpg scan_box=3,424,571,1022 size=665x700 on=M02
2026-12-03 11:56:17 UTC  CROP  P28 P28_c01.jpg scan_box=408,436,919,949 size=697x700 on=M02
2026-12-03 11:56:17 UTC  CROP  P29 P29_c01.jpg scan_box=852,638,1215,1002 size=698x700 on=G02
2026-12-03 11:56:17 UTC  CROP  P30 P30_c01.jpg scan_box=1443,223,1675,606 size=424x700 on=G01
2026-12-03 11:56:17 UTC  CROP  P31 P31_c01.jpg scan_box=0,1033,510,1648 size=580x700 on=G03
2026-12-03 11:56:17 UTC  CROP  P32 P32_c01.jpg scan_box=0,1363,567,2040 size=586x700 on=G03
2026-12-03 11:57:06 UTC  READINGS  places=20 letters=38 seen_sha256=9d414530446628dea5cef60ebf8d6aed8d79eb54677211348408953a379986d2
2026-12-03 11:58:31 UTC  CROP  P25 P25_c01.jpg scan_box=237,809,417,916 size=700x416 on=G02
2026-12-03 11:58:31 UTC  CROP  P26 P26_c02.jpg scan_box=185,51,623,565 size=596x700 on=G01
2026-12-03 11:58:31 UTC  CROP  P30 P30_c02.jpg scan_box=1118,470,1639,822 size=700x473 on=G01
2026-12-03 11:58:31 UTC  CROP  P32 P32_c02.jpg scan_box=14,1941,287,2319 size=506x700 on=G04
2026-12-03 11:58:31 UTC  CROP  P27 P27_c02.jpg scan_box=13,682,537,1206 size=700x700 on=M02
2026-12-03 12:00:49 UTC  APPLY  places=20 changed=9 page_sha256=b3087f62f184bcf1e06e5d5c23b4713eadec0546e6628173dab70847a2530761 answers_sha256=b4f5dfc7d21f0768986fd2cc19dbf7b4a8f06d6a937694cdf3a8fced9ba600f5 unknown_commands=1
2026-12-03 12:01:02 UTC  APPLY  places=20 changed=9 page_sha256=9431321ff86b4e922dc9bb72a6a39bc06c064c57620849f5c3a99dc78525d030 answers_sha256=ae2319e68c03e48a5296aed896b464e640efb4093e29d22827ee8d266c9f2fa8 unknown_commands=0
2026-12-03 12:01:02 UTC  DONE  all conditions hold
```
