# How the run worked: Q51_02_51_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_02_51_010

Page: cote 51, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:07 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=27
2026-12-02 09:17:04 UTC  CROP  P01 P01_c01.jpg scan_box=1406,87,1468,142 size=700x621
2026-12-02 09:17:04 UTC  CROP  P02 P02_c01.jpg scan_box=251,147,653,289 size=700x247
2026-12-02 09:17:04 UTC  CROP  P04 P04_c01.jpg scan_box=307,425,366,485 size=688x700
2026-12-02 09:17:04 UTC  CROP  P05 P05_c01.jpg scan_box=412,411,928,510 size=700x134
2026-12-02 09:17:05 UTC  CROP  P06 P06_c01.jpg scan_box=1014,414,1108,484 size=700x521
2026-12-02 09:17:05 UTC  CROP  P08 P08_c01.jpg scan_box=1488,454,1587,495 size=700x290
2026-12-02 09:17:05 UTC  CROP  P09 P09_c01.jpg scan_box=570,546,684,590 size=700x270
2026-12-02 09:17:05 UTC  CROP  P12 P12_c01.jpg scan_box=690,864,891,937 size=700x254
2026-12-02 09:17:05 UTC  CROP  P14 P14_c01.jpg scan_box=1070,829,1523,950 size=700x187
2026-12-02 09:17:05 UTC  CROP  P15 P15_c01.jpg scan_box=765,927,1006,1053 size=700x366
2026-12-02 09:17:06 UTC  CROP  P17 P17_c01.jpg scan_box=780,1104,869,1170 size=700x519
2026-12-02 09:17:06 UTC  CROP  P18 P18_c01.jpg scan_box=1040,1110,1113,1162 size=700x499
2026-12-02 09:17:06 UTC  CROP  P20 P20_c01.jpg scan_box=617,1191,706,1246 size=700x433
2026-12-02 09:17:06 UTC  CROP  P21 P21_c01.jpg scan_box=410,1242,572,1293 size=700x220
2026-12-02 09:17:06 UTC  CROP  P22 P22_c01.jpg scan_box=866,1242,1077,1302 size=700x199
2026-12-02 09:17:06 UTC  CROP  P23 P23_c01.jpg scan_box=399,1304,668,1384 size=700x208
2026-12-02 09:17:07 UTC  CROP  P24 P24_c01.jpg scan_box=819,1521,1014,1581 size=700x215
2026-12-02 09:17:07 UTC  CROP  P25 P25_c01.jpg scan_box=686,1610,934,1665 size=700x155
2026-12-02 09:17:07 UTC  CROP  P26 P26_c01.jpg scan_box=416,1700,1030,1753 size=700x60
2026-12-02 09:17:07 UTC  CROP  P27 P27_c01.jpg scan_box=520,1860,757,1939 size=700x233
2026-12-02 09:17:58 UTC  CROP  P05 P05_c02.jpg scan_box=666,408,735,478 size=690x700
2026-12-02 09:17:59 UTC  CROP  P10 P10_c01.jpg scan_box=842,527,925,589 size=700x523 on=G02
2026-12-02 09:18:55 UTC  READINGS  places=21 letters=39 seen_sha256=4456802c0ee54291fce25ea46a06d58dc24c4b90c9dd79ff4b7a1e8bc1344e73
2026-12-02 09:21:36 UTC  APPLY  places=21 changed=3 page_sha256=79ed7d8d1a8fc87ea689e1c3631d096a15ce8c9ca8efdfcbd893b317a7312391 answers_sha256=776b6caf09c1fb1b27ad8b051618565cecb786b0a9b7a662475f923e53b4701c unknown_commands=0
2026-12-02 09:21:36 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```
