# How the run worked: FIXA81_77_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_066

Page: cote 77, scan 66. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 10:57:46 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=0
2026-12-01 10:58:51 UTC  CROP  P01 P01_c01.jpg scan_box=871,194,1164,281 size=700x208
2026-12-01 10:58:57 UTC  CROP  P02 P02_c01.jpg scan_box=1183,209,1584,316 size=700x187
2026-12-01 10:59:00 UTC  CROP  P03 P03_c01.jpg scan_box=148,284,552,369 size=700x147
2026-12-01 10:59:02 UTC  CROP  P04 P04_c01.jpg scan_box=694,274,1078,363 size=700x162
2026-12-01 10:59:04 UTC  CROP  P05 P05_c01.jpg scan_box=1060,296,1395,395 size=700x207
2026-12-01 10:59:05 UTC  CROP  P06 P06_c01.jpg scan_box=644,382,942,458 size=700x179
2026-12-01 10:59:08 UTC  CROP  P07 P07_c01.jpg scan_box=947,384,1038,457 size=700x562
2026-12-01 10:59:14 UTC  CROP  P08 P08_c01.jpg scan_box=546,449,949,546 size=700x168
2026-12-01 10:59:16 UTC  CROP  P09 P09_c01.jpg scan_box=1399,497,1498,592 size=700x672
2026-12-01 10:59:20 UTC  CROP  P10 P10_c01.jpg scan_box=1499,520,1590,585 size=700x500
2026-12-01 10:59:24 UTC  CROP  P11 P11_c01.jpg scan_box=429,657,537,758 size=700x655
2026-12-01 10:59:27 UTC  CROP  P12 P12_c01.jpg scan_box=572,650,1029,784 size=700x205 on=G01
2026-12-01 10:59:29 UTC  CROP  P13 P13_c01.jpg scan_box=1208,645,1586,777 size=700x244 on=G01
2026-12-01 11:00:04 UTC  CROP  P13 P13_c02.jpg scan_box=544,808,985,932 size=700x197 on=G02
2026-12-01 11:00:04 UTC  CROP  P14 P14_c01.jpg scan_box=526,929,1030,1097 size=700x233 on=page.jpg
2026-12-01 11:00:04 UTC  CROP  P14 P14_c02.jpg scan_box=830,981,1441,1121 size=700x160 on=page.jpg
2026-12-01 11:00:04 UTC  CROP  P15 P15_c01.jpg scan_box=243,1171,448,1244 size=700x249
2026-12-01 11:00:04 UTC  CROP  P16 P16_c01.jpg scan_box=235,1248,736,1361 size=700x158
2026-12-01 11:00:04 UTC  CROP  P17 P17_c01.jpg scan_box=616,1450,771,1556 size=700x479
2026-12-01 11:00:04 UTC  CROP  P18 P18_c01.jpg scan_box=569,1576,836,1681 size=700x275
2026-12-01 11:00:04 UTC  CROP  P19 P19_c01.jpg scan_box=797,1689,1060,1778 size=700x237
2026-12-01 11:00:04 UTC  CROP  P20 P20_c01.jpg scan_box=541,2013,1107,2179 size=700x205
2026-12-01 11:00:05 UTC  CROP  P20 P20_c02.jpg scan_box=857,1959,1101,2123 size=700x470 on=page.jpg
2026-12-01 11:00:05 UTC  CROP  P21 P21_c01.jpg scan_box=1398,2275,1534,2341 size=700x340
2026-12-01 11:00:58 UTC  CROP  P02 P02_c02.jpg scan_box=62,238,337,302 size=700x163
2026-12-01 11:00:58 UTC  CROP  P11 P11_c02.jpg scan_box=148,647,415,741 size=700x246
2026-12-01 11:00:58 UTC  CROP  P14 P14_c03.jpg scan_box=1049,901,1357,1001 size=700x227 on=page.jpg
2026-12-01 11:00:59 UTC  CROP  P14 P14_c04.jpg scan_box=1209,993,1536,1113 size=700x257 on=page.jpg
2026-12-01 11:00:59 UTC  CROP  P15 P15_c02.jpg scan_box=151,1149,1572,1265 size=700x57 on=page.jpg
2026-12-01 11:02:27 UTC  READINGS  places=21 letters=36 seen_sha256=bb55b8c807005f61680a0d5cc949defbfbe9f7096480715481ed0d76e07a6f8a
2026-12-01 11:04:38 UTC  CROP  P12 P12_c02.jpg scan_box=671,676,912,751 size=700x218 on=G01
2026-12-01 11:04:38 UTC  CROP  P14 P14_c05.jpg scan_box=538,953,798,1065 size=700x302 on=page.jpg
2026-12-01 11:04:38 UTC  CROP  P14 P14_c06.jpg scan_box=977,1009,1257,1117 size=700x270 on=page.jpg
2026-12-01 11:04:38 UTC  CROP  P02 P02_c03.jpg scan_box=842,187,1620,311 size=700x112 on=page.jpg
2026-12-01 11:04:38 UTC  CROP  P20 P20_c03.jpg scan_box=658,2085,774,2174 size=700x537
2026-12-01 11:06:46 UTC  APPLY  places=21 changed=11 page_sha256=a2c60602ecfab433328f6042697ea6829d3f14467faa8b8dbba6e7ebe02742a2 answers_sha256=c7aa820257504fbb45906040fe49261de6b2d6852ee14dc88a849c35818054f1 unknown_commands=0
2026-12-01 11:07:34 UTC  APPLY  places=21 changed=11 page_sha256=5d86579cb3ed787579158ceee6626f758f19961e0c3995b005805c15622aa2d3 answers_sha256=d8e11c6f03927d59c6513b658c003ea840526d7c24598a3a90b8397148cdad18 unknown_commands=0
2026-12-01 11:07:45 UTC  DONE  all conditions hold
2026-12-01 15:44:42 UTC  DONE  all conditions hold
```
