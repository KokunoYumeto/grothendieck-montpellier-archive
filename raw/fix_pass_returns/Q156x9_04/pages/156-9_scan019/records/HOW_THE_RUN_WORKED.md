# How the run worked: Q156x9_04_156-9_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_04_156-9_019

Page: cote 156-9, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 12:39:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:10:52 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=25
2026-12-03 12:12:00 UTC  CROP  P01 P01_c01.jpg scan_box=248,212,512,289 size=700x204
2026-12-03 12:12:00 UTC  CROP  P02 P02_c01.jpg scan_box=549,220,667,285 size=700x386
2026-12-03 12:12:00 UTC  CROP  P04 P04_c01.jpg scan_box=1251,276,1581,365 size=700x189
2026-12-03 12:12:00 UTC  CROP  P04 P04_c02.jpg scan_box=259,377,697,466 size=700x142
2026-12-03 12:12:01 UTC  CROP  P05 P05_c01.jpg scan_box=1055,358,1339,435 size=700x190
2026-12-03 12:12:01 UTC  CROP  P06 P06_c01.jpg scan_box=1383,361,1613,432 size=700x216
2026-12-03 12:12:01 UTC  CROP  P06 P06_c02.jpg scan_box=285,464,960,543 size=700x82
2026-12-03 12:12:01 UTC  CROP  P07 P07_c01.jpg scan_box=722,510,1331,606 size=700x110
2026-12-03 12:12:01 UTC  CROP  P08 P08_c01.jpg scan_box=283,609,402,664 size=700x324
2026-12-03 12:12:01 UTC  CROP  P09 P09_c01.jpg scan_box=1081,598,1293,759 size=700x532
2026-12-03 12:12:01 UTC  CROP  P10 P10_c01.jpg scan_box=728,695,1334,826 size=700x151
2026-12-03 12:12:02 UTC  CROP  P11 P11_c01.jpg scan_box=315,921,842,1051 size=700x173
2026-12-03 12:12:02 UTC  CROP  P12 P12_c01.jpg scan_box=341,1062,824,1159 size=700x141
2026-12-03 12:12:02 UTC  CROP  P12 P12_c02.jpg scan_box=850,1048,1462,1131 size=700x95
2026-12-03 12:12:02 UTC  CROP  P12 P12_c03.jpg scan_box=451,1134,1054,1247 size=700x131
2026-12-03 12:12:02 UTC  CROP  P12 P12_c04.jpg scan_box=320,1215,623,1312 size=700x224
2026-12-03 12:12:02 UTC  CROP  P13 P13_c01.jpg scan_box=871,1404,1319,1492 size=700x138
2026-12-03 12:12:03 UTC  CROP  P16 P16_c01.jpg scan_box=325,1574,1123,1680 size=700x93
2026-12-03 12:12:03 UTC  CROP  P17 P17_c01.jpg scan_box=312,1769,543,1854 size=700x258
2026-12-03 12:12:03 UTC  CROP  P18 P18_c01.jpg scan_box=897,1745,1160,1812 size=700x178
2026-12-03 12:12:03 UTC  CROP  P19 P19_c01.jpg scan_box=1158,1741,1410,1809 size=700x189
2026-12-03 12:12:03 UTC  CROP  P20 P20_c01.jpg scan_box=1425,1758,1552,1825 size=700x369
2026-12-03 12:12:03 UTC  CROP  P21 P21_c01.jpg scan_box=305,1862,461,1922 size=700x269
2026-12-03 12:12:03 UTC  CROP  P23 P23_c01.jpg scan_box=1237,1816,1611,1883 size=700x125
2026-12-03 12:12:04 UTC  CROP  P24 P24_c01.jpg scan_box=1128,1949,1596,2042 size=700x139
2026-12-03 12:12:04 UTC  CROP  P25 P25_c01.jpg scan_box=1016,2106,1623,2199 size=700x107
2026-12-03 12:13:38 UTC  CROP  P12 P12_c05.jpg scan_box=855,1210,1247,1285 size=700x134
2026-12-03 12:13:39 UTC  CROP  P16 P16_c02.jpg scan_box=694,1599,1114,1664 size=700x108
2026-12-03 12:14:27 UTC  READINGS  places=22 letters=44 seen_sha256=96b946a56f8a9daf9db53ecc879510393b6fb46d075b4cd84a9f5c326821a549
2026-12-03 12:16:24 UTC  CROP  P12 P12_c06.jpg scan_box=621,1142,750,1187 size=700x244
2026-12-03 12:16:24 UTC  CROP  X01 X01_c01.jpg scan_box=484,362,983,433 size=700x100 on=G01
2026-12-03 12:18:42 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:18:52 UTC  APPLY  places=22 changed=12 page_sha256=4ca7560732734f6a8ad825c8fe023187267507ee085cd1d83655b21c11126218 answers_sha256=7d7d2a254b8b9d98d9bb87054bbc012f20e1d610df5fc633c8a92e84d2664e62 unknown_commands=0
2026-12-03 12:18:52 UTC  DONE  all conditions hold
2026-12-03 12:39:00 UTC  DONE  all conditions hold
```
