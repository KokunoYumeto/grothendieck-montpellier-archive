# How the run worked: Q156x2_01_156-2_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_01_156-2_002

Page: cote 156-2, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:46:06 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=28
2026-12-03 11:47:26 UTC  CROP  P01 P01_c01.jpg scan_box=1347,15,1662,131 size=700x258
2026-12-03 11:47:27 UTC  CROP  P03 P03_c01.jpg scan_box=888,134,1107,255 size=700x387
2026-12-03 11:47:27 UTC  CROP  P04 P04_c01.jpg scan_box=459,284,644,369 size=700x322
2026-12-03 11:47:27 UTC  CROP  P06 P06_c01.jpg scan_box=153,385,301,478 size=700x440
2026-12-03 11:47:27 UTC  CROP  P07 P07_c01.jpg scan_box=659,436,1231,495 size=700x72
2026-12-03 11:47:27 UTC  CROP  P08 P08_c01.jpg scan_box=909,485,1023,568 size=700x510
2026-12-03 11:47:27 UTC  CROP  P09 P09_c01.jpg scan_box=1022,488,1132,567 size=700x503
2026-12-03 11:47:28 UTC  CROP  P12 P12_c01.jpg scan_box=1215,676,1435,774 size=700x312
2026-12-03 11:47:28 UTC  CROP  P14 P14_c01.jpg scan_box=71,856,446,1004 size=700x276 on=page.jpg
2026-12-03 11:47:28 UTC  CROP  P18 P18_c01.jpg scan_box=324,1303,454,1372 size=700x372
2026-12-03 11:47:28 UTC  CROP  P19 P19_c01.jpg scan_box=132,1348,456,1450 size=700x220
2026-12-03 11:47:28 UTC  CROP  P21 P21_c01.jpg scan_box=810,1593,907,1694 size=672x700
2026-12-03 11:47:28 UTC  CROP  P22 P22_c01.jpg scan_box=929,1655,1191,1775 size=700x321
2026-12-03 11:47:28 UTC  CROP  P23 P23_c01.jpg scan_box=1431,1692,1582,1809 size=700x542
2026-12-03 11:47:29 UTC  CROP  P24 P24_c01.jpg scan_box=366,1799,482,1914 size=700x694
2026-12-03 11:47:29 UTC  CROP  P25 P25_c01.jpg scan_box=149,1919,432,2039 size=700x297
2026-12-03 11:47:29 UTC  CROP  P26 P26_c01.jpg scan_box=765,1867,1126,1935 size=700x132
2026-12-03 11:47:29 UTC  CROP  P27 P27_c01.jpg scan_box=1343,1928,1469,1987 size=700x328
2026-12-03 11:47:29 UTC  CROP  P29 P29_c01.jpg scan_box=1367,95,1662,315 size=700x522 on=page.jpg
2026-12-03 11:47:29 UTC  CROP  P30 P30_c01.jpg scan_box=3,1685,327,1889 size=700x441 on=page.jpg
2026-12-03 11:47:30 UTC  CROP  P31 P31_c01.jpg scan_box=3,1805,319,1992 size=700x414 on=page.jpg
2026-12-03 11:47:30 UTC  CROP  P32 P32_c01.jpg scan_box=3,1860,255,2172 size=565x700 on=page.jpg
2026-12-03 11:47:30 UTC  CROP  P33 P33_c01.jpg scan_box=19,2072,323,2267 size=700x449 on=page.jpg
2026-12-03 11:48:10 UTC  CROP  P30 P30_c02.jpg scan_box=3,1685,327,2184 size=455x700 on=page.jpg
2026-12-03 11:48:10 UTC  CROP  P26 P26_c02.jpg scan_box=1089,1872,1588,1941 size=700x97
2026-12-03 11:48:56 UTC  READINGS  places=24 letters=47 seen_sha256=cc4190d6532a43d400e1936a2be977c09a80bf5aad368cf374357b8ccf2206f6
2026-12-03 11:50:19 UTC  CROP  P31 P31_c02.jpg scan_box=11,2032,331,2263 size=700x505 on=page.jpg
2026-12-03 11:50:19 UTC  CROP  P33 P33_c02.jpg scan_box=19,1661,359,2100 size=542x700 on=page.jpg
2026-12-03 11:51:21 UTC  CROP  X01 X01_c01.jpg scan_box=165,2129,970,2218 size=700x77 on=G05
2026-12-03 11:52:37 UTC  APPLY  places=24 changed=10 page_sha256=18f08e1a74090d8bf35ca78f4f3c97fa42f88eb3e5bc8b37a748cf4db4ab8d53 answers_sha256=9e835f6aaec4d2403bf0e1b1e2f3cd58a4fc80625d74ba0496fc3160e409601a unknown_commands=0
2026-12-03 11:52:37 UTC  DONE  all conditions hold
```
