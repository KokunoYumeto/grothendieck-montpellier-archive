# How the run worked: Q57_15_57_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_15_57_205

Page: cote 57, scan 205. Written by tools/done.py from out/progress.log, 2026-12-03 12:05:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:58:09 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=31
2026-12-03 11:59:29 UTC  CROP  P01 P01_c01.jpg scan_box=697,46,822,129 size=700x465
2026-12-03 11:59:29 UTC  CROP  P03 P03_c01.jpg scan_box=496,232,636,308 size=700x380
2026-12-03 11:59:30 UTC  CROP  P05 P05_c01.jpg scan_box=719,359,818,420 size=700x431
2026-12-03 11:59:30 UTC  CROP  P07 P07_c01.jpg scan_box=494,604,847,695 size=700x180
2026-12-03 11:59:30 UTC  CROP  P10 P10_c01.jpg scan_box=971,727,1139,788 size=700x254
2026-12-03 11:59:30 UTC  CROP  P11 P11_c01.jpg scan_box=1294,669,1485,797 size=700x469
2026-12-03 11:59:30 UTC  CROP  P12 P12_c01.jpg scan_box=408,831,507,899 size=700x481
2026-12-03 11:59:30 UTC  CROP  P13 P13_c01.jpg scan_box=1198,803,1592,890 size=700x155
2026-12-03 11:59:30 UTC  CROP  P14 P14_c01.jpg scan_box=980,951,1151,1018 size=700x274
2026-12-03 11:59:31 UTC  CROP  P15 P15_c01.jpg scan_box=890,1034,1025,1093 size=700x306
2026-12-03 11:59:31 UTC  CROP  P16 P16_c01.jpg scan_box=394,1131,628,1226 size=700x284
2026-12-03 11:59:31 UTC  CROP  P17 P17_c01.jpg scan_box=411,1248,590,1327 size=700x309
2026-12-03 11:59:31 UTC  CROP  P19 P19_c01.jpg scan_box=418,1343,503,1408 size=700x535
2026-12-03 11:59:31 UTC  CROP  P20 P20_c01.jpg scan_box=695,1336,847,1407 size=700x327
2026-12-03 11:59:31 UTC  CROP  P20 P20_c02.jpg scan_box=966,1336,1068,1408 size=700x494
2026-12-03 11:59:32 UTC  CROP  P21 P21_c01.jpg scan_box=759,1447,850,1520 size=700x562
2026-12-03 11:59:32 UTC  CROP  P22 P22_c01.jpg scan_box=950,1394,1064,1461 size=700x411
2026-12-03 11:59:32 UTC  CROP  P23 P23_c01.jpg scan_box=436,1515,803,1599 size=700x160
2026-12-03 11:59:32 UTC  CROP  P25 P25_c01.jpg scan_box=1319,1594,1520,1689 size=700x331
2026-12-03 11:59:32 UTC  CROP  P26 P26_c01.jpg scan_box=1188,1761,1618,1860 size=700x161 on=G06
2026-12-03 11:59:32 UTC  CROP  P27 P27_c01.jpg scan_box=587,1819,1234,1903 size=700x91 on=G06
2026-12-03 11:59:32 UTC  CROP  P29 P29_c01.jpg scan_box=859,1914,1012,1982 size=700x311
2026-12-03 11:59:33 UTC  CROP  P32 P32_c01.jpg scan_box=67,1879,573,2024 size=700x201 on=G06
2026-12-03 12:00:49 UTC  READINGS  places=25 letters=50 seen_sha256=73f3c409b270886ff4a2b54ab16543b5b64cdcbb2b2296f83314f03ac45078f9
2026-12-03 12:02:14 UTC  CROP  P23 P23_c02.jpg scan_box=1087,1102,1247,1195 size=700x407 on=G03
2026-12-03 12:02:14 UTC  CROP  P24 P24_c01.jpg scan_box=1277,1509,1435,1593 size=700x372 on=G05
2026-12-03 12:02:14 UTC  CROP  P26 P26_c02.jpg scan_box=1394,1684,1600,1801 size=700x398 on=G06
2026-12-03 12:05:11 UTC  APPLY  places=25 changed=7 page_sha256=48914479b698a621960f3bec209e8f2640928302fe205706dc998484322fb35a answers_sha256=87295399d3b3e67b3f4561fa0561ff2f4ac1651d1cd46aa712d469435b8a1480 unknown_commands=0
2026-12-03 12:05:11 UTC  DONE  all conditions hold
```
