# How the run worked: FIXA63_83_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA63_83_060

Page: cote 83, scan 60. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:20:53 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=13
2026-12-01 15:21:14 UTC  CROP  P01 P01_c01.jpg scan_box=264,85,896,166 size=700x90
2026-12-01 15:21:14 UTC  CROP  P02 P02_c01.jpg scan_box=892,123,1023,187 size=700x342
2026-12-01 15:21:14 UTC  CROP  P03 P03_c01.jpg scan_box=1154,99,1626,165 size=700x98
2026-12-01 15:21:14 UTC  CROP  P04 P04_c01.jpg scan_box=1366,179,1622,251 size=700x197
2026-12-01 15:21:14 UTC  CROP  P07 P07_c01.jpg scan_box=477,281,1002,384 size=700x137
2026-12-01 15:21:14 UTC  CROP  P07 P07_c02.jpg scan_box=949,277,1580,379 size=700x113
2026-12-01 15:21:14 UTC  CROP  P07 P07_c03.jpg scan_box=541,341,1079,423 size=700x107
2026-12-01 15:21:14 UTC  CROP  P07 P07_c04.jpg scan_box=289,393,916,503 size=700x123
2026-12-01 15:21:14 UTC  CROP  P07 P07_c05.jpg scan_box=937,401,1574,518 size=700x129
2026-12-01 15:21:14 UTC  CROP  P08 P08_c01.jpg scan_box=654,759,908,847 size=700x243
2026-12-01 15:21:14 UTC  CROP  P09 P09_c01.jpg scan_box=1363,1023,1596,1119 size=700x288
2026-12-01 15:21:14 UTC  CROP  P12 P12_c01.jpg scan_box=591,1648,755,1735 size=700x371
2026-12-01 15:21:14 UTC  CROP  P13 P13_c01.jpg scan_box=1272,1548,1607,1650 size=700x213
2026-12-01 15:21:14 UTC  CROP  P14 P14_c01.jpg scan_box=1236,1758,1506,1854 size=700x249
2026-12-01 15:21:14 UTC  CROP  P15 P15_c01.jpg scan_box=1256,1906,1550,2018 size=700x267
2026-12-01 15:21:14 UTC  CROP  P16 P16_c01.jpg scan_box=1487,2048,1603,2167 size=682x700
2026-12-01 15:21:14 UTC  CROP  P17 P17_c01.jpg scan_box=1162,2177,1243,2226 size=700x423
2026-12-01 15:21:14 UTC  CROP  P18 P18_c01.jpg scan_box=15,1702,295,2285 size=336x700 on=page.jpg
2026-12-01 15:21:46 UTC  READINGS  places=14 letters=28 seen_sha256=81865b6477731d01bc1ded0a3abb883665083d7b607e7e839f5c2510ae38a494
2026-12-01 15:22:00 UTC  CROP  P02 P02_c02.jpg scan_box=936,131,1011,184 size=700x495
2026-12-01 15:22:00 UTC  CROP  P03 P03_c02.jpg scan_box=275,182,659,242 size=700x109
2026-12-01 15:22:00 UTC  CROP  P07 P07_c06.jpg scan_box=841,351,1475,410 size=700x65
2026-12-01 15:22:01 UTC  CROP  P07 P07_c07.jpg scan_box=1057,548,1585,632 size=700x111
2026-12-01 15:22:01 UTC  CROP  P13 P13_c02.jpg scan_box=1320,1556,1607,1694 size=700x337
2026-12-01 15:22:01 UTC  CROP  P14 P14_c02.jpg scan_box=1205,1761,1587,1853 size=700x169
2026-12-01 15:22:01 UTC  CROP  P15 P15_c02.jpg scan_box=1286,1915,1501,2005 size=700x293
2026-12-01 15:22:01 UTC  CROP  P16 P16_c02.jpg scan_box=1495,2064,1582,2133 size=700x555
2026-12-01 15:22:01 UTC  CROP  P17 P17_c02.jpg scan_box=1151,2173,1550,2235 size=700x109
2026-12-01 15:23:01 UTC  APPLY  places=14 changed=6 page_sha256=57da4b2228bcae83c4f1bb9dfc512c598f2622569d4d4a8d6907b0bf31932ab1 answers_sha256=4ad4158f177374c361731c2f7bd2426d56bd828b2e7ec1bb1ab432eab4a33bd9 unknown_commands=0
2026-12-01 15:23:02 UTC  DONE  all conditions hold
2026-12-01 15:42:58 UTC  DONE  all conditions hold
```
