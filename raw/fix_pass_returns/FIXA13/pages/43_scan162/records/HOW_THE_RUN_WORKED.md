# How the run worked: FIXA13_43_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_162

Page: cote 43, scan 162. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:12:52 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=10
2026-12-01 11:14:49 UTC  CROP  P01 P01_c01.jpg scan_box=947,102,1116,182 size=700x331
2026-12-01 11:14:50 UTC  CROP  P02 P02_c01.jpg scan_box=462,185,637,262 size=700x308
2026-12-01 11:14:50 UTC  CROP  P03 P03_c01.jpg scan_box=1139,188,1371,267 size=700x238
2026-12-01 11:14:51 UTC  CROP  P04 P04_c01.jpg scan_box=1550,420,1612,624 size=213x700 on=G02
2026-12-01 11:14:52 UTC  CROP  P05 P05_c01.jpg scan_box=1537,833,1629,1094 size=247x700 on=G02
2026-12-01 11:14:53 UTC  CROP  P06 P06_c01.jpg scan_box=1405,428,1485,828 size=140x700 on=G02
2026-12-01 11:14:53 UTC  CROP  P06 P06_c02.jpg scan_box=1404,819,1478,1191 size=139x700 on=G02
2026-12-01 11:14:53 UTC  CROP  P06 P06_c03.jpg scan_box=1217,465,1390,814 size=347x700 on=G02
2026-12-01 11:14:55 UTC  CROP  P06 P06_c04.jpg scan_box=1234,1382,1477,1769 size=440x700 on=G04
2026-12-01 11:15:14 UTC  CROP  P07 P07_c01.jpg scan_box=878,491,974,959 size=144x700 on=G02
2026-12-01 11:15:15 UTC  CROP  P08 P08_c01.jpg scan_box=886,887,1016,1396 size=179x700 on=G03
2026-12-01 11:15:16 UTC  CROP  P09 P09_c01.jpg scan_box=877,1721,1080,2044 size=440x700 on=G04
2026-12-01 11:15:17 UTC  CROP  P10 P10_c01.jpg scan_box=349,1416,565,1769 size=428x700 on=G04
2026-12-01 11:15:17 UTC  CROP  P10 P10_c02.jpg scan_box=174,773,283,1288 size=148x700 on=G04
2026-12-01 11:15:17 UTC  CROP  P10 P10_c03.jpg scan_box=13,1406,279,1725 size=584x700 on=G04
2026-12-01 11:15:20 UTC  CROP  P10 P10_c04.jpg scan_box=537,793,749,1184 size=380x700 on=G02
2026-12-01 11:15:20 UTC  CROP  P10 P10_c05.jpg scan_box=362,790,540,1190 size=312x700 on=G02
2026-12-01 11:15:43 UTC  CROP  P11 P11_c01.jpg scan_box=279,237,379,360 size=569x700 on=page.jpg
2026-12-01 11:15:43 UTC  CROP  P11 P11_c02.jpg scan_box=175,298,509,379 size=700x170 on=page.jpg
2026-12-01 11:15:44 UTC  CROP  P12 P12_c01.jpg scan_box=394,1809,497,2134 size=222x700 on=page.jpg
2026-12-01 11:15:45 UTC  CROP  P13 P13_c01.jpg scan_box=198,1755,386,2150 size=333x700 on=page.jpg
2026-12-01 11:15:46 UTC  CROP  P10 P10_c06.jpg scan_box=62,1066,155,1260 size=336x700 on=G04
2026-12-01 11:15:46 UTC  CROP  P10 P10_c07.jpg scan_box=453,1535,553,1763 size=307x700 on=G04
2026-12-01 11:15:47 UTC  CROP  P10 P10_c08.jpg scan_box=349,1535,448,1769 size=296x700 on=G04
2026-12-01 11:15:47 UTC  CROP  P10 P10_c09.jpg scan_box=561,1535,843,1697 size=700x402 on=G04
2026-12-01 11:16:03 UTC  CROP  P10 P10_c10.jpg scan_box=140,806,251,1277 size=165x700 on=G03
2026-12-01 11:16:04 UTC  CROP  P10 P10_c11.jpg scan_box=11,1413,158,1693 size=368x700 on=G04
2026-12-01 11:16:04 UTC  CROP  P10 P10_c12.jpg scan_box=349,1408,575,1563 size=700x480 on=G04
2026-12-01 11:16:06 UTC  CROP  P08 P08_c02.jpg scan_box=899,1275,967,1400 size=381x700 on=G03
2026-12-01 11:16:06 UTC  CROP  P06 P06_c05.jpg scan_box=1216,823,1299,980 size=370x700 on=G03
2026-12-01 11:16:07 UTC  CROP  P10 P10_c13.jpg scan_box=60,376,241,789 size=307x700 on=G02
2026-12-01 11:17:14 UTC  READINGS  places=13 letters=21 seen_sha256=dd2a61176f4117c621638c7f7c82f7283d4dabf9bc1d737ca39e69b98d7a34aa
2026-12-01 11:17:26 UTC  CROP  P13 P13_c02.jpg scan_box=252,1855,333,2077 size=255x700 on=page.jpg
2026-12-01 11:17:27 UTC  CROP  P05 P05_c02.jpg scan_box=1569,890,1626,948 size=688x700 on=G02
2026-12-01 11:17:28 UTC  CROP  P06 P06_c06.jpg scan_box=1412,717,1490,839 size=448x700 on=G03
2026-12-01 11:17:29 UTC  CROP  P10 P10_c14.jpg scan_box=13,1541,94,1687 size=388x700 on=G04
2026-12-01 11:18:42 UTC  APPLY  places=13 changed=7 page_sha256=fa6c1d817f30d6c2b02ae0a9c1cada00d4186d85769732e2b8895e3d196e2fce answers_sha256=c459ef544a1e0cc9aba0858ffc63d596811d110512e9dab8a0e5d736a34538c2 unknown_commands=0
2026-12-01 11:19:15 UTC  DONE  all conditions hold
2026-12-01 11:25:42 UTC  DONE  all conditions hold
```
