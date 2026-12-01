# How the run worked: FIXA11_43_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA11_43_077

Page: cote 43, scan 77. Written by tools/done.py from out/progress.log, 2026-12-01 11:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:35:22 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=0
2026-12-01 10:35:46 UTC  CROP  P03 P03_c01.jpg scan_box=911,250,1334,320 size=700x116
2026-12-01 10:35:46 UTC  CROP  P04 P04_c01.jpg scan_box=287,308,372,377 size=700x568
2026-12-01 10:35:47 UTC  CROP  P06 P06_c01.jpg scan_box=228,431,458,520 size=700x271
2026-12-01 10:35:47 UTC  CROP  P07 P07_c01.jpg scan_box=706,421,774,501 size=595x700
2026-12-01 10:35:48 UTC  CROP  P08 P08_c01.jpg scan_box=1247,384,1476,497 size=700x345
2026-12-01 10:35:48 UTC  CROP  P09 P09_c01.jpg scan_box=857,543,1112,626 size=700x228
2026-12-01 10:35:49 UTC  CROP  P10 P10_c01.jpg scan_box=624,612,1040,776 size=700x276 on=page.jpg
2026-12-01 10:35:49 UTC  CROP  P10 P10_c02.jpg scan_box=1024,624,1291,757 size=700x349 on=page.jpg
2026-12-01 10:35:50 UTC  CROP  P11 P11_c01.jpg scan_box=334,211,424,261 size=700x389
2026-12-01 10:36:11 UTC  CROP  P11 P11_c02.jpg scan_box=476,723,705,849 size=700x385 on=page.jpg
2026-12-01 10:36:12 UTC  CROP  P13 P13_c01.jpg scan_box=952,825,1657,940 size=700x114 on=page.jpg
2026-12-01 10:36:12 UTC  CROP  P13 P13_c02.jpg scan_box=335,905,1131,1031 size=700x111 on=page.jpg
2026-12-01 10:36:13 UTC  CROP  P13 P13_c03.jpg scan_box=1085,909,1657,1047 size=700x169 on=page.jpg
2026-12-01 10:36:13 UTC  CROP  P14 P14_c01.jpg scan_box=365,1027,1036,1153 size=700x131 on=page.jpg
2026-12-01 10:36:14 UTC  CROP  P14 P14_c02.jpg scan_box=373,1126,1032,1233 size=700x114 on=page.jpg
2026-12-01 10:36:14 UTC  CROP  P14 P14_c03.jpg scan_box=1009,1099,1650,1237 size=700x151 on=page.jpg
2026-12-01 10:36:15 UTC  CROP  P15 P15_c01.jpg scan_box=605,1229,1330,1328 size=700x96 on=page.jpg
2026-12-01 10:36:15 UTC  CROP  P17 P17_c01.jpg scan_box=955,1415,1051,1501 size=700x627 on=G05
2026-12-01 10:36:30 UTC  CROP  P15 P15_c02.jpg scan_box=506,1217,796,1332 size=700x278 on=page.jpg
2026-12-01 10:36:30 UTC  CROP  P18 P18_c01.jpg scan_box=702,1517,845,1590 size=700x357
2026-12-01 10:36:31 UTC  CROP  P18 P18_c02.jpg scan_box=826,1516,1096,1593 size=700x200
2026-12-01 10:36:32 UTC  CROP  P20 P20_c01.jpg scan_box=775,1632,1164,1697 size=700x117
2026-12-01 10:36:32 UTC  CROP  P22 P22_c01.jpg scan_box=1003,1690,1501,1767 size=700x108
2026-12-01 10:36:33 UTC  CROP  P23 P23_c01.jpg scan_box=556,1918,1158,2021 size=700x120 on=page.jpg
2026-12-01 10:36:33 UTC  CROP  P24 P24_c01.jpg scan_box=34,1579,549,1716 size=700x186 on=page.jpg
2026-12-01 10:36:33 UTC  CROP  P24 P24_c02.jpg scan_box=38,1723,530,1846 size=700x175 on=page.jpg
2026-12-01 10:36:34 UTC  CROP  P24 P24_c03.jpg scan_box=1123,2047,1642,2124 size=700x104 on=page.jpg
2026-12-01 10:36:47 UTC  CROP  P13 P13_c04.jpg scan_box=952,829,1661,944 size=700x114 on=page.jpg
2026-12-01 10:36:47 UTC  CROP  P14 P14_c04.jpg scan_box=373,924,587,1028 size=700x340 on=page.jpg
2026-12-01 10:36:48 UTC  CROP  P14 P14_c05.jpg scan_box=761,932,987,1012 size=700x248 on=page.jpg
2026-12-01 10:36:48 UTC  CROP  P16 P16_c01.jpg scan_box=912,1344,1235,1407 size=700x137
2026-12-01 10:36:49 UTC  CROP  P21 P21_c01.jpg scan_box=739,1722,915,1787 size=700x259
2026-12-01 10:36:49 UTC  CROP  P19 P19_c01.jpg scan_box=423,1600,630,1705 size=700x355
2026-12-01 10:36:50 UTC  CROP  P24 P24_c04.jpg scan_box=499,2016,1154,2131 size=700x123 on=page.jpg
2026-12-01 10:37:05 UTC  CROP  P15 P15_c03.jpg scan_box=880,1240,1131,1328 size=700x245 on=page.jpg
2026-12-01 10:37:06 UTC  CROP  P15 P15_c04.jpg scan_box=1062,1236,1322,1324 size=700x237 on=page.jpg
2026-12-01 10:37:06 UTC  CROP  P24 P24_c05.jpg scan_box=537,1625,648,1728 size=700x650 on=page.jpg
2026-12-01 10:37:35 UTC  READINGS  places=24 letters=43 seen_sha256=a65641aa63299c5ef131d320ce140f6ef69575c6c8fad4082b829cc274273977
2026-12-01 10:38:05 UTC  CROP  P13 P13_c05.jpg scan_box=979,863,1440,948 size=700x129 on=page.jpg
2026-12-01 10:38:06 UTC  CROP  P14 P14_c06.jpg scan_box=358,1153,499,1263 size=700x546 on=page.jpg
2026-12-01 10:38:06 UTC  CROP  P14 P14_c07.jpg scan_box=1043,924,1627,1028 size=700x125 on=page.jpg
2026-12-01 10:38:07 UTC  CROP  P15 P15_c05.jpg scan_box=521,1252,636,1343 size=700x554 on=page.jpg
2026-12-01 10:38:07 UTC  CROP  P24 P24_c06.jpg scan_box=232,1704,476,1831 size=700x364 on=page.jpg
2026-12-01 10:39:06 UTC  APPLY  places=24 changed=16 page_sha256=2106ef275767145dbbbd0a761f688f3eb8c32c5cb48cb4e8cc56185a7b8b0f29 answers_sha256=1d8bbb3d9929ec24d71340a2e2c8766776c86b0240761d352cb0878231d4afb7 unknown_commands=0
2026-12-01 10:39:24 UTC  DONE  all conditions hold
2026-12-01 11:06:01 UTC  DONE  all conditions hold
```
