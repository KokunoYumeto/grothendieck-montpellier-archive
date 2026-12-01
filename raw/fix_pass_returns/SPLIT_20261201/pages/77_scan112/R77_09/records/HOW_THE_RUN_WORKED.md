# How the run worked: R77_09_77_112

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R77_09_77_112

Page: cote 77, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:57:36 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-01 17:58:20 UTC  CROP  P03 P03_c01.jpg scan_box=1354,388,1544,487 size=700x365
2026-12-01 17:58:20 UTC  CROP  P05 P05_c01.jpg scan_box=270,538,375,620 size=700x547
2026-12-01 17:58:21 UTC  CROP  P06 P06_c01.jpg scan_box=1287,740,1537,834 size=700x263
2026-12-01 17:58:21 UTC  CROP  P06 P06_c02.jpg scan_box=561,831,893,948 size=700x247
2026-12-01 17:58:21 UTC  CROP  P07 P07_c01.jpg scan_box=466,1147,1009,1302 size=700x200
2026-12-01 17:58:21 UTC  CROP  P08 P08_c01.jpg scan_box=1099,1278,1332,1358 size=700x240
2026-12-01 17:58:22 UTC  CROP  P08 P08_c02.jpg scan_box=728,1384,943,1469 size=700x277
2026-12-01 17:58:23 UTC  CROP  P09 P09_c01.jpg scan_box=279,1443,658,1595 size=700x281
2026-12-01 17:58:23 UTC  CROP  P10 P10_c01.jpg scan_box=639,1549,947,1653 size=700x236
2026-12-01 17:58:24 UTC  CROP  P11 P11_c01.jpg scan_box=883,1573,1238,1672 size=700x195
2026-12-01 17:58:24 UTC  CROP  P12 P12_c01.jpg scan_box=262,1652,650,1740 size=700x159
2026-12-01 17:58:25 UTC  CROP  P13 P13_c01.jpg scan_box=901,1684,1391,1826 size=700x203
2026-12-01 17:58:25 UTC  CROP  P14 P14_c01.jpg scan_box=573,1812,1137,1899 size=700x108
2026-12-01 17:58:25 UTC  CROP  P16 P16_c01.jpg scan_box=517,1968,834,2184 size=700x477
2026-12-01 17:58:26 UTC  CROP  P16 P16_c02.jpg scan_box=1097,2059,1448,2165 size=700x211
2026-12-01 17:58:26 UTC  CROP  P18 P18_c01.jpg scan_box=477,2223,878,2339 size=700x202
2026-12-01 17:58:26 UTC  CROP  P19 P19_c01.jpg scan_box=982,2258,1557,2343 size=700x103
2026-12-01 17:59:23 UTC  READINGS  places=14 letters=28 seen_sha256=6b69601440e01cb00c50398ffb7959ab4b1c68508e8fa9e22ed22c168980a7d1
2026-12-01 17:59:51 UTC  CROP  P16 P16_c03.jpg scan_box=257,1957,519,2059 size=700x273
2026-12-01 17:59:52 UTC  CROP  P19 P19_c02.jpg scan_box=1561,2284,1664,2348 size=700x435
2026-12-01 18:00:40 UTC  APPLY  places=14 changed=3 page_sha256=9779e8faa991322ad9015866797a8603f655968eda9ca31832b174c57e28ad15 answers_sha256=d214c026a972ddbb07849f7c04f0ad74ab1a509ef2ecd9fb94dae215a78de896 unknown_commands=0
2026-12-01 18:00:40 UTC  DONE  all conditions hold
2026-12-01 18:06:49 UTC  DONE  all conditions hold
2026-12-01 18:08:20 UTC  READINGS  places=14 letters=28 seen_sha256=426c168eb3b34bc9aea1faf979dcb52844942a082b132a7b28675c961fc5945f
2026-12-01 18:08:20 UTC  APPLY  places=14 changed=3 page_sha256=9779e8faa991322ad9015866797a8603f655968eda9ca31832b174c57e28ad15 answers_sha256=d214c026a972ddbb07849f7c04f0ad74ab1a509ef2ecd9fb94dae215a78de896 unknown_commands=0
2026-12-01 18:08:22 UTC  DONE  all conditions hold
```
