# How the run worked: FIXA32_79_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_026

Page: cote 79, scan 26. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:38 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=13
2026-12-01 15:10:02 UTC  CROP  P01 P01_c01.jpg scan_box=436,53,564,169 size=700x634
2026-12-01 15:10:02 UTC  CROP  P01 P01_c02.jpg scan_box=639,70,900,165 size=700x255
2026-12-01 15:10:02 UTC  CROP  P01 P01_c03.jpg scan_box=979,53,1115,153 size=700x515
2026-12-01 15:10:03 UTC  CROP  P01 P01_c04.jpg scan_box=642,174,1203,250 size=700x95
2026-12-01 15:10:03 UTC  CROP  P02 P02_c01.jpg scan_box=608,461,898,567 size=700x256
2026-12-01 15:10:03 UTC  CROP  P02 P02_c02.jpg scan_box=1030,434,1541,540 size=700x145
2026-12-01 15:10:03 UTC  CROP  P03 P03_c01.jpg scan_box=501,735,941,847 size=700x178
2026-12-01 15:10:03 UTC  CROP  P03 P03_c02.jpg scan_box=511,852,952,959 size=700x170
2026-12-01 15:10:03 UTC  CROP  P03 P03_c03.jpg scan_box=512,982,968,1083 size=700x155
2026-12-01 15:10:03 UTC  CROP  P04 P04_c01.jpg scan_box=524,1239,1110,1324 size=700x102 on=G03
2026-12-01 15:10:03 UTC  CROP  P04 P04_c02.jpg scan_box=1175,1152,1659,1314 size=700x234 on=G03
2026-12-01 15:10:03 UTC  CROP  P04 P04_c03.jpg scan_box=789,1348,1048,1466 size=700x319 on=G03
2026-12-01 15:10:03 UTC  CROP  P05 P05_c01.jpg scan_box=504,1557,1182,1714 size=700x162 on=G04
2026-12-01 15:10:03 UTC  CROP  P05 P05_c02.jpg scan_box=1217,1540,1556,1669 size=700x266 on=G04
2026-12-01 15:10:03 UTC  CROP  P06 P06_c01.jpg scan_box=1026,1760,1199,1859 size=700x401 on=G04
2026-12-01 15:10:03 UTC  CROP  P07 P07_c01.jpg scan_box=500,1861,1165,1996 size=700x142
2026-12-01 15:10:03 UTC  CROP  P07 P07_c02.jpg scan_box=1158,1811,1577,1925 size=700x190
2026-12-01 15:10:03 UTC  CROP  P08 P08_c01.jpg scan_box=1236,1889,1636,2021 size=700x231 on=G05
2026-12-01 15:10:03 UTC  CROP  P09 P09_c01.jpg scan_box=691,2110,798,2197 size=700x569
2026-12-01 15:10:03 UTC  CROP  P10 P10_c01.jpg scan_box=655,2166,1379,2255 size=700x86
2026-12-01 15:10:03 UTC  CROP  P11 P11_c01.jpg scan_box=677,2254,1446,2312 size=700x53
2026-12-01 15:10:04 UTC  CROP  P12 P12_c01.jpg scan_box=683,2299,1477,2356 size=700x50
2026-12-01 15:10:04 UTC  CROP  P13 P13_c01.jpg scan_box=243,2234,412,2342 size=700x447
2026-12-01 15:10:04 UTC  CROP  P14 P14_c01.jpg scan_box=23,862,310,1019 size=700x383 on=G02
2026-12-01 15:10:04 UTC  CROP  P14 P14_c02.jpg scan_box=48,914,444,1142 size=700x403 on=G02
2026-12-01 15:10:04 UTC  CROP  P14 P14_c03.jpg scan_box=12,1255,254,1455 size=700x579 on=G03
2026-12-01 15:10:04 UTC  CROP  P15 P15_c01.jpg scan_box=1030,821,1539,977 size=700x215 on=G02
2026-12-01 15:10:04 UTC  CROP  P15 P15_c02.jpg scan_box=1096,980,1564,1104 size=700x185 on=G02
2026-12-01 15:10:25 UTC  CROP  P14 P14_c04.jpg scan_box=3,733,470,1454 size=453x700 on=page.jpg
2026-12-01 15:10:25 UTC  CROP  P03 P03_c04.jpg scan_box=859,739,946,834 size=641x700
2026-12-01 15:10:25 UTC  CROP  P03 P03_c05.jpg scan_box=857,851,952,930 size=700x582
2026-12-01 15:10:25 UTC  CROP  P05 P05_c03.jpg scan_box=1320,1540,1409,1672 size=472x700 on=G04
2026-12-01 15:10:25 UTC  CROP  P07 P07_c03.jpg scan_box=740,1865,1103,1975 size=700x212 on=G05
2026-12-01 15:10:25 UTC  CROP  P13 P13_c02.jpg scan_box=255,2215,347,2331 size=555x700 on=page.jpg
2026-12-01 15:11:06 UTC  READINGS  places=15 letters=28 seen_sha256=9e89e90a4d3eeda96753ed44072e326f400699769b3592b43f84da3c64be08fa
2026-12-01 15:12:23 UTC  APPLY-STOPPED  rows P09 and P10 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 15:12:47 UTC  APPLY  places=15 changed=4 page_sha256=a0e01fc73a1d1af49f9f0ed2e190a24783dc8a0454a7bb483150eee0a0077998 answers_sha256=2bebce799b2fddd4bf9769f3055ed294072691d22fde967565ee958844aa5ed9 unknown_commands=0
2026-12-01 15:13:11 UTC  DONE  all conditions hold
2026-12-01 15:33:16 UTC  DONE  all conditions hold
```
