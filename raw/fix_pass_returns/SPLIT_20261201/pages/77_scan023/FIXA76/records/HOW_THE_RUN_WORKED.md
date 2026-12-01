# How the run worked: FIXA76_77_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA76_77_023

Page: cote 77, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:29:08 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=18
2026-12-01 15:29:30 UTC  CROP  P02 P02_c01.jpg scan_box=623,147,934,224 size=700x173
2026-12-01 15:29:30 UTC  CROP  P03 P03_c01.jpg scan_box=221,341,604,438 size=700x177
2026-12-01 15:29:30 UTC  CROP  P03 P03_c02.jpg scan_box=487,335,913,469 size=700x220
2026-12-01 15:29:30 UTC  CROP  P04 P04_c01.jpg scan_box=696,428,842,535 size=700x513
2026-12-01 15:29:30 UTC  CROP  P05 P05_c01.jpg scan_box=821,431,1375,519 size=700x111
2026-12-01 15:29:30 UTC  CROP  P05 P05_c02.jpg scan_box=231,524,723,603 size=700x112
2026-12-01 15:29:30 UTC  CROP  P06 P06_c01.jpg scan_box=586,607,786,685 size=700x273
2026-12-01 15:29:30 UTC  CROP  P06 P06_c02.jpg scan_box=768,577,971,677 size=700x345
2026-12-01 15:29:30 UTC  CROP  P06 P06_c03.jpg scan_box=957,609,1158,695 size=700x300
2026-12-01 15:29:30 UTC  CROP  P06 P06_c04.jpg scan_box=1157,617,1303,664 size=700x225
2026-12-01 15:29:30 UTC  CROP  P07 P07_c01.jpg scan_box=233,613,335,717 size=687x700
2026-12-01 15:29:30 UTC  CROP  P08 P08_c01.jpg scan_box=589,692,827,761 size=700x203
2026-12-01 15:29:30 UTC  CROP  P08 P08_c02.jpg scan_box=818,680,999,758 size=700x302
2026-12-01 15:29:31 UTC  CROP  P08 P08_c03.jpg scan_box=989,667,1136,756 size=700x424
2026-12-01 15:29:31 UTC  CROP  P08 P08_c04.jpg scan_box=1141,707,1264,758 size=700x290
2026-12-01 15:29:46 UTC  CROP  P09 P09_c01.jpg scan_box=548,723,1043,853 size=700x184
2026-12-01 15:29:46 UTC  CROP  P09 P09_c02.jpg scan_box=805,733,1022,844 size=700x358
2026-12-01 15:29:47 UTC  CROP  P09 P09_c03.jpg scan_box=1016,749,1292,836 size=700x221
2026-12-01 15:29:47 UTC  CROP  P10 P10_c01.jpg scan_box=432,866,527,942 size=700x560
2026-12-01 15:29:47 UTC  CROP  P11 P11_c01.jpg scan_box=766,827,961,938 size=700x398
2026-12-01 15:29:47 UTC  CROP  P12 P12_c01.jpg scan_box=1404,860,1487,963 size=564x700
2026-12-01 15:29:47 UTC  CROP  P13 P13_c01.jpg scan_box=1050,1091,1155,1179 size=700x587
2026-12-01 15:29:47 UTC  CROP  P14 P14_c01.jpg scan_box=487,1217,684,1320 size=700x366
2026-12-01 15:29:47 UTC  CROP  P14 P14_c02.jpg scan_box=680,1205,887,1309 size=700x352
2026-12-01 15:29:47 UTC  CROP  P14 P14_c03.jpg scan_box=883,1196,1087,1286 size=700x309
2026-12-01 15:29:47 UTC  CROP  P15 P15_c01.jpg scan_box=1012,1330,1110,1411 size=700x579
2026-12-01 15:29:47 UTC  CROP  P16 P16_c01.jpg scan_box=586,1582,923,1708 size=700x262
2026-12-01 15:29:47 UTC  CROP  P17 P17_c01.jpg scan_box=194,1911,438,2001 size=700x258
2026-12-01 15:29:47 UTC  CROP  P18 P18_c01.jpg scan_box=535,1996,928,2107 size=700x198
2026-12-01 15:29:47 UTC  CROP  P18 P18_c02.jpg scan_box=934,1986,1265,2105 size=700x252
2026-12-01 15:29:47 UTC  CROP  P18 P18_c03.jpg scan_box=1218,1990,1466,2096 size=700x299
2026-12-01 15:29:47 UTC  CROP  P19 P19_c01.jpg scan_box=174,2267,362,2333 size=700x246
2026-12-01 15:29:47 UTC  CROP  P19 P19_c02.jpg scan_box=605,2264,788,2337 size=700x279
2026-12-01 15:29:47 UTC  CROP  P19 P19_c03.jpg scan_box=794,2243,1021,2335 size=700x284
2026-12-01 15:29:47 UTC  CROP  P19 P19_c04.jpg scan_box=1014,2250,1244,2339 size=700x271
2026-12-01 15:29:47 UTC  CROP  P19 P19_c05.jpg scan_box=1239,2235,1411,2332 size=700x395
2026-12-01 15:30:08 UTC  CROP  P07 P07_c02.jpg scan_box=221,1351,353,1432 size=700x430 on=G04
2026-12-01 15:30:08 UTC  CROP  P07 P07_c03.jpg scan_box=193,1701,296,1788 size=700x591 on=G05
2026-12-01 15:30:08 UTC  CROP  P05 P05_c03.jpg scan_box=1146,417,1617,519 size=700x152 on=G01
2026-12-01 15:30:08 UTC  CROP  P03 P03_c03.jpg scan_box=213,325,921,448 size=700x122 on=G01
2026-12-01 15:30:40 UTC  READINGS  places=18 letters=28 seen_sha256=5a125dfb5ca517883e316f7d7399a4c537b40a6e9da4d20863a94864e5a60fa4
2026-12-01 15:31:10 UTC  CROP  P03 P03_c04.jpg scan_box=730,344,917,428 size=700x314
2026-12-01 15:31:10 UTC  CROP  P08 P08_c05.jpg scan_box=937,676,992,741 size=592x700
2026-12-01 15:31:10 UTC  CROP  P09 P09_c04.jpg scan_box=940,751,1009,832 size=596x700
2026-12-01 15:31:10 UTC  CROP  P14 P14_c04.jpg scan_box=608,1218,669,1286 size=628x700
2026-12-01 15:31:10 UTC  CROP  P19 P19_c06.jpg scan_box=184,2270,304,2333 size=700x368
2026-12-01 15:32:05 UTC  CROP  P19 P19_c07.jpg scan_box=1442,1447,1670,1630 size=700x562 on=page.jpg
2026-12-01 15:32:06 UTC  APPLY  places=18 changed=8 page_sha256=2b7b2e0aec7829f9f2400e437f6cbcf781cf89fe370c30ceb55352cea40bee8c answers_sha256=9067997995c2a240bca7b84282016c8e3920376ea18544955af2a0677d010a58 unknown_commands=0
2026-12-01 15:32:40 UTC  CROP  P19 P19_c08.jpg scan_box=1319,2204,1630,2344 size=700x315 on=page.jpg
2026-12-01 15:32:44 UTC  DONE  all conditions hold
2026-12-01 15:45:04 UTC  DONE  all conditions hold
```
