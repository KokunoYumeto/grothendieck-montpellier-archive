# How the run worked: Q161x2_09_161-2_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_09_161-2_085

Page: cote 161-2, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 7 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:40 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=41
2026-12-02 08:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=351,174,568,259 size=700x274
2026-12-02 08:46:49 UTC  CROP  P04 P04_c01.jpg scan_box=681,313,786,384 size=700x473
2026-12-02 08:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=688,379,781,465 size=700x647
2026-12-02 08:46:50 UTC  CROP  P08 P08_c01.jpg scan_box=747,509,853,587 size=700x515
2026-12-02 08:46:50 UTC  CROP  P12 P12_c01.jpg scan_box=205,774,452,841 size=700x190
2026-12-02 08:46:50 UTC  CROP  P14 P14_c01.jpg scan_box=439,852,894,914 size=700x95
2026-12-02 08:46:50 UTC  CROP  P15 P15_c01.jpg scan_box=1295,850,1379,909 size=700x492
2026-12-02 08:46:50 UTC  CROP  P18 P18_c01.jpg scan_box=966,967,1367,1039 size=700x126
2026-12-02 08:46:50 UTC  CROP  P20 P20_c01.jpg scan_box=1179,1035,1708,1096 size=700x81
2026-12-02 08:46:51 UTC  CROP  P21 P21_c01.jpg scan_box=1368,1067,1593,1118 size=700x159
2026-12-02 08:46:51 UTC  CROP  P22 P22_c01.jpg scan_box=630,1116,707,1191 size=700x682
2026-12-02 08:46:51 UTC  CROP  P23 P23_c01.jpg scan_box=294,1321,612,1396 size=700x165
2026-12-02 08:46:51 UTC  CROP  P24 P24_c01.jpg scan_box=539,1403,758,1465 size=700x198
2026-12-02 08:46:51 UTC  CROP  P25 P25_c01.jpg scan_box=1107,1340,1657,1428 size=700x112
2026-12-02 08:46:52 UTC  CROP  P26 P26_c01.jpg scan_box=582,1467,821,1534 size=700x196
2026-12-02 08:46:52 UTC  CROP  P27 P27_c01.jpg scan_box=986,1452,1126,1540 size=700x440
2026-12-02 08:46:52 UTC  CROP  P29 P29_c01.jpg scan_box=437,1518,806,1564 size=700x87
2026-12-02 08:48:04 UTC  CROP  P31 P31_c01.jpg scan_box=1256,1532,1355,1608 size=700x537
2026-12-02 08:48:05 UTC  CROP  P32 P32_c01.jpg scan_box=1366,1534,1657,1613 size=700x190
2026-12-02 08:48:05 UTC  CROP  P33 P33_c01.jpg scan_box=420,1595,505,1656 size=700x502 on=G05
2026-12-02 08:48:05 UTC  CROP  P34 P34_c01.jpg scan_box=660,1592,914,1663 size=700x196
2026-12-02 08:48:05 UTC  CROP  P35 P35_c01.jpg scan_box=921,1595,1012,1662 size=700x515
2026-12-02 08:48:05 UTC  CROP  P36 P36_c01.jpg scan_box=1016,1590,1564,1654 size=700x82
2026-12-02 08:48:05 UTC  CROP  P37 P37_c01.jpg scan_box=796,1635,1523,1721 size=700x83
2026-12-02 08:48:06 UTC  CROP  P39 P39_c01.jpg scan_box=982,1764,1571,1839 size=700x89
2026-12-02 08:48:06 UTC  CROP  P41 P41_c01.jpg scan_box=972,1877,1371,1944 size=700x118
2026-12-02 08:48:06 UTC  CROP  P41 P41_c02.jpg scan_box=736,1999,1344,2155 size=700x180
2026-12-02 08:48:06 UTC  CROP  P42 P42_c01.jpg scan_box=11,793,185,1197 size=301x700 on=page.jpg
2026-12-02 08:48:06 UTC  CROP  P43 P43_c01.jpg scan_box=11,1407,253,1772 size=464x700 on=M01
2026-12-02 08:48:06 UTC  CROP  P43 P43_c02.jpg scan_box=6,1742,261,2091 size=511x700 on=M01
2026-12-02 08:48:07 UTC  CROP  P44 P44_c01.jpg scan_box=1509,1758,1718,2104 size=423x700 on=page.jpg
2026-12-02 08:48:49 UTC  CROP  P42 P42_c02.jpg scan_box=11,753,208,1201 size=308x700 on=page.jpg
2026-12-02 08:48:50 UTC  CROP  P43 P43_c03.jpg scan_box=15,1283,248,1543 size=627x700 on=page.jpg
2026-12-02 08:48:50 UTC  CROP  P44 P44_c02.jpg scan_box=1509,1735,1718,1967 size=631x700 on=page.jpg
2026-12-02 08:56:48 UTC  CROP  P35 P35_c02.jpg scan_box=921,1624,1031,1680 size=700x356
2026-12-02 08:58:18 UTC  READINGS  places=30 letters=60 seen_sha256=678e285fac9b014c347a307111dfa371d098be9a0747310b60560dbf54fd5c62
2026-12-02 09:00:48 UTC  CROP  P37 P37_c02.jpg scan_box=1205,1679,1486,1730 size=700x127
2026-12-02 09:02:50 UTC  APPLY  places=30 changed=11 page_sha256=e66aac56aac9eee5f789a9ecc0e08c8d0fd9b46c544ab62504fc3b22d4727853 answers_sha256=9b53361cb521fd84662627c61ac7aaaa3ea33d046de14d0a6e91904c7a42fa57 unknown_commands=0
2026-12-02 09:02:50 UTC  DONE  all conditions hold
2026-12-02 09:03:54 UTC  APPLY  places=30 changed=11 page_sha256=1c6f3abb5a44e22bad609f8b4f06d69eb3fe69543a50ae3e850807515b729113 answers_sha256=9b53361cb521fd84662627c61ac7aaaa3ea33d046de14d0a6e91904c7a42fa57 unknown_commands=0
2026-12-02 09:03:54 UTC  DONE  all conditions hold
2026-12-02 09:05:17 UTC  DONE  all conditions hold
```
