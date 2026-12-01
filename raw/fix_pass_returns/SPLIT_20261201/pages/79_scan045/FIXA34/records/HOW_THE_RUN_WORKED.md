# How the run worked: FIXA34_79_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA34_79_045

Page: cote 79, scan 45. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:06:25 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=13
2026-12-01 15:06:49 UTC  CROP  P01 P01_c01.jpg scan_box=618,17,1097,120 size=700x151
2026-12-01 15:06:49 UTC  CROP  P01 P01_c02.jpg scan_box=1122,19,1653,124 size=700x138
2026-12-01 15:06:49 UTC  CROP  P01 P01_c03.jpg scan_box=358,67,995,208 size=700x155
2026-12-01 15:06:49 UTC  CROP  P02 P02_c01.jpg scan_box=271,213,650,318 size=700x194
2026-12-01 15:06:49 UTC  CROP  P03 P03_c01.jpg scan_box=995,216,1408,301 size=700x144
2026-12-01 15:06:49 UTC  CROP  P03 P03_c02.jpg scan_box=1390,171,1609,309 size=700x441
2026-12-01 15:06:49 UTC  CROP  P04 P04_c01.jpg scan_box=1337,278,1488,350 size=700x334
2026-12-01 15:06:49 UTC  CROP  P06 P06_c01.jpg scan_box=672,518,1208,606 size=700x115
2026-12-01 15:06:49 UTC  CROP  P07 P07_c01.jpg scan_box=782,618,1374,709 size=700x108
2026-12-01 15:06:49 UTC  CROP  P08 P08_c01.jpg scan_box=963,686,1586,773 size=700x98
2026-12-01 15:06:49 UTC  CROP  P08 P08_c02.jpg scan_box=1352,734,1587,812 size=700x232
2026-12-01 15:06:49 UTC  CROP  P09 P09_c01.jpg scan_box=739,770,1159,893 size=700x205
2026-12-01 15:06:49 UTC  CROP  P10 P10_c01.jpg scan_box=863,875,1038,947 size=700x288
2026-12-01 15:06:49 UTC  CROP  P13 P13_c01.jpg scan_box=790,1280,907,1386 size=700x634
2026-12-01 15:06:49 UTC  CROP  P14 P14_c01.jpg scan_box=647,1446,1033,1636 size=700x345
2026-12-01 15:06:49 UTC  CROP  P15 P15_c01.jpg scan_box=955,1672,1276,1777 size=700x229
2026-12-01 15:06:49 UTC  CROP  P15 P15_c02.jpg scan_box=1272,1650,1583,1768 size=700x266
2026-12-01 15:06:50 UTC  CROP  P16 P16_c01.jpg scan_box=694,1974,975,2080 size=700x264
2026-12-01 15:06:50 UTC  CROP  P16 P16_c02.jpg scan_box=990,1959,1361,2073 size=700x215
2026-12-01 15:06:50 UTC  CROP  P16 P16_c03.jpg scan_box=642,2075,1011,2227 size=700x288
2026-12-01 15:06:50 UTC  CROP  P16 P16_c04.jpg scan_box=1044,2049,1408,2211 size=700x312
2026-12-01 15:06:50 UTC  CROP  P17 P17_c01.jpg scan_box=162,405,327,541 size=700x577
2026-12-01 15:06:50 UTC  CROP  P17 P17_c02.jpg scan_box=352,277,518,410 size=700x561
2026-12-01 15:06:50 UTC  CROP  P18 P18_c01.jpg scan_box=327,935,470,1089 size=650x700
2026-12-01 15:07:08 UTC  CROP  P07 P07_c02.jpg scan_box=788,633,862,679 size=700x435
2026-12-01 15:07:08 UTC  CROP  P07 P07_c03.jpg scan_box=1194,613,1260,662 size=700x520
2026-12-01 15:07:08 UTC  CROP  P08 P08_c03.jpg scan_box=969,693,1053,748 size=700x458
2026-12-01 15:07:08 UTC  CROP  P01 P01_c04.jpg scan_box=681,0,1204,159 size=700x213 on=page.jpg
2026-12-01 15:07:08 UTC  CROP  P01 P01_c05.jpg scan_box=1192,0,1675,171 size=700x248 on=page.jpg
2026-12-01 15:07:08 UTC  CROP  P16 P16_c05.jpg scan_box=1391,2070,1500,2131 size=700x392
2026-12-01 15:07:08 UTC  CROP  P16 P16_c06.jpg scan_box=1143,2145,1335,2206 size=700x222
2026-12-01 15:07:08 UTC  CROP  P16 P16_c07.jpg scan_box=812,2118,1024,2224 size=700x350
2026-12-01 15:07:08 UTC  CROP  P13 P13_c02.jpg scan_box=801,1289,899,1369 size=700x571
2026-12-01 15:07:49 UTC  READINGS  places=15 letters=27 seen_sha256=07406cc31caf609a56edb7ecd97c2ad5745b4ca63d65132aa735b7dc538624f6
2026-12-01 15:08:05 UTC  CROP  P03 P03_c03.jpg scan_box=613,318,701,394 size=700x605 on=G01
2026-12-01 15:08:05 UTC  CROP  P06 P06_c02.jpg scan_box=738,535,874,583 size=700x247
2026-12-01 15:08:05 UTC  CROP  P14 P14_c02.jpg scan_box=743,1575,999,1674 size=700x271
2026-12-01 15:08:05 UTC  CROP  P16 P16_c08.jpg scan_box=964,2013,1096,2052 size=700x207
2026-12-01 15:08:05 UTC  CROP  P16 P16_c09.jpg scan_box=1038,2050,1214,2139 size=700x354
2026-12-01 15:08:05 UTC  CROP  P16 P16_c10.jpg scan_box=1462,2059,1543,2136 size=700x665
2026-12-01 15:08:06 UTC  CROP  P16 P16_c11.jpg scan_box=815,2123,901,2217 size=640x700
2026-12-01 15:08:06 UTC  CROP  P18 P18_c02.jpg scan_box=327,937,493,1048 size=700x468 on=M02
2026-12-01 15:08:06 UTC  CROP  P01 P01_c06.jpg scan_box=618,60,777,133 size=700x321
2026-12-01 15:08:26 UTC  CROP  P18 P18_c03.jpg scan_box=269,853,463,1005 size=700x548
2026-12-01 15:08:26 UTC  CROP  P17 P17_c03.jpg scan_box=352,406,513,558 size=700x661
2026-12-01 15:08:26 UTC  CROP  P16 P16_c12.jpg scan_box=921,2103,1030,2203 size=700x642
2026-12-01 15:09:32 UTC  APPLY  places=15 changed=5 page_sha256=5990aa8d558341d030a06c4ed7e52ac73fbec20708383ca0323c59fcb8c89d4b answers_sha256=d3c5d56b93966f6c45f188c88b482aa753d17ef5e9884bd19ce6d354cfbd6021 unknown_commands=0
2026-12-01 15:09:33 UTC  DONE  all conditions hold
2026-12-01 15:44:14 UTC  DONE  all conditions hold
```
