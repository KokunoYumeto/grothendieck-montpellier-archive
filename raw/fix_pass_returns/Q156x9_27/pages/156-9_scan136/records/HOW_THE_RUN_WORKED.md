# How the run worked: Q156x9_27_156-9_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_27_156-9_136

Page: cote 156-9, scan 136. Written by tools/done.py from out/progress.log, 2026-12-03 14:59:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:09 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-03 14:54:36 UTC  CROP  P01 P01_c01.jpg scan_box=602,263,787,365 size=700x386
2026-12-03 14:54:36 UTC  CROP  P02 P02_c01.jpg scan_box=684,325,788,356 size=700x209
2026-12-03 14:54:36 UTC  CROP  P04 P04_c01.jpg scan_box=925,784,1087,880 size=700x415
2026-12-03 14:54:37 UTC  CROP  P06 P06_c01.jpg scan_box=881,1459,1014,1557 size=700x516
2026-12-03 14:54:37 UTC  CROP  P06 P06_c02.jpg scan_box=1043,1490,1141,1573 size=700x593
2026-12-03 14:54:37 UTC  CROP  P07 P07_c01.jpg scan_box=1229,1607,1521,1685 size=700x187
2026-12-03 14:54:37 UTC  CROP  P08 P08_c01.jpg scan_box=553,1733,1126,1813 size=700x98
2026-12-03 14:54:37 UTC  CROP  P10 P10_c01.jpg scan_box=544,1837,717,1926 size=700x360
2026-12-03 14:54:37 UTC  CROP  P12 P12_c01.jpg scan_box=1103,1920,1183,1999 size=700x691
2026-12-03 14:54:38 UTC  CROP  P14 P14_c01.jpg scan_box=1415,2122,1575,2221 size=700x433
2026-12-03 14:54:38 UTC  CROP  P15 P15_c01.jpg scan_box=1363,2212,1482,2288 size=700x447
2026-12-03 14:54:38 UTC  CROP  P16 P16_c01.jpg scan_box=371,2230,848,2344 size=700x167
2026-12-03 14:54:38 UTC  CROP  P17 P17_c01.jpg scan_box=23,1715,308,2011 size=674x700 on=page.jpg
2026-12-03 14:54:38 UTC  CROP  P18 P18_c01.jpg scan_box=11,2262,184,2350 size=700x356 on=page.jpg
2026-12-03 14:55:48 UTC  READINGS  places=15 letters=29 seen_sha256=13c60bfdea87ee999a507061f07a00217e5a5c3d5ce79ecdfe510ceff3194cd6
2026-12-03 14:57:17 UTC  CROP  P10 P10_c02.jpg scan_box=769,1813,1400,1908 size=700x105
2026-12-03 14:57:17 UTC  CROP  P14 P14_c02.jpg scan_box=474,2177,720,2271 size=700x267
2026-12-03 14:57:17 UTC  CROP  P15 P15_c02.jpg scan_box=1080,2214,1331,2300 size=700x240
2026-12-03 14:57:18 UTC  CROP  P12 P12_c02.jpg scan_box=1192,1914,1274,2007 size=617x700
2026-12-03 14:57:18 UTC  CROP  P03 P03_c01.jpg scan_box=315,147,807,255 size=700x154 on=page.jpg
2026-12-03 14:57:47 UTC  CROP  P10 P10_c03.jpg scan_box=302,1845,706,1996 size=700x262
2026-12-03 14:59:38 UTC  APPLY  places=15 changed=9 page_sha256=0e4ec76b7a319610b405a09c8a5d02bdf25278901c2d37a6188e65dfb474a205 answers_sha256=c287fd47ec35ebecac1770673eceb238bb5c5f13f4c913e07e3ea30411efafc5 unknown_commands=0
2026-12-03 14:59:45 UTC  DONE  all conditions hold
```
