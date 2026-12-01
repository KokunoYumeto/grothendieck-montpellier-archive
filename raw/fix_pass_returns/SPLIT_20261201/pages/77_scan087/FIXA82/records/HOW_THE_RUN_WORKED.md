# How the run worked: FIXA82_77_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA82_77_087

Page: cote 77, scan 87. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:11:37 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=16
2026-12-01 15:11:59 UTC  CROP  P01 P01_c01.jpg scan_box=183,299,520,379 size=700x166
2026-12-01 15:11:59 UTC  CROP  P01 P01_c02.jpg scan_box=604,300,703,374 size=700x523
2026-12-01 15:11:59 UTC  CROP  P02 P02_c01.jpg scan_box=209,402,480,486 size=700x217
2026-12-01 15:11:59 UTC  CROP  P02 P02_c02.jpg scan_box=398,477,513,578 size=700x615
2026-12-01 15:11:59 UTC  CROP  P02 P02_c03.jpg scan_box=732,405,955,492 size=700x273
2026-12-01 15:11:59 UTC  CROP  P03 P03_c01.jpg scan_box=126,603,201,841 size=221x700
2026-12-01 15:11:59 UTC  CROP  P03 P03_c02.jpg scan_box=553,684,686,847 size=571x700
2026-12-01 15:11:59 UTC  CROP  P03 P03_c03.jpg scan_box=707,703,829,845 size=601x700
2026-12-01 15:12:00 UTC  CROP  P04 P04_c01.jpg scan_box=1042,572,1175,680 size=700x568
2026-12-01 15:12:00 UTC  CROP  P04 P04_c02.jpg scan_box=1351,576,1469,673 size=700x575
2026-12-01 15:12:00 UTC  CROP  P04 P04_c03.jpg scan_box=1032,688,1318,841 size=700x374
2026-12-01 15:12:00 UTC  CROP  P05 P05_c01.jpg scan_box=257,887,392,973 size=700x446
2026-12-01 15:12:00 UTC  CROP  P05 P05_c02.jpg scan_box=820,873,956,976 size=700x530
2026-12-01 15:12:00 UTC  CROP  P06 P06_c01.jpg scan_box=1060,1062,1374,1157 size=700x212
2026-12-01 15:12:00 UTC  CROP  P06 P06_c02.jpg scan_box=1334,1126,1478,1219 size=700x452
2026-12-01 15:12:00 UTC  CROP  P07 P07_c01.jpg scan_box=917,1260,1054,1401 size=680x700
2026-12-01 15:12:00 UTC  CROP  P08 P08_c01.jpg scan_box=207,1304,507,1401 size=700x226
2026-12-01 15:12:00 UTC  CROP  P09 P09_c01.jpg scan_box=630,1448,789,1611 size=683x700
2026-12-01 15:12:00 UTC  CROP  P10 P10_c01.jpg scan_box=372,1551,493,1799 size=342x700
2026-12-01 15:12:00 UTC  CROP  P11 P11_c01.jpg scan_box=1146,1640,1418,1767 size=700x327
2026-12-01 15:12:00 UTC  CROP  P12 P12_c01.jpg scan_box=996,1796,1182,1898 size=700x384
2026-12-01 15:12:00 UTC  CROP  P13 P13_c01.jpg scan_box=1487,1793,1571,1864 size=700x592
2026-12-01 15:12:00 UTC  CROP  P15 P15_c01.jpg scan_box=978,1908,1147,1978 size=700x290
2026-12-01 15:12:00 UTC  CROP  P16 P16_c01.jpg scan_box=1335,1974,1540,2040 size=700x225
2026-12-01 15:12:01 UTC  CROP  P17 P17_c01.jpg scan_box=851,2088,1093,2233 size=700x419
2026-12-01 15:12:01 UTC  CROP  P17 P17_c02.jpg scan_box=735,2100,796,2174 size=577x700
2026-12-01 15:12:17 UTC  CROP  P03 P03_c04.jpg scan_box=616,733,747,817 size=700x449
2026-12-01 15:12:17 UTC  CROP  P04 P04_c04.jpg scan_box=1145,711,1325,834 size=700x478
2026-12-01 15:12:17 UTC  CROP  P06 P06_c03.jpg scan_box=1240,1058,1344,1163 size=693x700
2026-12-01 15:12:17 UTC  CROP  P07 P07_c02.jpg scan_box=1091,1427,1265,1498 size=700x286
2026-12-01 15:12:17 UTC  CROP  P10 P10_c02.jpg scan_box=268,1685,339,1783 size=507x700
2026-12-01 15:12:17 UTC  CROP  P10 P10_c03.jpg scan_box=445,1623,515,1700 size=636x700
2026-12-01 15:12:17 UTC  CROP  P15 P15_c02.jpg scan_box=1199,1893,1441,1980 size=700x252
2026-12-01 15:12:17 UTC  CROP  P16 P16_c02.jpg scan_box=996,1970,1517,2049 size=700x106
2026-12-01 15:12:49 UTC  READINGS  places=16 letters=27 seen_sha256=7ed11eb8984a6810d1ee731d4c1aea929d7e31775523745e0ef839dd49d94740
2026-12-01 15:13:58 UTC  APPLY  places=16 changed=8 page_sha256=36fee57b45c824cd2fe7d3ef6818952c987920cd6e79f464b88cbfe5b81b2355 answers_sha256=1e4aa1b1e15124d42f8c58a27e4643c7a070677652759e0df8ef6be94e9e1bae unknown_commands=0
2026-12-01 15:13:59 UTC  DONE  all conditions hold
2026-12-01 15:39:21 UTC  DONE  all conditions hold
```
