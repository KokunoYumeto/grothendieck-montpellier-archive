# How the run worked: Q156x7_12_156-7_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_12_156-7_067

Page: cote 156-7, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 15:05:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: P20 (none (G03 x0.56)).

## The log

```
2026-12-03 14:58:49 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=23
2026-12-03 15:00:05 UTC  CROP  P01 P01_c01.jpg scan_box=1042,134,1106,216 size=546x700
2026-12-03 15:00:05 UTC  CROP  P02 P02_c01.jpg scan_box=469,253,628,358 size=700x462
2026-12-03 15:00:05 UTC  CROP  P02 P02_c02.jpg scan_box=904,245,1062,342 size=700x430
2026-12-03 15:00:05 UTC  CROP  P02 P02_c03.jpg scan_box=484,488,692,575 size=700x293
2026-12-03 15:00:05 UTC  CROP  P03 P03_c01.jpg scan_box=1569,651,1647,717 size=700x592
2026-12-03 15:00:06 UTC  CROP  P04 P04_c01.jpg scan_box=490,889,779,1003 size=700x276
2026-12-03 15:00:06 UTC  CROP  P05 P05_c01.jpg scan_box=575,1010,735,1076 size=700x289
2026-12-03 15:00:06 UTC  CROP  P06 P06_c01.jpg scan_box=970,931,1639,1041 size=700x115
2026-12-03 15:00:06 UTC  CROP  P07 P07_c01.jpg scan_box=570,1151,655,1252 size=589x700
2026-12-03 15:00:06 UTC  CROP  P08 P08_c01.jpg scan_box=669,1253,833,1362 size=700x465
2026-12-03 15:00:07 UTC  CROP  P09 P09_c01.jpg scan_box=1335,1181,1598,1268 size=700x232
2026-12-03 15:00:07 UTC  CROP  P10 P10_c01.jpg scan_box=385,1381,680,1477 size=700x228
2026-12-03 15:00:07 UTC  CROP  P11 P11_c01.jpg scan_box=791,1429,1032,1516 size=700x253
2026-12-03 15:00:07 UTC  CROP  P13 P13_c01.jpg scan_box=393,1767,713,1875 size=700x236
2026-12-03 15:00:07 UTC  CROP  P14 P14_c01.jpg scan_box=718,1745,786,1811 size=700x679
2026-12-03 15:00:08 UTC  CROP  P15 P15_c01.jpg scan_box=1409,1679,1581,1785 size=700x431
2026-12-03 15:00:08 UTC  CROP  P16 P16_c01.jpg scan_box=396,1868,567,1952 size=700x344
2026-12-03 15:00:08 UTC  CROP  P17 P17_c01.jpg scan_box=1121,1789,1240,1875 size=700x506
2026-12-03 15:00:08 UTC  CROP  P18 P18_c01.jpg scan_box=280,1959,368,2069 size=560x700
2026-12-03 15:00:08 UTC  CROP  P19 P19_c01.jpg scan_box=515,1911,883,2023 size=700x213
2026-12-03 15:00:09 UTC  CROP  P21 P21_c01.jpg scan_box=432,2133,553,2229 size=700x555
2026-12-03 15:00:09 UTC  CROP  P22 P22_c01.jpg scan_box=583,2232,637,2339 size=353x700
2026-12-03 15:00:09 UTC  CROP  P23 P23_c01.jpg scan_box=813,2159,1038,2265 size=700x330
2026-12-03 15:00:54 UTC  CROP  P24 P24_c01.jpg scan_box=276,1417,766,1900 size=700x690 on=G03
2026-12-03 15:00:54 UTC  CROP  P24 P24_c02.jpg scan_box=21,1864,449,2328 size=646x700 on=G03
2026-12-03 15:01:53 UTC  READINGS  places=22 letters=42 seen_sha256=9854706562609e90ddea4716062a84626a2f9cc58e0e0875b2dd7340f1d2ef89
2026-12-03 15:03:24 UTC  CROP  P13 P13_c02.jpg scan_box=218,1815,397,1922 size=700x418
2026-12-03 15:05:49 UTC  APPLY  places=22 changed=10 page_sha256=0cb9b9e9db6be2bf4d6141f3c33b8f525011b450d4af5a313dd0f7516d8f4830 answers_sha256=b619b65abbe3d535529e428096f87d63cec22050a30605b989196f4d29b3c1f9 unknown_commands=0
2026-12-03 15:05:49 UTC  DONE  all conditions hold
```
