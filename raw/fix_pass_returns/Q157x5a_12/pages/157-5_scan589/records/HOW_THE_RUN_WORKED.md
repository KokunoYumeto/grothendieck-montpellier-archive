# How the run worked: Q157x5a_12_157-5_589

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_12_157-5_589

Page: cote 157-5, scan 589. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:10 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=17
2026-12-03 15:54:26 UTC  CROP  P01 P01_c01.jpg scan_box=1077,494,1211,616 size=700x637
2026-12-03 15:54:27 UTC  CROP  P02 P02_c01.jpg scan_box=247,630,917,777 size=700x154
2026-12-03 15:54:27 UTC  CROP  P03 P03_c01.jpg scan_box=1021,644,1380,738 size=700x183
2026-12-03 15:54:27 UTC  CROP  P04 P04_c01.jpg scan_box=821,965,1463,1105 size=700x153
2026-12-03 15:54:27 UTC  CROP  P04 P04_c02.jpg scan_box=353,966,474,1086 size=700x694
2026-12-03 15:54:27 UTC  CROP  P05 P05_c01.jpg scan_box=270,1110,550,1249 size=700x348
2026-12-03 15:54:28 UTC  CROP  P06 P06_c01.jpg scan_box=294,1447,598,1567 size=700x276
2026-12-03 15:54:28 UTC  CROP  P06 P06_c02.jpg scan_box=1001,1397,1488,1572 size=700x252
2026-12-03 15:54:28 UTC  CROP  P08 P08_c01.jpg scan_box=1020,1745,1455,1843 size=700x158
2026-12-03 15:54:28 UTC  CROP  P09 P09_c01.jpg scan_box=1081,1795,1431,1942 size=700x294
2026-12-03 15:54:28 UTC  CROP  P09 P09_c02.jpg scan_box=1385,1761,1677,1918 size=700x376
2026-12-03 15:54:29 UTC  CROP  P10 P10_c01.jpg scan_box=465,1989,977,2093 size=700x142
2026-12-03 15:54:29 UTC  CROP  P10 P10_c02.jpg scan_box=930,1941,1373,2074 size=700x210
2026-12-03 15:54:29 UTC  CROP  P11 P11_c01.jpg scan_box=291,2087,579,2197 size=700x267
2026-12-03 15:54:29 UTC  CROP  P12 P12_c01.jpg scan_box=1476,2012,1664,2149 size=700x510
2026-12-03 15:54:29 UTC  CROP  P13 P13_c01.jpg scan_box=257,2152,658,2272 size=700x209
2026-12-03 15:54:29 UTC  CROP  P14 P14_c01.jpg scan_box=868,2097,1360,2209 size=700x159
2026-12-03 15:54:30 UTC  CROP  P15 P15_c01.jpg scan_box=1394,2088,1672,2177 size=700x224
2026-12-03 15:54:30 UTC  CROP  P16 P16_c01.jpg scan_box=945,2197,1262,2285 size=700x194
2026-12-03 15:56:25 UTC  READINGS  places=15 letters=15 seen_sha256=a2f83c99d3db57d28ddb6a37291b9cfa6c235136620f7c5971c86dc88f27af35
2026-12-03 15:57:24 UTC  CROP  P04 P04_c03.jpg scan_box=900,742,1047,844 size=700x486
2026-12-03 15:57:24 UTC  CROP  P10 P10_c03.jpg scan_box=278,1989,656,2126 size=700x254
2026-12-03 16:00:08 UTC  APPLY  places=15 changed=15 page_sha256=d3bac22fd91e7d775fa41e43f283fb46c75f45dedb91cd4846ff9bad9e9b8ee9 answers_sha256=4459c904130edae7f8ad3dbcc1f9b0f41013c11d485256961be1f099d361902e unknown_commands=0
2026-12-03 16:00:08 UTC  DONE  all conditions hold
2026-12-03 16:00:43 UTC  DONE  all conditions hold
```
