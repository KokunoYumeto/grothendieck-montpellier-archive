# How the run worked: Q156x6_04_156-6_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_04_156-6_049

Page: cote 156-6, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 08:55:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:48:43 UTC  PLACES  places=19 pictures=7 his=4 placed_by_map=21
2026-12-03 08:50:24 UTC  CROP  P01 P01_c01.jpg scan_box=533,99,748,203 size=700x339
2026-12-03 08:50:24 UTC  CROP  P01 P01_c02.jpg scan_box=902,98,1124,206 size=700x341
2026-12-03 08:50:24 UTC  CROP  P02 P02_c01.jpg scan_box=268,383,421,462 size=700x361
2026-12-03 08:50:25 UTC  CROP  P03 P03_c01.jpg scan_box=1086,437,1392,537 size=700x229
2026-12-03 08:50:25 UTC  CROP  P04 P04_c01.jpg scan_box=809,630,987,716 size=700x338
2026-12-03 08:50:25 UTC  CROP  P06 P06_c01.jpg scan_box=606,984,731,1077 size=700x521
2026-12-03 08:50:25 UTC  CROP  P06 P06_c02.jpg scan_box=886,1076,1063,1185 size=700x431
2026-12-03 08:50:25 UTC  CROP  P06 P06_c03.jpg scan_box=259,1064,400,1130 size=700x328
2026-12-03 08:50:52 UTC  CROP  P05 P05_c01.jpg scan_box=262,834,424,912 size=700x337
2026-12-03 08:50:52 UTC  CROP  P11 P11_c01.jpg scan_box=269,1567,377,1633 size=700x428
2026-12-03 08:50:52 UTC  CROP  P12 P12_c01.jpg scan_box=403,1559,558,1630 size=700x321
2026-12-03 08:50:52 UTC  CROP  P13 P13_c01.jpg scan_box=254,1621,717,1722 size=700x153
2026-12-03 08:50:53 UTC  CROP  P14 P14_c01.jpg scan_box=1270,1604,1395,1666 size=700x347
2026-12-03 08:50:53 UTC  CROP  P15 P15_c01.jpg scan_box=261,1739,404,1816 size=700x377
2026-12-03 08:50:53 UTC  CROP  P16 P16_c01.jpg scan_box=1166,1671,1240,1747 size=682x700
2026-12-03 08:50:53 UTC  CROP  P17 P17_c01.jpg scan_box=503,1818,789,1908 size=700x220
2026-12-03 08:50:53 UTC  CROP  P18 P18_c01.jpg scan_box=1321,1757,1437,1850 size=700x561
2026-12-03 08:50:53 UTC  CROP  P19 P19_c01.jpg scan_box=719,1961,837,2038 size=700x457
2026-12-03 08:50:54 UTC  CROP  P20 P20_c01.jpg scan_box=739,2127,840,2195 size=700x471
2026-12-03 08:50:54 UTC  CROP  P21 P21_c01.jpg scan_box=1022,2112,1188,2179 size=700x283
2026-12-03 08:50:54 UTC  CROP  P22 P22_c01.jpg scan_box=15,118,507,533 size=700x590 on=G01
2026-12-03 08:51:36 UTC  CROP  P04 P04_c02.jpg scan_box=640,574,716,645 size=700x654
2026-12-03 08:53:03 UTC  READINGS  places=19 letters=35 seen_sha256=fbb644d7ff32ef4f5ffe6ba13708e80f8fe27e81fe7022b4bb688cd0c0859ed1
2026-12-03 08:54:10 UTC  CROP  P01 P01_c03.jpg scan_box=872,206,1009,304 size=700x501
2026-12-03 08:55:42 UTC  APPLY  places=19 changed=10 page_sha256=a232e16c7d45f221f295a8b8a1c4d0b6b467d93ed5f9610616899de8092f99d4 answers_sha256=ef2fdc7773884b7ee7829d1e60524baa1d1b6be8d010ead9259dc7ed14d35348 unknown_commands=0
2026-12-03 08:55:42 UTC  DONE  all conditions hold
```
