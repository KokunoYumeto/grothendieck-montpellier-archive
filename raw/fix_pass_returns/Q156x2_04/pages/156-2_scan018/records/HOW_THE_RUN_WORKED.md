# How the run worked: Q156x2_04_156-2_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_04_156-2_018

Page: cote 156-2, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:50:50 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=32
2026-12-03 14:52:57 UTC  CROP  P01 P01_c01.jpg scan_box=456,103,548,164 size=700x464
2026-12-03 14:52:57 UTC  CROP  P02 P02_c01.jpg scan_box=717,89,860,172 size=700x406
2026-12-03 14:52:57 UTC  CROP  P03 P03_c01.jpg scan_box=1079,63,1198,181 size=700x694
2026-12-03 14:52:57 UTC  CROP  P04 P04_c01.jpg scan_box=1364,153,1545,238 size=700x329
2026-12-03 14:52:58 UTC  CROP  P05 P05_c01.jpg scan_box=1417,175,1620,273 size=700x338
2026-12-03 14:52:58 UTC  CROP  P06 P06_c01.jpg scan_box=507,293,726,385 size=700x294
2026-12-03 14:52:58 UTC  CROP  P07 P07_c01.jpg scan_box=888,304,955,394 size=521x700
2026-12-03 14:52:58 UTC  CROP  P08 P08_c01.jpg scan_box=1044,298,1172,416 size=700x645
2026-12-03 14:52:58 UTC  CROP  P10 P10_c01.jpg scan_box=1167,385,1461,538 size=700x364
2026-12-03 14:52:59 UTC  CROP  P17 P17_c01.jpg scan_box=559,1203,860,1384 size=700x421
2026-12-03 14:52:59 UTC  CROP  P18 P18_c01.jpg scan_box=613,1415,859,1484 size=700x196 on=G04
2026-12-03 14:52:59 UTC  CROP  P19 P19_c01.jpg scan_box=969,1449,1354,1621 size=700x313
2026-12-03 14:52:59 UTC  CROP  P21 P21_c01.jpg scan_box=35,1229,570,1738 size=700x666 on=page.jpg
2026-12-03 14:52:59 UTC  CROP  P21 P21_c02.jpg scan_box=242,1233,418,1428 size=632x700 on=page.jpg
2026-12-03 14:53:00 UTC  CROP  P22 P22_c01.jpg scan_box=1027,1714,1381,1835 size=700x239
2026-12-03 14:53:00 UTC  CROP  P23 P23_c01.jpg scan_box=688,1813,1140,1929 size=700x180
2026-12-03 14:53:00 UTC  CROP  P24 P24_c01.jpg scan_box=1180,1806,1545,1887 size=700x155
2026-12-03 14:53:00 UTC  CROP  P25 P25_c01.jpg scan_box=521,2021,838,2123 size=700x225
2026-12-03 14:53:00 UTC  CROP  P27 P27_c01.jpg scan_box=1151,1916,1543,2069 size=700x273
2026-12-03 14:53:01 UTC  CROP  P28 P28_c01.jpg scan_box=1362,2024,1662,2147 size=700x287
2026-12-03 14:53:01 UTC  CROP  P29 P29_c01.jpg scan_box=441,2119,689,2206 size=700x246
2026-12-03 14:53:01 UTC  CROP  P30 P30_c01.jpg scan_box=570,2191,686,2265 size=700x447
2026-12-03 14:53:02 UTC  CROP  P32 P32_c01.jpg scan_box=1155,2116,1393,2212 size=700x282
2026-12-03 14:53:02 UTC  CROP  P33 P33_c01.jpg scan_box=1027,2250,1280,2348 size=700x271
2026-12-03 14:53:02 UTC  CROP  P33 P33_c02.jpg scan_box=1243,2247,1656,2348 size=700x171
2026-12-03 14:53:02 UTC  CROP  P34 P34_c01.jpg scan_box=11,724,366,1293 size=437x700 on=page.jpg
2026-12-03 14:53:03 UTC  CROP  P35 P35_c01.jpg scan_box=17,961,315,1254 size=700x688
2026-12-03 14:54:58 UTC  CROP  P33 P33_c03.jpg scan_box=1518,2276,1594,2344 size=700x626
2026-12-03 14:55:51 UTC  READINGS  places=28 letters=56 seen_sha256=d59c6b75655e9d7a54384ec0380baa1cfd1bbbdd71162418c9aba17e7dd727a4
2026-12-03 14:58:21 UTC  CROP  X01 X01_c01.jpg scan_box=1152,1957,1247,2065 size=616x700 on=G05
2026-12-03 14:58:21 UTC  CROP  X02 X02_c01.jpg scan_box=765,829,859,961 size=498x700 on=G02
2026-12-03 14:58:21 UTC  CROP  P35 P35_c02.jpg scan_box=16,777,300,1058 size=700x693
2026-12-03 15:01:26 UTC  APPLY  places=28 changed=14 page_sha256=f8a50cc75c4d2f4939c77b748062cd4081b8fc29e4bc049208f5707c3fb8be8a answers_sha256=b68fda9a1f2fa5cb6c4afc0e5a02f997151222ff3d9cf4e4d78059da852bd340 unknown_commands=0
2026-12-03 15:01:26 UTC  DONE  all conditions hold
2026-12-03 15:04:49 UTC  DONE  all conditions hold
```
