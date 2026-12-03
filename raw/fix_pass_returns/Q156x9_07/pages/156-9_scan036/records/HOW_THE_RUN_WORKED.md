# How the run worked: Q156x9_07_156-9_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_07_156-9_036

Page: cote 156-9, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 12:50:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:40:24 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=24
2026-12-03 12:41:25 UTC  CROP  P02 P02_c01.jpg scan_box=1067,177,1319,262 size=700x236
2026-12-03 12:41:25 UTC  CROP  P03 P03_c01.jpg scan_box=318,299,450,358 size=700x313
2026-12-03 12:41:25 UTC  CROP  P04 P04_c01.jpg scan_box=994,234,1228,359 size=700x374
2026-12-03 12:41:25 UTC  CROP  P06 P06_c01.jpg scan_box=312,358,379,443 size=552x700
2026-12-03 12:41:25 UTC  CROP  P07 P07_c01.jpg scan_box=507,360,567,445 size=494x700
2026-12-03 12:41:25 UTC  CROP  P09 P09_c01.jpg scan_box=842,455,1007,520 size=700x276
2026-12-03 12:41:25 UTC  CROP  P11 P11_c01.jpg scan_box=599,718,882,806 size=700x218
2026-12-03 12:41:26 UTC  CROP  P13 P13_c01.jpg scan_box=308,855,588,934 size=700x198
2026-12-03 12:41:26 UTC  CROP  P14 P14_c01.jpg scan_box=837,808,1120,909 size=700x250
2026-12-03 12:41:26 UTC  CROP  P15 P15_c01.jpg scan_box=1479,886,1583,955 size=700x464
2026-12-03 12:41:26 UTC  CROP  P16 P16_c01.jpg scan_box=1191,969,1555,1078 size=700x210
2026-12-03 12:41:26 UTC  CROP  P17 P17_c01.jpg scan_box=310,1135,565,1267 size=700x362
2026-12-03 12:41:26 UTC  CROP  P21 P21_c01.jpg scan_box=965,1487,1088,1556 size=700x393
2026-12-03 12:41:27 UTC  CROP  P22 P22_c01.jpg scan_box=295,1581,907,1686 size=700x120
2026-12-03 12:41:27 UTC  CROP  P24 P24_c01.jpg scan_box=836,2237,1136,2321 size=700x196
2026-12-03 12:41:27 UTC  CROP  P20 P20_c01.jpg scan_box=1103,1184,1182,1273 size=621x700
2026-12-03 12:41:27 UTC  CROP  P05 P05_c01.jpg scan_box=1475,252,1613,322 size=700x355
2026-12-03 12:41:27 UTC  CROP  P16 P16_c02.jpg scan_box=436,991,1064,1116 size=700x139
2026-12-03 12:43:26 UTC  READINGS  places=15 letters=28 seen_sha256=d449c363a477ad0a74c0ca62460c37bbe5411af36cb2a146d8b7ef8b05d54adc
2026-12-03 12:44:17 UTC  CROP  X01 X01_c01.jpg scan_box=1294,342,1494,434 size=700x322 on=G01
2026-12-03 12:50:04 UTC  APPLY  places=15 changed=8 page_sha256=19cbe9bc9f2878b792870f2d7f2d343bb7eddd8fb1cbc9b71b34d40978483885 answers_sha256=04f629a7dd59b440e209b0ca85e9fbc7546b58c915d3b79e10586db27c169f45 unknown_commands=0
2026-12-03 12:50:04 UTC  DONE  all conditions hold
2026-12-03 12:50:26 UTC  DONE  all conditions hold
```
