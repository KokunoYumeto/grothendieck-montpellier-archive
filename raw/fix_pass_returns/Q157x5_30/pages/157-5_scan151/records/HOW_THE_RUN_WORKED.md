# How the run worked: Q157x5_30_157-5_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_30_157-5_151

Page: cote 157-5, scan 151. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:35 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=25
2026-12-03 15:34:11 UTC  CROP  P02 P02_c01.jpg scan_box=1312,79,1395,166 size=668x700
2026-12-03 15:34:11 UTC  CROP  P03 P03_c01.jpg scan_box=219,178,292,267 size=574x700
2026-12-03 15:34:11 UTC  CROP  P07 P07_c01.jpg scan_box=500,269,619,333 size=700x376
2026-12-03 15:34:11 UTC  CROP  P09 P09_c01.jpg scan_box=240,380,521,465 size=700x212
2026-12-03 15:34:12 UTC  CROP  P09 P09_c02.jpg scan_box=915,359,1069,535 size=612x700
2026-12-03 15:34:12 UTC  CROP  P10 P10_c01.jpg scan_box=423,729,818,851 size=700x216 on=G02
2026-12-03 15:34:12 UTC  CROP  P11 P11_c01.jpg scan_box=905,732,1063,823 size=700x403
2026-12-03 15:34:13 UTC  CROP  P13 P13_c01.jpg scan_box=1068,892,1668,1015 size=700x144
2026-12-03 15:34:13 UTC  CROP  P15 P15_c01.jpg scan_box=610,984,1502,1134 size=700x118
2026-12-03 15:34:13 UTC  CROP  P16 P16_c01.jpg scan_box=1238,1264,1331,1367 size=632x700
2026-12-03 15:34:13 UTC  CROP  P17 P17_c01.jpg scan_box=564,1421,655,1532 size=574x700
2026-12-03 15:34:14 UTC  CROP  P20 P20_c01.jpg scan_box=573,1737,921,1914 size=700x356
2026-12-03 15:34:14 UTC  CROP  P20 P20_c02.jpg scan_box=1237,1718,1485,1855 size=700x387
2026-12-03 15:34:14 UTC  CROP  P22 P22_c01.jpg scan_box=581,1890,873,1995 size=700x252
2026-12-03 15:34:15 UTC  CROP  P23 P23_c01.jpg scan_box=258,2005,395,2084 size=700x404 on=G05
2026-12-03 15:34:15 UTC  CROP  P24 P24_c01.jpg scan_box=1323,1924,1416,2018 size=693x700
2026-12-03 15:34:15 UTC  CROP  P25 P25_c01.jpg scan_box=629,2037,747,2151 size=700x676
2026-12-03 15:34:16 UTC  CROP  P25 P25_c02.jpg scan_box=938,2240,1534,2344 size=700x122
2026-12-03 15:35:30 UTC  CROP  P15 P15_c02.jpg scan_box=1305,973,1674,1076 size=700x195
2026-12-03 15:35:30 UTC  CROP  P24 P24_c02.jpg scan_box=1328,1925,1420,2049 size=519x700
2026-12-03 15:36:32 UTC  READINGS  places=15 letters=15 seen_sha256=700e5849faf784f6d9bc180ee798857b00cf1272a78457d340e10da555689547
2026-12-03 15:39:49 UTC  APPLY  places=15 changed=15 page_sha256=d6136c8cc9410c10106374e807551c5111ec11ec3180c609698461882d61f38b answers_sha256=edc75bf43994b0390ad4fe2d945aa838a88bbc0a47d0da628ea7c06572020c6c unknown_commands=0
2026-12-03 15:39:49 UTC  DONE  all conditions hold
```
