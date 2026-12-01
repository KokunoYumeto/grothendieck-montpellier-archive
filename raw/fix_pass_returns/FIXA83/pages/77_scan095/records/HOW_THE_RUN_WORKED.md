# How the run worked: FIXA83_77_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_095

Page: cote 77, scan 95. Written by tools/done.py from out/progress.log, 2026-12-01 10:56:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 4 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:53:56 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=0
2026-12-01 10:54:18 UTC  CROP  P01 P01_c01.jpg scan_box=312,68,483,169 size=700x413
2026-12-01 10:54:18 UTC  CROP  P01 P01_c02.jpg scan_box=989,64,1183,167 size=700x372
2026-12-01 10:54:19 UTC  CROP  P02 P02_c01.jpg scan_box=183,198,449,274 size=700x200
2026-12-01 10:54:19 UTC  CROP  P03 P03_c01.jpg scan_box=389,264,684,376 size=700x266
2026-12-01 10:54:20 UTC  CROP  P03 P03_c02.jpg scan_box=986,253,1183,335 size=700x291
2026-12-01 10:54:20 UTC  CROP  P04 P04_c01.jpg scan_box=664,412,987,513 size=700x219
2026-12-01 10:54:21 UTC  CROP  P05 P05_c01.jpg scan_box=566,756,975,882 size=700x216
2026-12-01 10:54:21 UTC  CROP  P05 P05_c02.jpg scan_box=595,890,740,1007 size=700x565 on=G03
2026-12-01 10:54:21 UTC  CROP  P06 P06_c01.jpg scan_box=234,1068,511,1170 size=700x258 on=G03
2026-12-01 10:54:22 UTC  CROP  P07 P07_c01.jpg scan_box=494,978,854,1130 size=700x296
2026-12-01 10:54:22 UTC  CROP  P07 P07_c02.jpg scan_box=833,981,1147,1083 size=700x227
2026-12-01 10:54:24 UTC  CROP  P08 P08_c01.jpg scan_box=237,1201,697,1298 size=700x148 on=G04
2026-12-01 10:54:24 UTC  CROP  P09 P09_c01.jpg scan_box=629,1432,996,1573 size=700x269
2026-12-01 10:54:25 UTC  CROP  P10 P10_c01.jpg scan_box=1235,1429,1640,1543 size=700x197
2026-12-01 10:54:25 UTC  CROP  P11 P11_c01.jpg scan_box=926,1617,1303,1688 size=700x132
2026-12-01 10:54:45 UTC  CROP  P12 P12_c01.jpg scan_box=719,1790,789,1910 size=408x700
2026-12-01 10:54:45 UTC  CROP  P13 P13_c01.jpg scan_box=1306,1762,1432,1900 size=639x700
2026-12-01 10:54:46 UTC  CROP  P14 P14_c01.jpg scan_box=434,1892,643,1990 size=700x328
2026-12-01 10:54:46 UTC  CROP  P15 P15_c01.jpg scan_box=221,2019,664,2119 size=700x158
2026-12-01 10:54:46 UTC  CROP  P16 P16_c01.jpg scan_box=1109,1923,1517,2111 size=700x323
2026-12-01 10:54:47 UTC  CROP  P17 P17_c01.jpg scan_box=235,2232,343,2308 size=700x493
2026-12-01 10:54:48 UTC  CROP  P01 P01_c03.jpg scan_box=694,57,820,167 size=700x611
2026-12-01 10:54:48 UTC  CROP  P01 P01_c04.jpg scan_box=1212,73,1383,168 size=700x389
2026-12-01 10:55:12 UTC  READINGS  places=17 letters=28 seen_sha256=7e7abcfc81f3749b0921c98b3c6e4eaf5b3b0066619a4ade37e9b220017e33e4
2026-12-01 10:55:58 UTC  APPLY  places=17 changed=5 page_sha256=c20e773615e9df81fbf048555c1e4294aff56b8aa51e9be96e7ece81000dae57 answers_sha256=b08b4c914bf4b29c6e544ca76bb20da4ed9fed152a72fe78ab7251b9e7bd10c2 unknown_commands=0
2026-12-01 10:56:09 UTC  DONE  all conditions hold
```
