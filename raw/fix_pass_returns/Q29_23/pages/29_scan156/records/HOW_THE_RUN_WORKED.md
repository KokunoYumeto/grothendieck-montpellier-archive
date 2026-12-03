# How the run worked: Q29_23_29_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_23_29_156

Page: cote 29, scan 156. Written by tools/done.py from out/progress.log, 2026-12-03 08:50:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 20 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:44:35 UTC  PLACES  places=25 pictures=5 his=1 placed_by_map=31
2026-12-03 08:45:25 UTC  CROP  P05 P05_c01.jpg scan_box=301,151,437,225 size=700x381
2026-12-03 08:45:25 UTC  CROP  P06 P06_c01.jpg scan_box=1296,137,1455,214 size=700x339
2026-12-03 08:45:25 UTC  CROP  P07 P07_c01.jpg scan_box=312,258,528,321 size=700x204
2026-12-03 08:45:25 UTC  CROP  P10 P10_c01.jpg scan_box=713,345,1027,428 size=700x185
2026-12-03 08:45:26 UTC  CROP  P11 P11_c01.jpg scan_box=1287,335,1579,423 size=700x211
2026-12-03 08:45:26 UTC  CROP  P12 P12_c01.jpg scan_box=1417,657,1671,726 size=700x190
2026-12-03 08:45:26 UTC  CROP  P13 P13_c01.jpg scan_box=359,726,463,819 size=700x626
2026-12-03 08:45:26 UTC  CROP  P14 P14_c01.jpg scan_box=693,814,1066,900 size=700x161
2026-12-03 08:45:26 UTC  CROP  P15 P15_c01.jpg scan_box=1394,818,1657,906 size=700x234
2026-12-03 08:45:26 UTC  CROP  P17 P17_c01.jpg scan_box=1108,996,1444,1090 size=700x196
2026-12-03 08:45:27 UTC  CROP  P18 P18_c01.jpg scan_box=359,1122,671,1214 size=700x206
2026-12-03 08:45:27 UTC  CROP  P19 P19_c01.jpg scan_box=1171,1120,1645,1208 size=700x130
2026-12-03 08:45:27 UTC  CROP  P20 P20_c01.jpg scan_box=1026,1210,1193,1297 size=700x365
2026-12-03 08:45:27 UTC  CROP  P24 P24_c01.jpg scan_box=1094,1400,1218,1469 size=700x390
2026-12-03 08:45:27 UTC  CROP  P25 P25_c01.jpg scan_box=383,1525,601,1614 size=700x286
2026-12-03 08:45:27 UTC  CROP  P26 P26_c01.jpg scan_box=1077,1485,1472,1561 size=700x135
2026-12-03 08:45:27 UTC  CROP  P29 P29_c01.jpg scan_box=860,1523,1305,1635 size=700x176 on=page.jpg
2026-12-03 08:45:28 UTC  CROP  P29 P29_c02.jpg scan_box=1273,1515,1749,1635 size=700x176 on=page.jpg
2026-12-03 08:45:28 UTC  CROP  P30 P30_c01.jpg scan_box=567,1800,706,1890 size=700x453
2026-12-03 08:45:28 UTC  CROP  P31 P31_c01.jpg scan_box=969,1793,1038,1883 size=537x700
2026-12-03 08:45:28 UTC  CROP  P32 P32_c01.jpg scan_box=31,392,333,754 size=584x700 on=page.jpg
2026-12-03 08:45:28 UTC  CROP  P33 P33_c01.jpg scan_box=31,399,309,665 size=700x670
2026-12-03 08:46:22 UTC  CROP  P17 P17_c02.jpg scan_box=356,523,956,615 size=700x107 on=page.jpg
2026-12-03 08:46:23 UTC  CROP  P32 P32_c02.jpg scan_box=380,2003,1368,2107 size=700x74 on=page.jpg
2026-12-03 08:47:01 UTC  READINGS  places=25 letters=49 seen_sha256=c605b122b918150570f5c4ed3f11f89f59c605d7f613093d5b73a05ba483d0e2
2026-12-03 08:48:56 UTC  CROP  P32 P32_c03.jpg scan_box=860,1535,1214,1674 size=700x275 on=page.jpg
2026-12-03 08:48:56 UTC  CROP  X01 X01_c01.jpg scan_box=495,1541,604,1598 size=700x366 on=G03
2026-12-03 08:48:56 UTC  CROP  X02 X02_c01.jpg scan_box=613,1726,711,1781 size=700x393 on=G04
2026-12-03 08:48:57 UTC  CROP  X03 X03_c01.jpg scan_box=836,1403,945,1497 size=700x604 on=G04
2026-12-03 08:50:17 UTC  APPLY  places=25 changed=4 page_sha256=8b33e1744074f98e417c87a3f0b166b5094d5f87ba73dade7c479c13fcd23fdb answers_sha256=859456152ca1b1e73f36526c8d2529296f07548d553e08ace2fd124d07261a02 unknown_commands=0
2026-12-03 08:50:17 UTC  DONE  all conditions hold
```
