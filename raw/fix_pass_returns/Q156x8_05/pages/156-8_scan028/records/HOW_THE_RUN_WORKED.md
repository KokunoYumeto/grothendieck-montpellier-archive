# How the run worked: Q156x8_05_156-8_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_05_156-8_028

Page: cote 156-8, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:07:44 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=24
2026-12-03 12:09:25 UTC  CROP  P02 P02_c01.jpg scan_box=563,385,931,470 size=700x162
2026-12-03 12:09:25 UTC  CROP  P03 P03_c01.jpg scan_box=1242,361,1609,450 size=700x170
2026-12-03 12:09:25 UTC  CROP  P04 P04_c01.jpg scan_box=1204,440,1550,526 size=700x174
2026-12-03 12:09:26 UTC  CROP  P05 P05_c01.jpg scan_box=680,536,777,597 size=700x440
2026-12-03 12:09:26 UTC  CROP  P06 P06_c01.jpg scan_box=677,614,1189,703 size=700x122
2026-12-03 12:09:26 UTC  CROP  P06 P06_c02.jpg scan_box=656,785,836,891 size=700x412
2026-12-03 12:09:26 UTC  CROP  P06 P06_c03.jpg scan_box=419,881,796,952 size=700x132
2026-12-03 12:09:26 UTC  CROP  P06 P06_c04.jpg scan_box=430,945,946,1033 size=700x119
2026-12-03 12:09:26 UTC  CROP  P07 P07_c01.jpg scan_box=926,1000,1176,1119 size=700x333
2026-12-03 12:09:26 UTC  CROP  P09 P09_c01.jpg scan_box=1349,1112,1621,1183 size=700x183
2026-12-03 12:09:27 UTC  CROP  P11 P11_c01.jpg scan_box=1402,1182,1588,1249 size=700x252
2026-12-03 12:09:27 UTC  CROP  P12 P12_c01.jpg scan_box=279,1301,594,1391 size=700x200
2026-12-03 12:09:27 UTC  CROP  P13 P13_c01.jpg scan_box=317,1353,849,1470 size=700x154
2026-12-03 12:09:27 UTC  CROP  P14 P14_c01.jpg scan_box=268,1075,671,1172 size=700x168
2026-12-03 12:09:27 UTC  CROP  P15 P15_c01.jpg scan_box=496,1626,782,1732 size=700x259
2026-12-03 12:09:27 UTC  CROP  P16 P16_c01.jpg scan_box=1128,1679,1222,1742 size=700x469
2026-12-03 12:09:27 UTC  CROP  P17 P17_c01.jpg scan_box=1342,1671,1411,1722 size=700x517
2026-12-03 12:09:28 UTC  CROP  P18 P18_c01.jpg scan_box=854,1920,1165,1999 size=700x178
2026-12-03 12:09:28 UTC  CROP  P20 P20_c01.jpg scan_box=1364,1895,1452,1990 size=648x700
2026-12-03 12:09:28 UTC  CROP  P21 P21_c01.jpg scan_box=913,2046,1277,2127 size=700x156
2026-12-03 12:09:28 UTC  CROP  P22 P22_c01.jpg scan_box=277,2104,560,2210 size=700x262
2026-12-03 12:09:28 UTC  CROP  P23 P23_c01.jpg scan_box=619,2173,1347,2268 size=700x91
2026-12-03 12:09:28 UTC  CROP  P24 P24_c01.jpg scan_box=854,2233,968,2316 size=700x510
2026-12-03 12:09:28 UTC  CROP  P25 P25_c01.jpg scan_box=0,1320,619,1955 size=682x700 on=page.jpg
2026-12-03 12:10:33 UTC  CROP  P14 P14_c02.jpg scan_box=285,1562,627,1631 size=700x141 on=G05
2026-12-03 12:10:33 UTC  CROP  P25 P25_c02.jpg scan_box=31,1512,396,1947 size=587x700 on=page.jpg
2026-12-03 12:11:38 UTC  CROP  P25 P25_c03.jpg scan_box=267,1300,663,1636 size=700x594 on=page.jpg
2026-12-03 12:12:43 UTC  READINGS  places=23 letters=44 seen_sha256=ede17e3814032b81501278d71e768be3fb2b2ddb38d0235a063545ead64089f8
2026-12-03 12:15:28 UTC  APPLY  places=23 changed=11 page_sha256=abb80b53d8845b8114985c025aba530b66490b07500a52c86bc819c5481c9261 answers_sha256=8a4c02916f96a6ecb406061cbabc58d66a0f2c55ab3854953008b69854e5af31 unknown_commands=0
2026-12-03 12:15:28 UTC  DONE  all conditions hold
```
