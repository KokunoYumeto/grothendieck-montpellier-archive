# How the run worked: Q156x8_20_156-8_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_20_156-8_102

Page: cote 156-8, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 12:47:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:40:29 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=31
2026-12-03 12:41:38 UTC  CROP  P02 P02_c01.jpg scan_box=825,89,889,162 size=614x700
2026-12-03 12:41:38 UTC  CROP  P03 P03_c01.jpg scan_box=904,94,957,161 size=554x700
2026-12-03 12:41:39 UTC  CROP  P05 P05_c01.jpg scan_box=1492,187,1567,266 size=665x700
2026-12-03 12:41:39 UTC  CROP  P07 P07_c01.jpg scan_box=1461,276,1540,361 size=651x700
2026-12-03 12:41:39 UTC  CROP  P08 P08_c01.jpg scan_box=266,458,453,534 size=700x284
2026-12-03 12:41:40 UTC  CROP  P09 P09_c01.jpg scan_box=484,557,832,655 size=700x197
2026-12-03 12:41:40 UTC  CROP  P11 P11_c01.jpg scan_box=249,677,406,763 size=700x383
2026-12-03 12:41:41 UTC  CROP  P12 P12_c01.jpg scan_box=1308,749,1514,840 size=700x309
2026-12-03 12:41:41 UTC  CROP  P15 P15_c01.jpg scan_box=807,967,895,1048 size=700x644
2026-12-03 12:41:42 UTC  CROP  P16 P16_c01.jpg scan_box=922,955,1401,1072 size=700x171
2026-12-03 12:41:42 UTC  CROP  P17 P17_c01.jpg scan_box=585,1065,965,1174 size=700x201
2026-12-03 12:41:42 UTC  CROP  P18 P18_c01.jpg scan_box=453,1184,559,1271 size=700x575
2026-12-03 12:41:43 UTC  CROP  P19 P19_c01.jpg scan_box=1282,1175,1411,1270 size=700x516
2026-12-03 12:41:44 UTC  CROP  P21 P21_c01.jpg scan_box=1173,1288,1277,1369 size=700x545
2026-12-03 12:41:44 UTC  CROP  P23 P23_c01.jpg scan_box=285,1404,464,1482 size=700x305
2026-12-03 12:41:45 UTC  CROP  P25 P25_c01.jpg scan_box=298,1634,820,1734 size=700x134
2026-12-03 12:41:45 UTC  CROP  P25 P25_c02.jpg scan_box=1437,1499,1570,1583 size=700x442
2026-12-03 12:41:45 UTC  CROP  P26 P26_c01.jpg scan_box=1403,1894,1647,1986 size=700x264
2026-12-03 12:41:46 UTC  CROP  P29 P29_c01.jpg scan_box=1243,2284,1509,2330 size=700x121
2026-12-03 12:41:46 UTC  CROP  P30 P30_c01.jpg scan_box=1496,2259,1665,2337 size=700x323
2026-12-03 12:41:47 UTC  CROP  P31 P31_c01.jpg scan_box=1286,2315,1449,2355 size=700x172
2026-12-03 12:43:35 UTC  READINGS  places=20 letters=37 seen_sha256=211156c56ef41d20305e1621974bf1f02ec4d5c84a1476c527cc633a454f5902
2026-12-03 12:44:50 UTC  CROP  P23 P23_c02.jpg scan_box=1465,1271,1621,1353 size=700x368
2026-12-03 12:47:38 UTC  APPLY  places=20 changed=14 page_sha256=1a442b15d699e2bb6b7bc9b5898f91750aca4403526d14257a312719696ae52b answers_sha256=e0fe3f1ac229cfecd3987246f9a83e52eba783b8970b87fd85169c02e236212a unknown_commands=0
2026-12-03 12:47:38 UTC  DONE  all conditions hold
```
