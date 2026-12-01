# How the run worked: FIXS18_34_167

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS18_34_167

Page: cote 34, scan 167. Written by tools/done.py from out/progress.log, 2026-12-01 15:23:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:20:36 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=10
2026-12-01 15:21:09 UTC  CROP  P01 P01_c01.jpg scan_box=855,31,1229,145 size=700x213
2026-12-01 15:21:09 UTC  CROP  P05 P05_c01.jpg scan_box=1296,217,1594,318 size=700x237
2026-12-01 15:21:10 UTC  CROP  P07 P07_c01.jpg scan_box=271,451,430,532 size=700x357
2026-12-01 15:21:10 UTC  CROP  P09 P09_c01.jpg scan_box=1092,520,1312,598 size=700x248
2026-12-01 15:21:10 UTC  CROP  P11 P11_c01.jpg scan_box=425,587,874,645 size=700x90
2026-12-01 15:21:10 UTC  CROP  P11 P11_c02.jpg scan_box=454,624,1065,693 size=700x79
2026-12-01 15:21:10 UTC  CROP  P14 P14_c01.jpg scan_box=1228,965,1669,1043 size=700x124
2026-12-01 15:21:10 UTC  CROP  P16 P16_c01.jpg scan_box=1284,1148,1553,1212 size=700x167
2026-12-01 15:21:10 UTC  CROP  P22 P22_c01.jpg scan_box=651,1522,1067,1596 size=700x125
2026-12-01 15:21:10 UTC  CROP  P23 P23_c01.jpg scan_box=1330,1502,1457,1573 size=700x391
2026-12-01 15:21:10 UTC  CROP  P26 P26_c01.jpg scan_box=1192,1753,1661,1865 size=700x167
2026-12-01 15:21:10 UTC  CROP  P26 P26_c02.jpg scan_box=215,1935,649,2004 size=700x111
2026-12-01 15:21:10 UTC  CROP  P26 P26_c03.jpg scan_box=455,1890,860,1960 size=700x121
2026-12-01 15:21:10 UTC  CROP  P26 P26_c04.jpg scan_box=852,1856,1342,1934 size=700x111
2026-12-01 15:21:10 UTC  CROP  P31 P31_c01.jpg scan_box=24,1195,229,1358 size=700x557 on=M01
2026-12-01 15:21:54 UTC  CROP  P23 P23_c02.jpg scan_box=1195,1492,1390,1562 size=700x251
2026-12-01 15:21:54 UTC  CROP  P26 P26_c05.jpg scan_box=304,1931,409,1988 size=700x380
2026-12-01 15:21:54 UTC  CROP  P31 P31_c02.jpg scan_box=19,1289,228,1375 size=700x288 on=M01
2026-12-01 15:21:54 UTC  CROP  P31 P31_c03.jpg scan_box=112,1195,229,1308 size=700x676 on=M01
2026-12-01 15:21:56 UTC  READINGS  places=11 letters=21 seen_sha256=0c73158b55226a94809d4389b20b55673b66b70bb9b9ac4873e5d6446492ac3c
2026-12-01 15:22:40 UTC  CROP  P22 P22_c02.jpg scan_box=633,1537,771,1590 size=700x269
2026-12-01 15:22:40 UTC  CROP  P26 P26_c06.jpg scan_box=1139,1893,1529,1979 size=700x154
2026-12-01 15:23:19 UTC  APPLY  places=11 changed=4 page_sha256=daa5ef6473b849fd47a21ce6211c81500a2a6a81241d9e74aa289cfed87e0460 answers_sha256=461ff65214ab0b3ccf4e189b9572a93889e729e23ded2949e0c92d175bfdd89f unknown_commands=0
2026-12-01 15:23:20 UTC  DONE  all conditions hold
```
