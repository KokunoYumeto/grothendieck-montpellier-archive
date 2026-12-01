# How the run worked: FIXA41_79_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_115

Page: cote 79, scan 115. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:14:46 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=18
2026-12-01 15:15:25 UTC  CROP  P01 P01_c01.jpg scan_box=1106,65,1338,153 size=700x266
2026-12-01 15:15:26 UTC  CROP  P02 P02_c01.jpg scan_box=340,175,410,251 size=645x700
2026-12-01 15:15:27 UTC  CROP  P03 P03_c01.jpg scan_box=1248,159,1351,251 size=700x625
2026-12-01 15:15:27 UTC  CROP  P05 P05_c01.jpg scan_box=799,241,885,319 size=700x635
2026-12-01 15:15:28 UTC  CROP  P06 P06_c01.jpg scan_box=1025,258,1111,334 size=700x619
2026-12-01 15:15:29 UTC  CROP  P08 P08_c01.jpg scan_box=1405,338,1511,430 size=700x608
2026-12-01 15:15:30 UTC  CROP  P10 P10_c01.jpg scan_box=853,463,954,552 size=700x617
2026-12-01 15:15:31 UTC  CROP  P12 P12_c01.jpg scan_box=1467,451,1552,521 size=700x576
2026-12-01 15:15:32 UTC  CROP  P13 P13_c01.jpg scan_box=1112,579,1202,663 size=700x653
2026-12-01 15:15:33 UTC  CROP  P16 P16_c01.jpg scan_box=1143,779,1291,901 size=700x577
2026-12-01 15:15:34 UTC  CROP  P17 P17_c01.jpg scan_box=1002,890,1095,990 size=651x700
2026-12-01 15:15:35 UTC  CROP  P18 P18_c01.jpg scan_box=1154,1004,1250,1105 size=665x700
2026-12-01 15:15:35 UTC  CROP  P19 P19_c01.jpg scan_box=645,1260,735,1353 size=677x700
2026-12-01 15:15:36 UTC  CROP  P21 P21_c01.jpg scan_box=292,1494,621,1632 size=700x294
2026-12-01 15:15:37 UTC  CROP  P22 P22_c01.jpg scan_box=632,1615,976,1712 size=700x197
2026-12-01 15:15:37 UTC  CROP  P23 P23_c01.jpg scan_box=1019,1619,1134,1694 size=700x457
2026-12-01 15:15:38 UTC  CROP  P24 P24_c01.jpg scan_box=402,1774,586,1895 size=700x460
2026-12-01 15:15:39 UTC  CROP  P24 P24_c02.jpg scan_box=848,1754,1267,1896 size=700x237
2026-12-01 15:15:40 UTC  CROP  P24 P24_c03.jpg scan_box=1258,1752,1633,1903 size=700x282
2026-12-01 15:15:40 UTC  CROP  P25 P25_c01.jpg scan_box=805,1982,1185,2069 size=700x160
2026-12-01 15:15:41 UTC  CROP  P27 P27_c01.jpg scan_box=19,1633,435,2121 size=597x700 on=page.jpg
2026-12-01 15:16:16 UTC  READINGS  places=19 letters=28 seen_sha256=b3897588c4ec6cf45f4faced7e9775fb61206a48968d786f45feea5586c8d1c6
2026-12-01 15:16:36 UTC  CROP  P24 P24_c04.jpg scan_box=670,1784,850,1884 size=700x389
2026-12-01 15:16:36 UTC  CROP  P25 P25_c02.jpg scan_box=919,1978,1141,2060 size=700x259
2026-12-01 15:16:36 UTC  CROP  P01 P01_c02.jpg scan_box=50,1780,131,1869 size=637x700 on=G05
2026-12-01 15:16:53 UTC  CROP  P24 P24_c05.jpg scan_box=607,1768,814,1900 size=700x446
2026-12-01 15:16:53 UTC  CROP  P01 P01_c03.jpg scan_box=1260,1745,1353,1861 size=561x700 on=G05
2026-12-01 15:17:41 UTC  APPLY  places=19 changed=5 page_sha256=e75af505a949844e339ab2badb8da61ed129e8cf90aef31f26cc926b46f1f329 answers_sha256=865db94d7f43ce587bb7486c4acf77a0c071c153aeafa3d7c1a5a46fcc69a1c0 unknown_commands=0
2026-12-01 15:17:54 UTC  DONE  all conditions hold
2026-12-01 15:43:48 UTC  DONE  all conditions hold
```
