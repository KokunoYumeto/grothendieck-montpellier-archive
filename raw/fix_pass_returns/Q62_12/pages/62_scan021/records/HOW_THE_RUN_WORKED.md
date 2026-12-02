# How the run worked: Q62_12_62_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_12_62_021

Page: cote 62, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:39:15 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=17
2026-12-02 12:40:22 UTC  CROP  P02 P02_c01.jpg scan_box=683,123,899,298 size=700x567
2026-12-02 12:40:23 UTC  CROP  P02 P02_c02.jpg scan_box=1002,158,1156,262 size=700x473
2026-12-02 12:40:23 UTC  CROP  P06 P06_c01.jpg scan_box=881,728,1277,837 size=700x193
2026-12-02 12:40:24 UTC  CROP  P08 P08_c01.jpg scan_box=377,1006,683,1090 size=700x192
2026-12-02 12:40:25 UTC  CROP  P08 P08_c02.jpg scan_box=964,1093,1440,1180 size=700x128
2026-12-02 12:40:26 UTC  CROP  P09 P09_c01.jpg scan_box=711,1183,1062,1270 size=700x174
2026-12-02 12:40:26 UTC  CROP  P11 P11_c01.jpg scan_box=902,1349,1209,1432 size=700x189
2026-12-02 12:40:28 UTC  CROP  P12 P12_c01.jpg scan_box=1149,1428,1514,1524 size=700x184
2026-12-02 12:40:28 UTC  CROP  P13 P13_c01.jpg scan_box=463,1522,623,1628 size=700x464
2026-12-02 12:40:29 UTC  CROP  P14 P14_c01.jpg scan_box=1008,1578,1279,1676 size=700x253
2026-12-02 12:40:29 UTC  CROP  P15 P15_c01.jpg scan_box=1084,1715,1354,1803 size=700x228
2026-12-02 12:40:29 UTC  CROP  P16 P16_c01.jpg scan_box=1207,1782,1625,1890 size=700x181
2026-12-02 12:40:29 UTC  CROP  P17 P17_c01.jpg scan_box=1259,1891,1465,1993 size=700x347
2026-12-02 12:40:30 UTC  CROP  P18 P18_c01.jpg scan_box=1216,68,1662,344 size=700x433 on=G01
2026-12-02 12:40:30 UTC  CROP  P19 P19_c01.jpg scan_box=1385,746,1669,927 size=700x446 on=G02
2026-12-02 12:40:30 UTC  CROP  P20 P20_c01.jpg scan_box=1379,1538,1562,1616 size=700x298 on=G03
2026-12-02 12:41:42 UTC  READINGS  places=14 letters=27 seen_sha256=aef56b75bf06966087d55d993a05881687ed3d825fcfe02570f9f7a1eca3a81c
2026-12-02 12:43:40 UTC  CROP  P02 P02_c03.jpg scan_box=211,141,310,277 size=510x700
2026-12-02 12:43:41 UTC  CROP  P12 P12_c02.jpg scan_box=852,1434,1118,1518 size=700x221
2026-12-02 12:43:41 UTC  CROP  P19 P19_c02.jpg scan_box=1246,843,1562,929 size=700x191 on=G02
2026-12-02 12:45:16 UTC  APPLY  places=14 changed=7 page_sha256=b5d1f1cfa69c00af7697ba3e6329f3861f20dea45e2e622ad4498a12d8eb6d61 answers_sha256=e7268ef7b887f4c8d93ff7e6e692581a95a387de3bd450070f48218236597a36 unknown_commands=0
2026-12-02 12:45:16 UTC  DONE  all conditions hold
2026-12-02 13:01:53 UTC  DONE  all conditions hold
2026-12-02 13:03:44 UTC  DONE  all conditions hold
```
