# How the run worked: FIXA68_83_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_113

Page: cote 83, scan 113. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:11:57 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-01 15:12:21 UTC  CROP  P02 P02_c01.jpg scan_box=1081,187,1301,280 size=700x296
2026-12-01 15:12:21 UTC  CROP  P03 P03_c01.jpg scan_box=1334,182,1547,283 size=700x332
2026-12-01 15:12:21 UTC  CROP  P04 P04_c01.jpg scan_box=317,528,533,610 size=700x266
2026-12-01 15:12:21 UTC  CROP  P05 P05_c01.jpg scan_box=748,519,989,596 size=700x224
2026-12-01 15:12:21 UTC  CROP  P06 P06_c01.jpg scan_box=829,634,966,724 size=700x460
2026-12-01 15:12:21 UTC  CROP  P07 P07_c01.jpg scan_box=1454,879,1591,974 size=700x485
2026-12-01 15:12:21 UTC  CROP  P09 P09_c01.jpg scan_box=588,1109,693,1194 size=700x567
2026-12-01 15:12:21 UTC  CROP  P10 P10_c01.jpg scan_box=264,1223,832,1314 size=700x112
2026-12-01 15:12:21 UTC  CROP  P11 P11_c01.jpg scan_box=571,1409,780,1511 size=700x342
2026-12-01 15:12:21 UTC  CROP  P11 P11_c02.jpg scan_box=567,1540,843,1634 size=700x238
2026-12-01 15:12:21 UTC  CROP  P12 P12_c01.jpg scan_box=616,1730,758,1854 size=700x611
2026-12-01 15:12:22 UTC  CROP  P13 P13_c01.jpg scan_box=691,1840,1187,1914 size=700x104
2026-12-01 15:12:22 UTC  CROP  P14 P14_c01.jpg scan_box=1191,1798,1408,1919 size=700x390
2026-12-01 15:12:22 UTC  CROP  P15 P15_c01.jpg scan_box=476,1881,1502,1977 size=700x65
2026-12-01 15:12:22 UTC  CROP  P16 P16_c01.jpg scan_box=1268,2052,1366,2158 size=647x700
2026-12-01 15:12:22 UTC  CROP  P18 P18_c01.jpg scan_box=438,2232,664,2321 size=700x276
2026-12-01 15:12:22 UTC  CROP  P19 P19_c01.jpg scan_box=904,2233,1150,2303 size=700x199
2026-12-01 15:12:22 UTC  CROP  P20 P20_c01.jpg scan_box=1204,2206,1363,2307 size=700x445
2026-12-01 15:12:22 UTC  CROP  P21 P21_c01.jpg scan_box=1397,2278,1470,2341 size=700x604
2026-12-01 15:12:56 UTC  CROP  P17 P17_c01.jpg scan_box=540,2149,691,2213 size=700x297 on=G05
2026-12-01 15:12:56 UTC  CROP  P15 P15_c02.jpg scan_box=531,1540,860,1619 size=700x168 on=G03
2026-12-01 15:12:56 UTC  CROP  P15 P15_c03.jpg scan_box=1006,1866,1612,2014 size=700x171 on=G03
2026-12-01 15:12:56 UTC  CROP  P13 P13_c02.jpg scan_box=700,1835,1154,1912 size=700x119
2026-12-01 15:12:56 UTC  CROP  P11 P11_c03.jpg scan_box=1010,1535,1662,1672 size=700x147
2026-12-01 15:13:03 UTC  READINGS  places=19 letters=27 seen_sha256=3349dabbcfb989d3430202d075acf09d252bc7dcbb7517d610aa444d7cc00a38
2026-12-01 15:13:20 UTC  CROP  P15 P15_c04.jpg scan_box=459,1952,586,2057 size=700x579 on=G04
2026-12-01 15:13:20 UTC  CROP  P15 P15_c05.jpg scan_box=1108,1946,1549,2065 size=700x189 on=G04
2026-12-01 15:13:20 UTC  CROP  P11 P11_c04.jpg scan_box=1325,1590,1506,1666 size=700x294
2026-12-01 15:13:20 UTC  CROP  P13 P13_c03.jpg scan_box=1107,2147,1322,2212 size=700x212 on=G05
2026-12-01 15:13:20 UTC  CROP  P17 P17_c02.jpg scan_box=535,2141,834,2216 size=700x176 on=G05
2026-12-01 15:14:21 UTC  APPLY  places=19 changed=4 page_sha256=1fcbf779ffafc40ad0104e4c77ae62972120e40133f7a5df907754af0a1bf77f answers_sha256=2b0f7329fee10be3786fdc6b884553ab54c3e23e1c7196f96a81e10f9f26c63f unknown_commands=0
2026-12-01 15:14:27 UTC  DONE  all conditions hold
2026-12-01 15:39:38 UTC  DONE  all conditions hold
```
