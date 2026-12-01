# How the run worked: FIXA70_83_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_132

Page: cote 83, scan 132. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:08:24 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=0
2026-12-01 11:09:43 UTC  CROP  P01 P01_c01.jpg scan_box=355,35,911,160 size=700x157 on=page
2026-12-01 11:09:43 UTC  CROP  P02 P02_c01.jpg scan_box=674,118,854,180 size=700x241
2026-12-01 11:09:44 UTC  CROP  P02 P02_c02.jpg scan_box=800,172,1051,251 size=700x220
2026-12-01 11:09:44 UTC  CROP  P04 P04_c01.jpg scan_box=869,358,1105,429 size=700x211
2026-12-01 11:09:44 UTC  CROP  P05 P05_c01.jpg scan_box=498,446,781,544 size=700x242
2026-12-01 11:09:45 UTC  CROP  P06 P06_c01.jpg scan_box=451,571,739,711 size=700x340 on=page
2026-12-01 11:09:46 UTC  CROP  P06 P06_c02.jpg scan_box=747,571,991,683 size=700x321 on=page
2026-12-01 11:09:47 UTC  CROP  P06 P06_c03.jpg scan_box=1006,575,1630,711 size=700x153 on=page
2026-12-01 11:09:47 UTC  CROP  P06 P06_c04.jpg scan_box=1290,679,1646,791 size=700x220 on=page
2026-12-01 11:09:48 UTC  CROP  P07 P07_c01.jpg scan_box=1231,842,1319,909 size=700x533
2026-12-01 11:09:48 UTC  CROP  P08 P08_c01.jpg scan_box=1441,837,1668,909 size=700x222
2026-12-01 11:09:49 UTC  CROP  P09 P09_c01.jpg scan_box=839,879,1183,1015 size=700x277 on=page
2026-12-01 11:09:49 UTC  CROP  P10 P10_c01.jpg scan_box=1536,953,1646,1027 size=700x471
2026-12-01 11:09:50 UTC  CROP  P11 P11_c01.jpg scan_box=1126,1059,1634,1179 size=700x165 on=page
2026-12-01 11:09:50 UTC  CROP  P11 P11_c02.jpg scan_box=1174,1135,1638,1231 size=700x145 on=page
2026-12-01 11:09:50 UTC  CROP  P12 P12_c01.jpg scan_box=1417,1189,1630,1244 size=700x181
2026-12-01 11:09:51 UTC  CROP  P13 P13_c01.jpg scan_box=455,1225,551,1341 size=579x700
2026-12-01 11:09:52 UTC  CROP  P14 P14_c01.jpg scan_box=1214,1253,1395,1328 size=700x290
2026-12-01 11:09:52 UTC  CROP  P15 P15_c01.jpg scan_box=592,1342,719,1455 size=700x623
2026-12-01 11:09:53 UTC  CROP  P16 P16_c01.jpg scan_box=1279,1348,1393,1436 size=700x540
2026-12-01 11:09:53 UTC  CROP  P17 P17_c01.jpg scan_box=605,1464,750,1557 size=700x449
2026-12-01 11:09:53 UTC  CROP  P17 P17_c02.jpg scan_box=1414,1548,1578,1621 size=700x312
2026-12-01 11:09:54 UTC  CROP  P19 P19_c01.jpg scan_box=1035,1690,1376,1776 size=700x177
2026-12-01 11:09:54 UTC  CROP  P20 P20_c01.jpg scan_box=1070,1814,1245,1885 size=700x284
2026-12-01 11:09:54 UTC  CROP  P23 P23_c01.jpg scan_box=0,2258,140,2350 size=700x460 on=page
2026-12-01 15:06:07 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=17
2026-12-01 15:07:25 UTC  CROP  P06 P06_c05.jpg scan_box=987,578,1075,662 size=700x668
2026-12-01 15:07:25 UTC  CROP  P11 P11_c03.jpg scan_box=1332,1068,1512,1148 size=700x311
2026-12-01 15:07:25 UTC  CROP  P11 P11_c04.jpg scan_box=1169,1100,1325,1205 size=700x471
2026-12-01 15:07:25 UTC  CROP  P11 P11_c05.jpg scan_box=1503,1094,1662,1185 size=700x401
2026-12-01 15:07:25 UTC  CROP  P21 P21_c01.jpg scan_box=861,1825,1428,1924 size=700x122
2026-12-01 15:07:25 UTC  CROP  P02 P02_c03.jpg scan_box=456,177,679,258 size=700x254
2026-12-01 15:07:25 UTC  CROP  P06 P06_c06.jpg scan_box=1114,641,1460,720 size=700x160
2026-12-01 15:07:25 UTC  CROP  P23 P23_c02.jpg scan_box=851,925,1083,990 size=700x196 on=G03
2026-12-01 15:07:55 UTC  READINGS  places=18 letters=28 seen_sha256=c652535d9044fa5ebb425a30a11eff5447d0f6016bd4ac2db0a543a0f2653706
2026-12-01 15:09:10 UTC  APPLY  places=18 changed=9 page_sha256=79a95aaa891c7e490922c8a4bbc0274a128234e3a47a8108f08216e762acd4f4 answers_sha256=01aabbd39d8c8222e84a35883ac348e1bf33157667b41b24cbe2c99fcb9a11bb unknown_commands=0
2026-12-01 15:09:10 UTC  DONE  all conditions hold
2026-12-01 15:43:50 UTC  DONE  all conditions hold
```
