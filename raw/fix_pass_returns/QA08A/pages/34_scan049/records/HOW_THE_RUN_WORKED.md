# How the run worked: QA08A_34_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_049

Page: cote 34, scan 49. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 12:41:59 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=0
2026-12-01 12:42:23 UTC  CROP  P01 P01_c01.jpg scan_box=973,26,1062,86 size=700x472
2026-12-01 12:42:24 UTC  CROP  P04 P04_c01.jpg scan_box=609,150,762,218 size=700x311
2026-12-01 12:42:24 UTC  CROP  P05 P05_c01.jpg scan_box=886,232,1134,293 size=700x172
2026-12-01 12:42:25 UTC  CROP  P09 P09_c01.jpg scan_box=511,392,737,449 size=700x177
2026-12-01 12:42:25 UTC  CROP  P10 P10_c01.jpg scan_box=409,455,509,514 size=700x413
2026-12-01 12:42:26 UTC  CROP  P13 P13_c01.jpg scan_box=497,597,807,678 size=700x183 on=G03
2026-12-01 12:42:26 UTC  CROP  P13 P13_c02.jpg scan_box=803,585,1102,674 size=700x208 on=G03
2026-12-01 12:42:27 UTC  CROP  P13 P13_c03.jpg scan_box=1116,582,1333,663 size=700x261 on=G03
2026-12-01 12:42:43 UTC  CROP  P13 P13_c04.jpg scan_box=1311,582,1542,677 size=700x288 on=G03
2026-12-01 12:42:43 UTC  CROP  P13 P13_c05.jpg scan_box=1443,578,1621,672 size=700x370 on=G03
2026-12-01 12:42:44 UTC  CROP  P14 P14_c01.jpg scan_box=213,651,913,796 size=700x145 on=page.jpg
2026-12-01 12:42:44 UTC  CROP  P14 P14_c02.jpg scan_box=852,700,1640,792 size=700x82 on=page.jpg
2026-12-01 12:42:45 UTC  CROP  P14 P14_c03.jpg scan_box=232,769,951,933 size=700x160 on=page.jpg
2026-12-01 12:42:45 UTC  CROP  P14 P14_c04.jpg scan_box=932,788,1621,898 size=700x112 on=page.jpg
2026-12-01 12:42:46 UTC  CROP  P14 P14_c05.jpg scan_box=277,906,830,1001 size=700x120 on=page.jpg
2026-12-01 12:42:55 UTC  CROP  P15 P15_c01.jpg scan_box=634,983,764,1048 size=700x350
2026-12-01 12:42:55 UTC  CROP  P16 P16_c01.jpg scan_box=280,1061,389,1139 size=700x501
2026-12-01 12:42:56 UTC  CROP  P19 P19_c01.jpg scan_box=831,1164,941,1244 size=700x509
2026-12-01 12:42:56 UTC  CROP  P23 P23_c01.jpg scan_box=1339,1298,1522,1431 size=700x509 on=page.jpg
2026-12-01 12:42:57 UTC  CROP  P23 P23_c02.jpg scan_box=1484,1294,1678,1435 size=700x509 on=page.jpg
2026-12-01 12:42:57 UTC  CROP  P25 P25_c01.jpg scan_box=262,1473,929,1645 size=700x181 on=page.jpg
2026-12-01 12:42:58 UTC  CROP  P25 P25_c02.jpg scan_box=909,1442,1659,1641 size=700x186 on=page.jpg
2026-12-01 12:43:09 UTC  CROP  P25 P25_c03.jpg scan_box=270,1602,959,1774 size=700x175 on=page.jpg
2026-12-01 12:43:09 UTC  CROP  P25 P25_c04.jpg scan_box=943,1598,1640,1774 size=700x177 on=page.jpg
2026-12-01 12:43:10 UTC  CROP  P25 P25_c05.jpg scan_box=285,1747,974,1926 size=700x182 on=page.jpg
2026-12-01 12:43:11 UTC  CROP  P25 P25_c06.jpg scan_box=932,1739,1652,1934 size=700x190 on=page.jpg
2026-12-01 12:43:11 UTC  CROP  P25 P25_c07.jpg scan_box=293,1899,1005,2094 size=700x192 on=page.jpg
2026-12-01 12:43:11 UTC  CROP  P25 P25_c08.jpg scan_box=928,1892,1652,2079 size=700x181 on=page.jpg
2026-12-01 12:43:12 UTC  CROP  P13 P13_c06.jpg scan_box=497,597,597,672 size=700x525 on=G03
2026-12-01 12:43:27 UTC  CROP  P25 P25_c09.jpg scan_box=772,1865,1077,1945 size=700x184 on=page.jpg
2026-12-01 12:43:28 UTC  CROP  P25 P25_c10.jpg scan_box=1012,1941,1222,2033 size=700x307 on=page.jpg
2026-12-01 12:43:28 UTC  CROP  P25 P25_c11.jpg scan_box=951,1461,1214,1542 size=700x216 on=page.jpg
2026-12-01 12:43:29 UTC  CROP  P21 P21_c01.jpg scan_box=447,1353,672,1434 size=700x252
2026-12-01 12:43:30 UTC  CROP  P22 P22_c01.jpg scan_box=1033,1353,1318,1428 size=700x184
2026-12-01 12:43:30 UTC  CROP  P20 P20_c01.jpg scan_box=926,1282,1205,1351 size=700x173
2026-12-01 12:43:30 UTC  CROP  P15 P15_c02.jpg scan_box=752,955,938,1058 size=700x388
2026-12-01 12:44:08 UTC  READINGS  places=25 letters=44 seen_sha256=c6f1a9108403bf613b020d248f68b9cba9f9ef9d5b1f0da80483972361bbf939
2026-12-01 12:44:34 UTC  CROP  P13 P13_c07.jpg scan_box=1534,589,1654,674 size=700x496 on=G03
2026-12-01 12:44:35 UTC  CROP  P17 P17_c01.jpg scan_box=269,1149,450,1230 size=700x313
2026-12-01 12:44:35 UTC  CROP  P20 P20_c02.jpg scan_box=926,1282,1108,1361 size=700x304
2026-12-01 12:44:36 UTC  CROP  P21 P21_c02.jpg scan_box=268,1352,446,1451 size=700x389
2026-12-01 12:44:36 UTC  CROP  P25 P25_c12.jpg scan_box=1175,1933,1568,2048 size=700x205 on=page.jpg
2026-12-01 12:44:37 UTC  CROP  P25 P25_c13.jpg scan_box=928,1823,1290,1896 size=700x141 on=page.jpg
2026-12-01 12:44:37 UTC  CROP  P14 P14_c06.jpg scan_box=342,826,643,910 size=700x195 on=page.jpg
2026-12-01 12:45:35 UTC  APPLY  places=25 changed=5 page_sha256=a25e5ae04708188b831a0d20111fde47417d6f4b271fb8ecc199bd09362d2e20 answers_sha256=016fb3121a097735e0e81edf970ea9ad5ffe0f5ed9db35d852c38844aae94d8a unknown_commands=0
2026-12-01 12:45:58 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
