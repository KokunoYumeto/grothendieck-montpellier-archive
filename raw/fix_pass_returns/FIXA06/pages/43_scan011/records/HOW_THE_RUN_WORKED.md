# How the run worked: FIXA06_43_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA06_43_011

Page: cote 43, scan 11. Written by tools/done.py from out/progress.log, 2026-12-01 10:39:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:22:48 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=0
2026-12-01 10:23:13 UTC  CROP  P01 P01_c01.jpg scan_box=402,20,826,127 size=700x177
2026-12-01 10:23:13 UTC  CROP  P02 P02_c01.jpg scan_box=1125,76,1404,176 size=700x251
2026-12-01 10:23:13 UTC  CROP  P03 P03_c01.jpg scan_box=1241,176,1661,255 size=700x132
2026-12-01 10:23:13 UTC  CROP  P04 P04_c01.jpg scan_box=293,264,400,311 size=700x307
2026-12-01 10:23:13 UTC  CROP  P05 P05_c01.jpg scan_box=608,221,1048,293 size=700x115
2026-12-01 10:23:13 UTC  CROP  P06 P06_c01.jpg scan_box=858,266,1409,356 size=700x114
2026-12-01 10:23:13 UTC  CROP  P08 P08_c01.jpg scan_box=450,483,551,563 size=700x554 on=G01
2026-12-01 10:23:13 UTC  CROP  P11 P11_c01.jpg scan_box=238,662,354,788 size=644x700
2026-12-01 10:25:28 UTC  CROP  P14 P14_c01.jpg scan_box=991,911,1164,976 size=700x263
2026-12-01 10:25:28 UTC  CROP  P17 P17_c01.jpg scan_box=718,1096,1177,1183 size=700x133 on=G02
2026-12-01 10:25:28 UTC  CROP  P17 P17_c02.jpg scan_box=1190,1096,1496,1183 size=700x199 on=G02
2026-12-01 10:25:28 UTC  CROP  P19 P19_c01.jpg scan_box=733,1437,1020,1536 size=700x241
2026-12-01 10:25:28 UTC  CROP  P22 P22_c01.jpg scan_box=303,1899,384,1962 size=700x544
2026-12-01 10:25:41 UTC  CROP  P24 P24_c01.jpg scan_box=591,2022,865,2091 size=700x176
2026-12-01 10:25:41 UTC  CROP  P26 P26_c01.jpg scan_box=866,2070,1244,2189 size=700x220 on=page.jpg
2026-12-01 10:25:41 UTC  CROP  P26 P26_c02.jpg scan_box=1251,2070,1673,2193 size=700x204 on=page.jpg
2026-12-01 10:25:41 UTC  CROP  P21 P21_c01.jpg scan_box=1511,1707,1744,1793 size=700x258
2026-12-01 10:25:53 UTC  CROP  P03 P03_c02.jpg scan_box=1432,216,1512,246 size=700x262
2026-12-01 10:25:53 UTC  CROP  P26 P26_c03.jpg scan_box=1251,2113,1561,2217 size=700x235 on=page.jpg
2026-12-01 10:25:54 UTC  CROP  P01 P01_c02.jpg scan_box=569,73,1102,152 size=700x104
2026-12-01 10:25:54 UTC  CROP  P15 P15_c01.jpg scan_box=1437,929,1506,973 size=700x446
2026-12-01 10:25:54 UTC  CROP  P09 P09_c01.jpg scan_box=966,511,1105,568 size=700x287 on=G01
2026-12-01 10:26:25 UTC  READINGS  places=28 letters=53 seen_sha256=544151e9fd1ab9a2071ae1a98927216fe2062de446c7e79b19d15eb9d343ef45
2026-12-01 10:27:13 UTC  APPLY  places=28 changed=9 page_sha256=993b3a7dce8b588cfb4bc5f4f93b332347b5b542cf37575ae93e4e7c09308e9e answers_sha256=6d9c852927f99bb245b43c646564a969d2629dad1f6fd518eff9b31d22af5b0b unknown_commands=0
2026-12-01 10:27:45 UTC  DONE  all conditions hold
2026-12-01 10:39:51 UTC  DONE  all conditions hold
```
