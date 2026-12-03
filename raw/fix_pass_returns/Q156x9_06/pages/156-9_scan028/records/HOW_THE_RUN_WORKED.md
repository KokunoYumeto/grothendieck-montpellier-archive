# How the run worked: Q156x9_06_156-9_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_06_156-9_028

Page: cote 156-9, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 14:57:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:51:53 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=35
2026-12-03 14:52:56 UTC  CROP  P01 P01_c01.jpg scan_box=1021,22,1188,119 size=700x407
2026-12-03 14:52:56 UTC  CROP  P03 P03_c01.jpg scan_box=552,120,745,194 size=700x268
2026-12-03 14:52:56 UTC  CROP  P04 P04_c01.jpg scan_box=739,133,860,223 size=700x521
2026-12-03 14:52:57 UTC  CROP  P05 P05_c01.jpg scan_box=1378,122,1623,197 size=700x214
2026-12-03 14:52:57 UTC  CROP  P06 P06_c01.jpg scan_box=645,218,785,285 size=700x335
2026-12-03 14:52:57 UTC  CROP  P07 P07_c01.jpg scan_box=960,168,1205,251 size=700x237
2026-12-03 14:52:57 UTC  CROP  P08 P08_c01.jpg scan_box=720,273,1273,387 size=700x144
2026-12-03 14:52:57 UTC  CROP  P09 P09_c01.jpg scan_box=268,394,409,492 size=700x487
2026-12-03 14:52:58 UTC  CROP  P10 P10_c01.jpg scan_box=576,398,665,481 size=700x653
2026-12-03 14:52:58 UTC  CROP  P11 P11_c01.jpg scan_box=770,406,850,475 size=700x604
2026-12-03 14:52:58 UTC  CROP  P12 P12_c01.jpg scan_box=1093,405,1217,473 size=700x384
2026-12-03 14:52:58 UTC  CROP  P13 P13_c01.jpg scan_box=1107,484,1531,557 size=700x121
2026-12-03 14:52:58 UTC  CROP  P14 P14_c01.jpg scan_box=566,566,1002,718 size=700x244
2026-12-03 14:52:58 UTC  CROP  P14 P14_c02.jpg scan_box=991,551,1640,702 size=700x163
2026-12-03 14:52:59 UTC  CROP  P17 P17_c01.jpg scan_box=1144,776,1255,838 size=700x391
2026-12-03 14:52:59 UTC  CROP  P18 P18_c01.jpg scan_box=711,1091,1040,1163 size=700x153
2026-12-03 14:52:59 UTC  CROP  P20 P20_c01.jpg scan_box=685,1327,999,1399 size=700x161
2026-12-03 14:52:59 UTC  CROP  P23 P23_c01.jpg scan_box=968,1427,1314,1514 size=700x176
2026-12-03 14:52:59 UTC  CROP  P24 P24_c01.jpg scan_box=1097,1423,1328,1510 size=700x264
2026-12-03 14:53:00 UTC  CROP  P27 P27_c01.jpg scan_box=728,1690,1032,1779 size=700x205
2026-12-03 14:53:00 UTC  CROP  P28 P28_c01.jpg scan_box=1155,1683,1386,1756 size=700x221
2026-12-03 14:53:00 UTC  CROP  P29 P29_c01.jpg scan_box=279,1760,567,1895 size=700x328
2026-12-03 14:53:00 UTC  CROP  P32 P32_c01.jpg scan_box=1353,1893,1525,1952 size=700x240
2026-12-03 14:53:00 UTC  CROP  P33 P33_c01.jpg scan_box=587,2064,837,2153 size=700x249
2026-12-03 14:53:01 UTC  CROP  P36 P36_c01.jpg scan_box=16,312,355,595 size=700x584 on=G01
2026-12-03 14:54:16 UTC  READINGS  places=25 letters=48 seen_sha256=97325ab3b2ece8849ca12c7bb5ead0da333331c28e136ca37687baad748a21f9
2026-12-03 14:57:56 UTC  APPLY  places=25 changed=14 page_sha256=7212b091a594e5c6d9c822ddc435518f1041273a85657a79eb304e0d299e9759 answers_sha256=dbca1832dfd24637c7c3bf38093d8deefcbba57b01333b15c9d83aeb420e64af unknown_commands=0
2026-12-03 14:57:57 UTC  DONE  all conditions hold
```
