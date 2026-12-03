# How the run worked: Q156x2_02_156-2_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_02_156-2_010

Page: cote 156-2, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 14:47:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:39:26 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=22
2026-12-03 14:40:42 UTC  CROP  P01 P01_c01.jpg scan_box=1115,55,1400,195 size=700x344
2026-12-03 14:40:42 UTC  CROP  P02 P02_c01.jpg scan_box=418,252,770,316 size=700x127
2026-12-03 14:40:42 UTC  CROP  P03 P03_c01.jpg scan_box=761,181,842,335 size=368x700
2026-12-03 14:40:43 UTC  CROP  P04 P04_c01.jpg scan_box=1441,340,1636,472 size=700x474
2026-12-03 14:40:43 UTC  CROP  P05 P05_c01.jpg scan_box=628,519,1373,659 size=700x132
2026-12-03 14:40:44 UTC  CROP  P06 P06_c01.jpg scan_box=678,774,842,845 size=700x303
2026-12-03 14:40:44 UTC  CROP  P07 P07_c01.jpg scan_box=1236,760,1435,826 size=700x232
2026-12-03 14:40:44 UTC  CROP  P09 P09_c01.jpg scan_box=784,1103,938,1231 size=700x582
2026-12-03 14:40:45 UTC  CROP  P11 P11_c01.jpg scan_box=1410,1111,1633,1173 size=700x195
2026-12-03 14:40:45 UTC  CROP  P14 P14_c01.jpg scan_box=4,1253,383,1383 size=700x240
2026-12-03 14:40:46 UTC  CROP  P15 P15_c01.jpg scan_box=1143,1354,1558,1469 size=700x194
2026-12-03 14:40:46 UTC  CROP  P16 P16_c01.jpg scan_box=729,1494,1071,1623 size=700x264
2026-12-03 14:40:46 UTC  CROP  P17 P17_c01.jpg scan_box=478,1790,611,1978 size=495x700
2026-12-03 14:40:47 UTC  CROP  P18 P18_c01.jpg scan_box=1350,1786,1633,1931 size=700x359
2026-12-03 14:40:47 UTC  CROP  P19 P19_c01.jpg scan_box=534,1957,800,2059 size=700x268 on=G05
2026-12-03 14:40:48 UTC  CROP  P22 P22_c01.jpg scan_box=484,2228,1070,2294 size=700x79
2026-12-03 14:41:31 UTC  CROP  P14 P14_c02.jpg scan_box=205,1266,1186,1376 size=700x78
2026-12-03 14:41:31 UTC  CROP  P23 P23_c01.jpg scan_box=14,60,196,312 size=506x700
2026-12-03 14:41:32 UTC  CROP  P24 P24_c01.jpg scan_box=12,1262,376,1541 size=700x537 on=G03
2026-12-03 14:41:32 UTC  CROP  P05 P05_c02.jpg scan_box=716,524,844,592 size=700x372
2026-12-03 14:42:01 UTC  CROP  P23 P23_c02.jpg scan_box=7,7,402,597 size=469x700 on=page.jpg
2026-12-03 14:43:11 UTC  READINGS  places=20 letters=39 seen_sha256=c2aadb62a4ab5ae373ae440bed9e8f4695710710e66988b4da859a7d6ed6343c
2026-12-03 14:45:36 UTC  CROP  P12 P12_c01.jpg scan_box=417,1242,1003,1331 size=700x106
2026-12-03 14:45:37 UTC  CROP  X01 X01_c01.jpg scan_box=743,178,867,334 size=556x700 on=G01
2026-12-03 14:45:37 UTC  CROP  X02 X02_c01.jpg scan_box=1541,1103,1632,1172 size=700x531 on=G03
2026-12-03 14:47:01 UTC  APPLY  places=20 changed=12 page_sha256=85539e01082e539f69ac81ece63609b4bbce8d79b0a310a2d9904d71027c42e7 answers_sha256=b9ae9961dbada20fe5b52e9dd7fc0d1932371ea77a540423fdb809c6005176f8 unknown_commands=0
2026-12-03 14:47:01 UTC  DONE  all conditions hold
```
