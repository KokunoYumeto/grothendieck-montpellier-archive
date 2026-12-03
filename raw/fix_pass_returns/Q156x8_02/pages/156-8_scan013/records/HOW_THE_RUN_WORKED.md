# How the run worked: Q156x8_02_156-8_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_02_156-8_013

Page: cote 156-8, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 09:08:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:03:07 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=29
2026-12-03 09:04:16 UTC  CROP  P01 P01_c01.jpg scan_box=1030,61,1272,134 size=700x211
2026-12-03 09:04:16 UTC  CROP  P02 P02_c01.jpg scan_box=1383,12,1625,89 size=700x223
2026-12-03 09:04:17 UTC  CROP  P03 P03_c01.jpg scan_box=1245,81,1414,145 size=700x265
2026-12-03 09:04:17 UTC  CROP  P05 P05_c01.jpg scan_box=444,239,834,310 size=700x127
2026-12-03 09:04:17 UTC  CROP  P06 P06_c01.jpg scan_box=942,307,1111,383 size=700x315
2026-12-03 09:04:17 UTC  CROP  P07 P07_c01.jpg scan_box=984,259,1239,331 size=700x198
2026-12-03 09:04:17 UTC  CROP  P10 P10_c01.jpg scan_box=481,418,683,508 size=700x312
2026-12-03 09:04:17 UTC  CROP  P12 P12_c01.jpg scan_box=396,506,1002,591 size=700x98
2026-12-03 09:04:17 UTC  CROP  P13 P13_c01.jpg scan_box=997,579,1281,669 size=700x222
2026-12-03 09:04:18 UTC  CROP  P15 P15_c01.jpg scan_box=952,801,1194,913 size=700x324
2026-12-03 09:04:18 UTC  CROP  P16 P16_c01.jpg scan_box=1209,803,1649,915 size=700x178
2026-12-03 09:04:18 UTC  CROP  P17 P17_c01.jpg scan_box=640,921,970,1005 size=700x178
2026-12-03 09:04:18 UTC  CROP  P23 P23_c01.jpg scan_box=1167,1432,1271,1489 size=700x384
2026-12-03 09:04:18 UTC  CROP  P24 P24_c01.jpg scan_box=1093,1518,1341,1648 size=700x367
2026-12-03 09:04:18 UTC  CROP  P24 P24_c02.jpg scan_box=606,1601,990,1679 size=700x142
2026-12-03 09:04:18 UTC  CROP  P25 P25_c01.jpg scan_box=758,1728,799,1818 size=319x700
2026-12-03 09:04:19 UTC  CROP  P26 P26_c01.jpg scan_box=1075,1800,1287,1919 size=700x393 on=G05
2026-12-03 09:04:19 UTC  CROP  P30 P30_c01.jpg scan_box=23,1053,291,1401 size=539x700 on=page.jpg
2026-12-03 09:04:19 UTC  CROP  P31 P31_c01.jpg scan_box=7,1480,423,1860 size=700x639 on=page.jpg
2026-12-03 09:05:11 UTC  CROP  P25 P25_c02.jpg scan_box=717,1747,785,1808 size=700x628 on=G05
2026-12-03 09:05:43 UTC  READINGS  places=18 letters=35 seen_sha256=d90050a9efd620d10311a2f232ae4f4a16cef0c3f6ed9dbb8ec37ca3bd81e82b
2026-12-03 09:08:50 UTC  APPLY  places=18 changed=12 page_sha256=ba6b5a22dc4e61c39586ef1897fe206387d0786931a25b4f80aa7f599a158596 answers_sha256=c63693073dc16447a36097f35700ebff566e9e35f841472273f102ceecb4bdef unknown_commands=0
2026-12-03 09:08:50 UTC  DONE  all conditions hold
```
