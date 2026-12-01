# How the run worked: FIXA67_83_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA67_83_103

Page: cote 83, scan 103. Written by tools/done.py from out/progress.log, 2026-12-01 15:29:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:35 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=13
2026-12-01 15:10:51 UTC  CROP  P01 P01_c01.jpg scan_box=391,67,480,174 size=582x700
2026-12-01 15:10:51 UTC  CROP  P02 P02_c01.jpg scan_box=610,223,778,312 size=700x371
2026-12-01 15:10:51 UTC  CROP  P06 P06_c01.jpg scan_box=236,957,408,1048 size=700x370
2026-12-01 15:10:51 UTC  CROP  P07 P07_c01.jpg scan_box=642,1026,824,1123 size=700x373
2026-12-01 15:10:51 UTC  CROP  P07 P07_c02.jpg scan_box=869,1021,1052,1127 size=700x405
2026-12-01 15:10:51 UTC  CROP  P08 P08_c01.jpg scan_box=662,1132,1119,1256 size=700x190
2026-12-01 15:10:51 UTC  CROP  P08 P08_c02.jpg scan_box=1033,1110,1580,1262 size=700x195
2026-12-01 15:10:51 UTC  CROP  P09 P09_c01.jpg scan_box=239,1558,368,1617 size=700x320 on=G03
2026-12-01 15:10:51 UTC  CROP  P10 P10_c01.jpg scan_box=695,1510,854,1618 size=700x475
2026-12-01 15:10:51 UTC  CROP  P11 P11_c01.jpg scan_box=427,1630,776,1728 size=700x197
2026-12-01 15:10:51 UTC  CROP  P12 P12_c01.jpg scan_box=1182,1600,1428,1729 size=700x367
2026-12-01 15:10:51 UTC  CROP  P13 P13_c01.jpg scan_box=427,1746,518,1862 size=549x700
2026-12-01 15:10:51 UTC  CROP  P14 P14_c01.jpg scan_box=533,1741,815,1856 size=700x285
2026-12-01 15:10:51 UTC  CROP  P15 P15_c01.jpg scan_box=803,1846,1070,1961 size=700x301
2026-12-01 15:10:52 UTC  CROP  P16 P16_c01.jpg scan_box=875,1960,963,2079 size=518x700
2026-12-01 15:11:14 UTC  READINGS  places=13 letters=25 seen_sha256=0a17f0edb0a2b1dfdfefec8b5428ebdd23365781cb1cf20db7d9ad84007c8e5e
2026-12-01 15:12:06 UTC  APPLY  places=13 changed=6 page_sha256=16346ed0d8be3ed2b5a508bcc24f425e1aeeb5bda6007294a52643e069a7cc53 answers_sha256=63b34b191c42b6e3fbbc8c06a789188dd834405bdd69cb07d3792b1173422ef3 unknown_commands=0
2026-12-01 15:12:07 UTC  DONE  all conditions hold
2026-12-01 15:29:56 UTC  DONE  all conditions hold
```
