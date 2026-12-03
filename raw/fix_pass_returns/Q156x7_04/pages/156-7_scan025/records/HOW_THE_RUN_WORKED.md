# How the run worked: Q156x7_04_156-7_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_04_156-7_025

Page: cote 156-7, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 09:28:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| PLAIN | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 20 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:14:56 UTC  PLACES  places=33 pictures=6 his=1 placed_by_map=30
2026-12-03 09:22:11 UTC  CROP  P01 P01_c01.jpg scan_box=662,27,766,100 size=700x491 on=page.jpg
2026-12-03 09:22:11 UTC  CROP  P02 P02_c01.jpg scan_box=1151,150,1388,233 size=700x245
2026-12-03 09:22:11 UTC  CROP  P04 P04_c01.jpg scan_box=465,315,785,382 size=700x147
2026-12-03 09:22:11 UTC  CROP  P05 P05_c01.jpg scan_box=952,314,1101,388 size=700x348
2026-12-03 09:22:11 UTC  CROP  P06 P06_c01.jpg scan_box=1438,372,1598,464 size=700x402
2026-12-03 09:22:12 UTC  CROP  P07 P07_c01.jpg scan_box=1319,485,1470,559 size=700x343
2026-12-03 09:22:12 UTC  CROP  P09 P09_c01.jpg scan_box=1103,566,1193,655 size=700x692
2026-12-03 09:22:12 UTC  CROP  P10 P10_c01.jpg scan_box=1181,576,1311,644 size=700x366
2026-12-03 09:22:12 UTC  CROP  P11 P11_c01.jpg scan_box=412,641,534,735 size=700x539
2026-12-03 09:22:12 UTC  CROP  P12 P12_c01.jpg scan_box=1115,799,1456,882 size=700x170
2026-12-03 09:22:12 UTC  CROP  P14 P14_c01.jpg scan_box=288,977,689,1046 size=700x120
2026-12-03 09:22:12 UTC  CROP  P15 P15_c01.jpg scan_box=306,1058,375,1111 size=700x538
2026-12-03 09:22:13 UTC  CROP  P16 P16_c01.jpg scan_box=651,1146,1261,1255 size=700x125
2026-12-03 09:22:13 UTC  CROP  P17 P17_c01.jpg scan_box=713,1362,837,1434 size=700x406
2026-12-03 09:22:13 UTC  CROP  P18 P18_c01.jpg scan_box=256,1446,693,1529 size=700x133
2026-12-03 09:22:13 UTC  CROP  P20 P20_c01.jpg scan_box=312,1605,814,1727 size=700x170
2026-12-03 09:22:13 UTC  CROP  P21 P21_c01.jpg scan_box=1212,1603,1297,1681 size=700x642
2026-12-03 09:22:13 UTC  CROP  P23 P23_c01.jpg scan_box=499,1709,602,1784 size=700x510
2026-12-03 09:22:14 UTC  CROP  P24 P24_c01.jpg scan_box=576,1716,682,1781 size=700x429
2026-12-03 09:22:14 UTC  CROP  P25 P25_c01.jpg scan_box=1364,1796,1468,1910 size=639x700
2026-12-03 09:22:14 UTC  CROP  P26 P26_c01.jpg scan_box=1466,1807,1544,1898 size=600x700
2026-12-03 09:22:14 UTC  CROP  P27 P27_c01.jpg scan_box=528,1924,692,1991 size=700x286
2026-12-03 09:22:14 UTC  CROP  P27 P27_c02.jpg scan_box=875,1912,1345,2044 size=700x197
2026-12-03 09:22:14 UTC  CROP  P28 P28_c01.jpg scan_box=1060,2037,1362,2145 size=700x250
2026-12-03 09:22:15 UTC  CROP  P29 P29_c01.jpg scan_box=455,2185,1006,2263 size=700x99
2026-12-03 09:22:15 UTC  CROP  P29 P29_c02.jpg scan_box=1003,2182,1275,2259 size=700x198
2026-12-03 09:22:15 UTC  CROP  P30 P30_c01.jpg scan_box=312,2249,757,2320 size=700x112
2026-12-03 09:22:15 UTC  CROP  P31 P31_c01.jpg scan_box=11,454,463,853 size=700x618
2026-12-03 09:22:15 UTC  CROP  P32 P32_c01.jpg scan_box=159,1140,662,1726 size=601x700
2026-12-03 09:22:15 UTC  CROP  P32 P32_c02.jpg scan_box=15,1642,467,2236 size=533x700
2026-12-03 09:22:15 UTC  CROP  P33 P33_c01.jpg scan_box=1367,1917,1675,2173 size=700x582
2026-12-03 09:22:16 UTC  CROP  P34 P34_c01.jpg scan_box=666,23,774,96 size=700x473
2026-12-03 09:23:52 UTC  READINGS  places=33 letters=61 seen_sha256=1a2d3de2f6e2e4701365ed389df57c85b9cfa9a7e072f698c59d4d9de23c934a
2026-12-03 09:25:16 UTC  CROP  P15 P15_c02.jpg scan_box=550,1048,673,1112 size=700x364
2026-12-03 09:25:16 UTC  CROP  P32 P32_c03.jpg scan_box=323,1486,514,1730 size=548x700
2026-12-03 09:25:16 UTC  CROP  P33 P33_c02.jpg scan_box=1403,2033,1683,2169 size=700x340
2026-12-03 09:25:16 UTC  CROP  X01 X01_c01.jpg scan_box=1259,869,1548,945 size=700x184 on=G03
2026-12-03 09:28:07 UTC  APPLY  places=33 changed=9 page_sha256=dd01b9f9e43d8e84e43b1d167692188d976d80b3fcf5b5941bf872993334430a answers_sha256=1ba63521994b33d97e5e780804d66cd4b98d5f1d4a842a30b73858920b4dad94 unknown_commands=0
2026-12-03 09:28:07 UTC  DONE  all conditions hold
```
