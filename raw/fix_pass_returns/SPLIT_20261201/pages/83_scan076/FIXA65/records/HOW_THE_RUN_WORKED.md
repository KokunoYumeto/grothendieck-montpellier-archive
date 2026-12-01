# How the run worked: FIXA65_83_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_076

Page: cote 83, scan 76. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:08:53 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=0
2026-12-01 15:06:47 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=16
2026-12-01 15:07:17 UTC  CROP  P01 P01_c01.jpg scan_box=216,46,333,133 size=700x521
2026-12-01 15:07:17 UTC  CROP  P02 P02_c01.jpg scan_box=1248,61,1594,207 size=700x295
2026-12-01 15:07:17 UTC  CROP  P03 P03_c01.jpg scan_box=344,146,677,233 size=700x183
2026-12-01 15:07:17 UTC  CROP  P04 P04_c01.jpg scan_box=1153,280,1467,383 size=700x230
2026-12-01 15:07:17 UTC  CROP  P05 P05_c01.jpg scan_box=1117,394,1281,489 size=700x405
2026-12-01 15:07:17 UTC  CROP  P06 P06_c01.jpg scan_box=1419,399,1608,499 size=700x370
2026-12-01 15:07:17 UTC  CROP  P07 P07_c01.jpg scan_box=1058,623,1179,693 size=700x405
2026-12-01 15:07:17 UTC  CROP  P08 P08_c01.jpg scan_box=465,1004,562,1057 size=700x382
2026-12-01 15:07:17 UTC  CROP  P09 P09_c01.jpg scan_box=193,1076,770,1196 size=700x146
2026-12-01 15:07:17 UTC  CROP  P10 P10_c01.jpg scan_box=98,1569,383,1656 size=700x214
2026-12-01 15:07:17 UTC  CROP  P11 P11_c01.jpg scan_box=521,1549,904,1678 size=700x236
2026-12-01 15:07:17 UTC  CROP  P13 P13_c01.jpg scan_box=952,1772,1674,1891 size=700x115
2026-12-01 15:07:17 UTC  CROP  P13 P13_c02.jpg scan_box=575,1828,740,1934 size=700x450
2026-12-01 15:07:17 UTC  CROP  P13 P13_c03.jpg scan_box=793,1926,1171,2110 size=700x341
2026-12-01 15:07:17 UTC  CROP  P14 P14_c01.jpg scan_box=886,1915,1129,2052 size=700x395
2026-12-01 15:07:17 UTC  CROP  P15 P15_c01.jpg scan_box=1186,1915,1676,2067 size=700x217
2026-12-01 15:07:17 UTC  CROP  P16 P16_c01.jpg scan_box=955,2027,1248,2198 size=700x409
2026-12-01 15:07:17 UTC  CROP  P16 P16_c02.jpg scan_box=1362,2028,1650,2192 size=700x399
2026-12-01 15:07:17 UTC  CROP  P17 P17_c01.jpg scan_box=659,2206,1179,2339 size=700x179
2026-12-01 15:07:18 UTC  CROP  P18 P18_c01.jpg scan_box=1234,116,1635,284 size=700x293 on=page.jpg
2026-12-01 15:07:18 UTC  CROP  P19 P19_c01.jpg scan_box=8,1301,417,1834 size=537x700 on=page.jpg
2026-12-01 15:07:19 UTC  CROP  P19 P19_c02.jpg scan_box=108,1425,621,1979 size=648x700 on=page.jpg
2026-12-01 15:07:58 UTC  READINGS  places=18 letters=34 seen_sha256=b659249e5ad6ae60f20da57c9d71c0feda60b2fc2e96c7f803ca035fcefe98f7
2026-12-01 15:08:23 UTC  CROP  P11 P11_c02.jpg scan_box=650,1540,745,1623 size=700x612
2026-12-01 15:08:24 UTC  CROP  P17 P17_c02.jpg scan_box=822,2239,971,2351 size=700x526
2026-12-01 15:08:24 UTC  CROP  P19 P19_c03.jpg scan_box=16,1682,497,2091 size=700x595 on=page.jpg
2026-12-01 15:08:24 UTC  CROP  P18 P18_c02.jpg scan_box=1414,192,1627,288 size=700x315 on=page.jpg
2026-12-01 15:08:24 UTC  CROP  P10 P10_c02.jpg scan_box=150,1640,279,1711 size=700x385
2026-12-01 15:08:24 UTC  CROP  P13 P13_c04.jpg scan_box=1267,1773,1659,1842 size=700x123
2026-12-01 15:08:24 UTC  CROP  P14 P14_c02.jpg scan_box=868,1998,1184,2076 size=700x173
2026-12-01 15:08:24 UTC  CROP  P16 P16_c03.jpg scan_box=949,2120,1385,2220 size=700x161
2026-12-01 15:08:24 UTC  CROP  P16 P16_c04.jpg scan_box=1371,2117,1688,2206 size=700x197
2026-12-01 15:09:23 UTC  APPLY  places=18 changed=9 page_sha256=5ebae9eca059ac5af1fc0dfa782714be70ceb2933a281e60aad15d0e4cd8ea3d answers_sha256=de0c543f03f850b94000c2e83c317c7d89573f948245b7cd827f518119b93c57 unknown_commands=0
2026-12-01 15:09:25 UTC  DONE  all conditions hold
2026-12-01 15:38:51 UTC  DONE  all conditions hold
```
