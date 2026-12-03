# How the run worked: Q156x7_08_156-7_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_08_156-7_046

Page: cote 156-7, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 12:02:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:53:47 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=30
2026-12-03 11:55:21 UTC  CROP  P01 P01_c01.jpg scan_box=599,76,697,134 size=700x414
2026-12-03 11:55:21 UTC  CROP  P02 P02_c01.jpg scan_box=131,94,330,234 size=700x492
2026-12-03 11:55:21 UTC  CROP  P03 P03_c01.jpg scan_box=565,148,793,242 size=700x289
2026-12-03 11:55:21 UTC  CROP  P04 P04_c01.jpg scan_box=322,235,586,293 size=700x154
2026-12-03 11:55:21 UTC  CROP  P05 P05_c01.jpg scan_box=1067,232,1343,327 size=700x241
2026-12-03 11:55:21 UTC  CROP  P08 P08_c01.jpg scan_box=435,556,730,636 size=700x190
2026-12-03 11:55:21 UTC  CROP  P09 P09_c01.jpg scan_box=1293,533,1629,626 size=700x194
2026-12-03 11:55:22 UTC  CROP  P10 P10_c01.jpg scan_box=471,625,595,717 size=700x519
2026-12-03 11:55:22 UTC  CROP  P12 P12_c01.jpg scan_box=436,705,692,816 size=700x304
2026-12-03 11:55:22 UTC  CROP  P13 P13_c01.jpg scan_box=428,828,580,914 size=700x396
2026-12-03 11:55:22 UTC  CROP  P14 P14_c01.jpg scan_box=1145,743,1622,913 size=700x249
2026-12-03 11:55:22 UTC  CROP  P15 P15_c01.jpg scan_box=498,895,748,990 size=700x266
2026-12-03 11:55:22 UTC  CROP  P16 P16_c01.jpg scan_box=907,987,1150,1101 size=700x328
2026-12-03 11:55:22 UTC  CROP  P17 P17_c01.jpg scan_box=442,1167,600,1258 size=700x403
2026-12-03 11:55:23 UTC  CROP  P18 P18_c01.jpg scan_box=961,1143,1081,1221 size=700x455
2026-12-03 11:55:23 UTC  CROP  P19 P19_c01.jpg scan_box=909,1208,1180,1278 size=700x181
2026-12-03 11:55:23 UTC  CROP  P20 P20_c01.jpg scan_box=1196,1428,1416,1511 size=700x264
2026-12-03 11:55:23 UTC  CROP  P21 P21_c01.jpg scan_box=1429,1427,1564,1505 size=700x404
2026-12-03 11:55:23 UTC  CROP  P22 P22_c01.jpg scan_box=961,1542,1100,1638 size=700x483
2026-12-03 11:55:23 UTC  CROP  P23 P23_c01.jpg scan_box=437,1917,577,1992 size=700x375
2026-12-03 11:55:23 UTC  CROP  P24 P24_c01.jpg scan_box=1082,1975,1289,2064 size=700x301
2026-12-03 11:55:23 UTC  CROP  P25 P25_c01.jpg scan_box=1286,2027,1415,2089 size=700x336
2026-12-03 11:55:24 UTC  CROP  P26 P26_c01.jpg scan_box=940,2098,1108,2175 size=700x321
2026-12-03 11:55:24 UTC  CROP  P27 P27_c01.jpg scan_box=1206,2144,1512,2226 size=700x188
2026-12-03 11:55:24 UTC  CROP  P28 P28_c01.jpg scan_box=311,2250,387,2312 size=700x571
2026-12-03 11:55:24 UTC  CROP  P29 P29_c01.jpg scan_box=663,2226,813,2294 size=700x317
2026-12-03 11:55:24 UTC  CROP  P30 P30_c01.jpg scan_box=313,2285,539,2343 size=700x180
2026-12-03 11:55:24 UTC  CROP  P31 P31_c01.jpg scan_box=23,294,239,486 size=700x622 on=page.jpg
2026-12-03 11:55:24 UTC  CROP  P32 P32_c01.jpg scan_box=15,446,255,713 size=629x700 on=page.jpg
2026-12-03 11:55:25 UTC  CROP  P33 P33_c01.jpg scan_box=11,713,247,1012 size=553x700 on=page.jpg
2026-12-03 11:55:25 UTC  CROP  P34 P34_c01.jpg scan_box=3,426,251,769 size=506x700 on=page.jpg
2026-12-03 11:57:38 UTC  READINGS  places=31 letters=61 seen_sha256=f9a37415d840c65bcc3c8f76eeafaabee3a86afad664b5abc88be576daa96af3
2026-12-03 11:59:27 UTC  CROP  P22 P22_c02.jpg scan_box=583,1674,836,1912 size=700x658
2026-12-03 11:59:28 UTC  CROP  P32 P32_c02.jpg scan_box=9,415,264,761 size=516x700 on=G01
2026-12-03 11:59:28 UTC  CROP  P34 P34_c02.jpg scan_box=130,92,327,234 size=700x505 on=G01
2026-12-03 11:59:28 UTC  CROP  P14 P14_c02.jpg scan_box=221,898,497,1028 size=700x330
2026-12-03 12:02:00 UTC  APPLY  places=31 changed=10 page_sha256=8cdf85548c10cee1257f4f8f40b5fafd9c7e33f2585c25cbfe50fcc634830d76 answers_sha256=fdde91decc1379cdc1ad38d3486c26825012047edafc9b42ebf1980f485b0030 unknown_commands=0
2026-12-03 12:02:00 UTC  DONE  all conditions hold
```
