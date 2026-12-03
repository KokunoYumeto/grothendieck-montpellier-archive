# How the run worked: Q157x1_28_157-1_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_28_157-1_140

Page: cote 157-1, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 18 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 15 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:10 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=34
2026-12-03 15:14:04 UTC  CROP  P01 P01_c01.jpg scan_box=490,125,1003,377 size=700x344 on=page.jpg
2026-12-03 15:14:04 UTC  CROP  P01 P01_c02.jpg scan_box=504,155,610,265 size=675x700
2026-12-03 15:14:05 UTC  CROP  P02 P02_c01.jpg scan_box=538,353,647,497 size=530x700
2026-12-03 15:14:05 UTC  CROP  P03 P03_c01.jpg scan_box=642,540,781,660 size=700x604 on=G02
2026-12-03 15:14:05 UTC  CROP  P04 P04_c01.jpg scan_box=995,825,1453,918 size=700x142
2026-12-03 15:14:06 UTC  CROP  P07 P07_c01.jpg scan_box=413,1230,919,1348 size=700x163 on=G03
2026-12-03 15:14:06 UTC  CROP  P12 P12_c01.jpg scan_box=963,1317,1205,1462 size=700x419
2026-12-03 15:14:07 UTC  CROP  P13 P13_c01.jpg scan_box=409,1423,1305,1590 size=700x130 on=M01
2026-12-03 15:14:07 UTC  CROP  P14 P14_c01.jpg scan_box=450,1570,538,1650 size=700x636 on=M01
2026-12-03 15:14:07 UTC  CROP  P15 P15_c01.jpg scan_box=1009,1614,1136,1718 size=700x573 on=G03
2026-12-03 15:14:07 UTC  CROP  P22 P22_c01.jpg scan_box=1010,1753,1270,1840 size=700x234 on=M01
2026-12-03 15:14:08 UTC  CROP  P23 P23_c01.jpg scan_box=467,1805,893,1955 size=700x246 on=M02
2026-12-03 15:14:08 UTC  CROP  P25 P25_c01.jpg scan_box=387,1908,557,2003 size=700x391 on=M02
2026-12-03 15:14:08 UTC  CROP  P26 P26_c01.jpg scan_box=520,1853,734,1957 size=700x340 on=M02
2026-12-03 15:14:09 UTC  CROP  P27 P27_c01.jpg scan_box=180,1876,382,2124 size=570x700 on=page.jpg
2026-12-03 15:14:09 UTC  CROP  P29 P29_c01.jpg scan_box=445,2038,587,2099 size=700x301 on=M02
2026-12-03 15:14:09 UTC  CROP  P31 P31_c01.jpg scan_box=1491,1795,1703,1898 size=700x340 on=G03
2026-12-03 15:14:10 UTC  CROP  P32 P32_c01.jpg scan_box=534,2225,642,2316 size=700x590 on=M02
2026-12-03 15:14:10 UTC  CROP  P33 P33_c01.jpg scan_box=617,2361,743,2433 size=700x400 on=M02
2026-12-03 15:14:10 UTC  CROP  P34 P34_c01.jpg scan_box=767,2140,1590,2434 size=700x250 on=page.jpg
2026-12-03 15:14:11 UTC  CROP  P35 P35_c01.jpg scan_box=1279,1901,1766,2237 size=700x483 on=page.jpg
2026-12-03 15:14:11 UTC  CROP  P36 P36_c01.jpg scan_box=218,2072,408,2256 size=700x678 on=M02
2026-12-03 15:14:11 UTC  CROP  P37 P37_c01.jpg scan_box=703,2044,1006,2217 size=700x400 on=M02
2026-12-03 15:14:12 UTC  CROP  P38 P38_c01.jpg scan_box=951,1970,1120,2102 size=700x547 on=M02
2026-12-03 15:14:38 UTC  CROP  P15 P15_c02.jpg scan_box=918,1533,1014,1635 size=659x700 on=M01
2026-12-03 15:16:13 UTC  READINGS  places=23 letters=23 seen_sha256=7dfea69f73187e30530fc03eb936dea0bfc91cdaecea602f61f88d5597b1f6b9
2026-12-03 15:18:58 UTC  CROP  X01 X01_c01.jpg scan_box=1089,995,1403,1103 size=700x241 on=G02
2026-12-03 15:21:22 UTC  APPLY  places=23 changed=7 page_sha256=9da119fe533f22493947371473e2c470538083034cd7be68c0e8bae3013c2836 answers_sha256=bb473cac5416e15ea9419ecff32a17af5a67fe412616d3b642072fb4f022bf67 unknown_commands=0
2026-12-03 15:21:22 UTC  DONE  all conditions hold
```
