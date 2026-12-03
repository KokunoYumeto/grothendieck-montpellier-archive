# How the run worked: Q57_07_57_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_07_57_056

Page: cote 57, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 14:31:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:22:39 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=31
2026-12-03 14:24:30 UTC  CROP  P04 P04_c01.jpg scan_box=921,201,1234,273 size=700x161
2026-12-03 14:24:30 UTC  CROP  P05 P05_c01.jpg scan_box=327,295,435,376 size=700x525
2026-12-03 14:24:31 UTC  CROP  P06 P06_c01.jpg scan_box=851,284,1013,386 size=700x441
2026-12-03 14:24:31 UTC  CROP  P07 P07_c01.jpg scan_box=505,476,1256,630 size=700x144
2026-12-03 14:24:31 UTC  CROP  P09 P09_c01.jpg scan_box=336,684,544,754 size=700x236
2026-12-03 14:24:31 UTC  CROP  P10 P10_c01.jpg scan_box=757,618,1005,743 size=700x353
2026-12-03 14:24:31 UTC  CROP  P11 P11_c01.jpg scan_box=587,735,870,826 size=700x225
2026-12-03 14:24:31 UTC  CROP  P12 P12_c01.jpg scan_box=919,741,1012,821 size=700x602
2026-12-03 14:24:31 UTC  CROP  P16 P16_c01.jpg scan_box=844,989,1216,1092 size=700x194
2026-12-03 14:24:32 UTC  CROP  P18 P18_c01.jpg scan_box=1446,1012,1554,1072 size=700x389
2026-12-03 14:24:32 UTC  CROP  P20 P20_c01.jpg scan_box=535,1292,784,1375 size=700x233
2026-12-03 14:24:32 UTC  CROP  P21 P21_c01.jpg scan_box=1016,1305,1123,1369 size=700x419
2026-12-03 14:24:32 UTC  CROP  P22 P22_c01.jpg scan_box=1221,1271,1305,1362 size=646x700
2026-12-03 14:24:32 UTC  CROP  P23 P23_c01.jpg scan_box=951,1458,1126,1534 size=700x304
2026-12-03 14:24:32 UTC  CROP  P24 P24_c01.jpg scan_box=410,1550,591,1647 size=700x375
2026-12-03 14:24:32 UTC  CROP  P26 P26_c01.jpg scan_box=433,1757,778,1834 size=700x156
2026-12-03 14:24:33 UTC  CROP  P27 P27_c01.jpg scan_box=1118,1696,1270,1804 size=700x497
2026-12-03 14:24:33 UTC  CROP  P28 P28_c01.jpg scan_box=774,1804,1317,1889 size=700x110
2026-12-03 14:24:33 UTC  CROP  P29 P29_c01.jpg scan_box=1156,1880,1567,1962 size=700x140
2026-12-03 14:24:33 UTC  CROP  P30 P30_c01.jpg scan_box=369,1964,706,2065 size=700x210
2026-12-03 14:24:33 UTC  CROP  P30 P30_c02.jpg scan_box=739,1956,1340,2052 size=700x112
2026-12-03 14:24:33 UTC  CROP  P31 P31_c01.jpg scan_box=1386,1952,1509,2028 size=700x433
2026-12-03 14:26:19 UTC  READINGS  places=22 letters=44 seen_sha256=89e5d4c1838650a5eeedd98ae942a7fc0101399511fc94916220dfe91608092b
2026-12-03 14:28:23 UTC  CROP  X01 X01_c01.jpg scan_box=1462,1531,1541,1591 size=700x532 on=G04
2026-12-03 14:28:24 UTC  CROP  P25 P25_c01.jpg scan_box=1112,1528,1215,1611 size=700x564
2026-12-03 14:28:24 UTC  CROP  X02 X02_c01.jpg scan_box=1280,825,1553,907 size=700x210 on=G02
2026-12-03 14:31:02 UTC  APPLY  places=22 changed=9 page_sha256=0c022885e2ac3bdef61f23021c9a25c15f7e547eb4095246b90d030755c7a37b answers_sha256=a3976a3b17704d7e88ac74a538a1ee006fe0d9b2cc3f95ec9a0378cce39661a1 unknown_commands=0
2026-12-03 14:31:02 UTC  DONE  all conditions hold
```
