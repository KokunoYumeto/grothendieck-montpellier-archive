# How the run worked: Q156x7_11_156-7_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_11_156-7_063

Page: cote 156-7, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:05:05 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=26
2026-12-03 12:06:43 UTC  CROP  P01 P01_c01.jpg scan_box=457,140,644,212 size=700x270
2026-12-03 12:06:44 UTC  CROP  P02 P02_c01.jpg scan_box=579,197,691,256 size=700x369
2026-12-03 12:06:44 UTC  CROP  P03 P03_c01.jpg scan_box=1324,246,1464,348 size=700x510
2026-12-03 12:06:44 UTC  CROP  P03 P03_c02.jpg scan_box=1491,238,1625,339 size=700x528
2026-12-03 12:06:44 UTC  CROP  P04 P04_c01.jpg scan_box=289,355,394,409 size=700x360
2026-12-03 12:06:44 UTC  CROP  P05 P05_c01.jpg scan_box=419,501,606,581 size=700x299
2026-12-03 12:06:44 UTC  CROP  P06 P06_c01.jpg scan_box=1164,580,1346,663 size=700x319
2026-12-03 12:06:44 UTC  CROP  P07 P07_c01.jpg scan_box=500,758,692,834 size=700x277
2026-12-03 12:06:45 UTC  CROP  P08 P08_c01.jpg scan_box=429,861,557,927 size=700x361
2026-12-03 12:06:45 UTC  CROP  P09 P09_c01.jpg scan_box=1401,862,1673,950 size=700x226 on=G04
2026-12-03 12:06:45 UTC  CROP  P10 P10_c01.jpg scan_box=462,972,547,1048 size=700x626 on=G04
2026-12-03 12:06:45 UTC  CROP  P11 P11_c01.jpg scan_box=626,928,1047,1033 size=700x175 on=G04
2026-12-03 12:06:45 UTC  CROP  P12 P12_c01.jpg scan_box=1083,932,1246,1011 size=700x339 on=G04
2026-12-03 12:06:45 UTC  CROP  P14 P14_c01.jpg scan_box=416,1038,908,1126 size=700x125
2026-12-03 12:06:45 UTC  CROP  P15 P15_c01.jpg scan_box=437,1103,985,1204 size=700x129
2026-12-03 12:06:46 UTC  CROP  P17 P17_c01.jpg scan_box=424,1150,1027,1280 size=700x151
2026-12-03 12:06:46 UTC  CROP  P19 P19_c01.jpg scan_box=950,1356,1094,1422 size=700x321 on=G05
2026-12-03 12:06:46 UTC  CROP  P20 P20_c01.jpg scan_box=1491,1359,1664,1447 size=700x356
2026-12-03 12:06:46 UTC  CROP  P20 P20_c02.jpg scan_box=245,1468,558,1584 size=700x259
2026-12-03 12:06:46 UTC  CROP  P21 P21_c01.jpg scan_box=727,1640,1160,1727 size=700x141
2026-12-03 12:06:46 UTC  CROP  P21 P21_c02.jpg scan_box=1288,1616,1655,1728 size=700x214
2026-12-03 12:06:46 UTC  CROP  P22 P22_c01.jpg scan_box=289,1747,911,1866 size=700x134
2026-12-03 12:06:47 UTC  CROP  P24 P24_c01.jpg scan_box=658,1901,1044,2017 size=700x210
2026-12-03 12:06:47 UTC  CROP  P25 P25_c01.jpg scan_box=902,2046,1210,2137 size=700x207
2026-12-03 12:06:47 UTC  CROP  P26 P26_c01.jpg scan_box=622,2266,790,2343 size=700x321
2026-12-03 12:06:47 UTC  CROP  P27 P27_c01.jpg scan_box=1116,319,1639,686 size=700x491
2026-12-03 12:07:55 UTC  READINGS  places=23 letters=44 seen_sha256=c19b3887bc8b398ff8f596a9592a2fee597b27f0a48f46d90332c9110b40e654
2026-12-03 12:10:31 UTC  CROP  P27 P27_c02.jpg scan_box=1333,247,1459,347 size=700x556 on=G01
2026-12-03 12:10:31 UTC  CROP  P27 P27_c03.jpg scan_box=1256,347,1437,424 size=700x298 on=G01
2026-12-03 12:10:31 UTC  CROP  P19 P19_c02.jpg scan_box=296,2149,395,2221 size=700x509 on=G06
2026-12-03 12:10:32 UTC  CROP  X01 X01_c01.jpg scan_box=746,920,851,1017 size=700x647 on=G03
2026-12-03 12:12:08 UTC  APPLY  places=23 changed=9 page_sha256=dee1eb8ccd85b9cd8ecc17c7a2b3299e368f8d787a6f883e7461d76caae4b16b answers_sha256=65720a739a413a379367ba1ab9cc3a594ed1ab4a8709abe2436245e9520378d5 unknown_commands=0
2026-12-03 12:12:08 UTC  DONE  all conditions hold
2026-12-03 12:27:45 UTC  APPLY  places=23 changed=9 page_sha256=b72a1bf408d1e0a3623e6837dc5b89d00ba837d92763e59d8022764861a81ea0 answers_sha256=a8e4c5d36ea64cac80c7dc25d045b22b7ffc4b9bfd07120469401a80f648ed5d unknown_commands=0
2026-12-03 12:27:45 UTC  DONE  all conditions hold
2026-12-03 12:29:46 UTC  DONE  all conditions hold
```
