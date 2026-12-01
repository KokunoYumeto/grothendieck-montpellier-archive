# How the run worked: FIXA32_79_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_027

Page: cote 79, scan 27. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:13:13 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=5
2026-12-01 15:13:30 UTC  CROP  P01 P01_c01.jpg scan_box=598,32,898,275 size=700x567
2026-12-01 15:13:30 UTC  CROP  P01 P01_c02.jpg scan_box=934,40,1113,264 size=559x700
2026-12-01 15:13:30 UTC  CROP  P03 P03_c01.jpg scan_box=260,1122,463,1224 size=700x352
2026-12-01 15:13:30 UTC  CROP  P04 P04_c01.jpg scan_box=139,1281,339,1445 size=700x574 on=page.jpg
2026-12-01 15:13:30 UTC  CROP  P06 P06_c01.jpg scan_box=1133,1628,1662,1736 size=700x143
2026-12-01 15:13:30 UTC  CROP  P07 P07_c01.jpg scan_box=524,1790,768,1956 size=700x476
2026-12-01 15:13:30 UTC  CROP  P07 P07_c02.jpg scan_box=777,1804,1082,1908 size=700x239
2026-12-01 15:13:30 UTC  CROP  P07 P07_c03.jpg scan_box=1103,1781,1456,1892 size=700x220
2026-12-01 15:13:30 UTC  CROP  P07 P07_c04.jpg scan_box=1459,1752,1658,1890 size=700x485
2026-12-01 15:13:30 UTC  CROP  P07 P07_c05.jpg scan_box=749,1904,926,2098 size=639x700
2026-12-01 15:13:30 UTC  CROP  P07 P07_c06.jpg scan_box=921,1895,1155,2103 size=700x622
2026-12-01 15:13:31 UTC  CROP  P07 P07_c07.jpg scan_box=1077,1892,1371,2104 size=700x505
2026-12-01 15:13:31 UTC  CROP  P08 P08_c01.jpg scan_box=454,2035,1105,2307 size=700x292 on=page.jpg
2026-12-01 15:13:49 UTC  CROP  P06 P06_c02.jpg scan_box=1373,1625,1655,1705 size=700x199
2026-12-01 15:13:49 UTC  CROP  P07 P07_c08.jpg scan_box=1481,1781,1656,1879 size=700x392
2026-12-01 15:13:49 UTC  CROP  P08 P08_c02.jpg scan_box=179,1273,327,1437 size=632x700 on=page.jpg
2026-12-01 15:14:11 UTC  READINGS  places=6 letters=11 seen_sha256=7c58df6fe4bdf136dccbd5a5513f0b80434cdc14ba9078a7f3e50ae141f72a35
2026-12-01 15:14:45 UTC  APPLY  places=6 changed=3 page_sha256=3181ebda5e0e45aae29d66e187b3dce33cc360caec6faa2a30f9cbfcb9887f10 answers_sha256=a589a68f58660b263385c12b8ec80658f407ee76161b22cbecf4d5bb313d7e9b unknown_commands=0
2026-12-01 15:15:04 UTC  DONE  all conditions hold
2026-12-01 15:33:17 UTC  DONE  all conditions hold
```
