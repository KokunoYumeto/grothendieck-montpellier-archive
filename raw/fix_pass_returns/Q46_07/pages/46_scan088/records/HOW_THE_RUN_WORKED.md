# How the run worked: Q46_07_46_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_07_46_088

Page: cote 46, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 14:51:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:26:01 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-03 14:27:18 UTC  CROP  P01 P01_c01.jpg scan_box=1485,70,1624,119 size=700x247
2026-12-03 14:27:18 UTC  CROP  P02 P02_c01.jpg scan_box=687,283,1175,349 size=700x95 on=G02
2026-12-03 14:27:18 UTC  CROP  P03 P03_c01.jpg scan_box=950,335,1084,405 size=700x366
2026-12-03 14:27:19 UTC  CROP  P03 P03_c02.jpg scan_box=951,428,1121,503 size=700x309
2026-12-03 14:27:19 UTC  CROP  P04 P04_c01.jpg scan_box=557,680,806,764 size=700x236
2026-12-03 14:27:19 UTC  CROP  P04 P04_c02.jpg scan_box=818,663,1423,752 size=700x103
2026-12-03 14:27:19 UTC  CROP  P05 P05_c01.jpg scan_box=328,1274,638,1358 size=700x190
2026-12-03 14:27:19 UTC  CROP  P06 P06_c01.jpg scan_box=655,1276,1113,1358 size=700x125
2026-12-03 14:27:19 UTC  CROP  P07 P07_c01.jpg scan_box=619,1424,1004,1510 size=700x156
2026-12-03 14:27:20 UTC  CROP  P08 P08_c01.jpg scan_box=736,1492,928,1563 size=700x259
2026-12-03 14:27:20 UTC  CROP  P09 P09_c01.jpg scan_box=719,1688,939,1784 size=700x305
2026-12-03 14:27:20 UTC  CROP  P09 P09_c02.jpg scan_box=1021,1655,1272,1734 size=700x220
2026-12-03 14:27:20 UTC  CROP  P10 P10_c01.jpg scan_box=412,1810,699,1872 size=700x151
2026-12-03 14:27:20 UTC  CROP  P11 P11_c01.jpg scan_box=1158,1727,1571,1829 size=700x173
2026-12-03 14:27:20 UTC  CROP  P13 P13_c01.jpg scan_box=981,1840,1163,1941 size=700x388
2026-12-03 14:27:21 UTC  CROP  P14 P14_c01.jpg scan_box=1400,1829,1536,1904 size=700x386
2026-12-03 14:27:21 UTC  CROP  P15 P15_c01.jpg scan_box=697,1941,1028,2020 size=700x167
2026-12-03 14:27:21 UTC  CROP  P16 P16_c01.jpg scan_box=1180,1918,1356,1988 size=700x278
2026-12-03 14:27:21 UTC  CROP  P18 P18_c01.jpg scan_box=842,2125,1184,2210 size=700x174
2026-12-03 14:27:21 UTC  CROP  P18 P18_c02.jpg scan_box=1268,2126,1588,2214 size=700x192
2026-12-03 14:28:36 UTC  READINGS  places=16 letters=30 seen_sha256=3c4676f34c5fd60d67f87c5c86cbb9dc7a2963cca270059bc787c0d65639fbd5
2026-12-03 14:29:57 UTC  CROP  P04 P04_c03.jpg scan_box=368,1075,1032,1163 size=700x93
2026-12-03 14:29:57 UTC  CROP  P18 P18_c03.jpg scan_box=1020,2138,1093,2189 size=700x489
2026-12-03 14:31:37 UTC  APPLY  places=16 changed=8 page_sha256=d448cbdf93353235aa5609d9f623618df7d8cda69b7a84bf56788d113d19c59e answers_sha256=77f929447edf1c832db36aa6504c1ebff3e9950e0b33dc90bb9f276a10c0ee7f unknown_commands=0
2026-12-03 14:31:37 UTC  DONE  all conditions hold
2026-12-03 14:51:03 UTC  DONE  all conditions hold
```
