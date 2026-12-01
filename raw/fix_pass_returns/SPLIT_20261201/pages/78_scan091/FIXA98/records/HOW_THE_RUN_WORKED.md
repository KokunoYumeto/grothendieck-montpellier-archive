# How the run worked: FIXA98_78_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA98_78_091

Page: cote 78, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:25:31 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 15:25:55 UTC  CROP  P02 P02_c01.jpg scan_box=1420,299,1671,401 size=700x284
2026-12-01 15:25:56 UTC  CROP  P04 P04_c01.jpg scan_box=1212,527,1305,629 size=638x700
2026-12-01 15:25:57 UTC  CROP  P05 P05_c01.jpg scan_box=1386,524,1503,629 size=700x628
2026-12-01 15:25:57 UTC  CROP  P06 P06_c01.jpg scan_box=642,618,730,676 size=700x461
2026-12-01 15:25:58 UTC  CROP  P07 P07_c01.jpg scan_box=241,791,385,903 size=700x544
2026-12-01 15:25:58 UTC  CROP  P08 P08_c01.jpg scan_box=917,798,1113,873 size=700x268
2026-12-01 15:25:59 UTC  CROP  P09 P09_c01.jpg scan_box=606,891,857,996 size=700x293
2026-12-01 15:25:59 UTC  CROP  P10 P10_c01.jpg scan_box=1301,881,1677,969 size=700x164
2026-12-01 15:26:00 UTC  CROP  P11 P11_c01.jpg scan_box=958,1068,1250,1161 size=700x223
2026-12-01 15:26:01 UTC  CROP  P12 P12_c01.jpg scan_box=1266,1164,1519,1277 size=700x313
2026-12-01 15:26:03 UTC  CROP  P13 P13_c01.jpg scan_box=1388,1162,1522,1276 size=700x596
2026-12-01 15:26:04 UTC  CROP  P14 P14_c01.jpg scan_box=850,1222,1462,1392 size=700x194
2026-12-01 15:26:05 UTC  CROP  P14 P14_c02.jpg scan_box=1432,1275,1646,1361 size=700x281
2026-12-01 15:26:07 UTC  CROP  P17 P17_c01.jpg scan_box=185,1746,518,1875 size=700x271
2026-12-01 15:26:08 UTC  CROP  P17 P17_c02.jpg scan_box=204,1858,679,2051 size=700x284
2026-12-01 15:26:09 UTC  CROP  P18 P18_c01.jpg scan_box=675,1767,868,1899 size=700x479
2026-12-01 15:26:09 UTC  CROP  P18 P18_c02.jpg scan_box=676,1891,902,2003 size=700x347
2026-12-01 15:26:10 UTC  CROP  P18 P18_c03.jpg scan_box=802,1797,1210,1899 size=700x175
2026-12-01 15:26:10 UTC  CROP  P18 P18_c04.jpg scan_box=882,1903,1514,2030 size=700x141
2026-12-01 15:26:11 UTC  CROP  P19 P19_c01.jpg scan_box=230,2046,726,2226 size=700x254
2026-12-01 15:26:11 UTC  CROP  P19 P19_c02.jpg scan_box=681,2034,1258,2137 size=700x125
2026-12-01 15:26:12 UTC  CROP  P19 P19_c03.jpg scan_box=1169,2022,1615,2138 size=700x182
2026-12-01 15:26:47 UTC  READINGS  places=15 letters=25 seen_sha256=e7d0dba8162ca92a93bd8526c75214151a0f719fcdc53a79fbb73fd543896b9c
2026-12-01 15:27:03 UTC  CROP  P18 P18_c05.jpg scan_box=853,1960,1115,2035 size=700x200 on=G05
2026-12-01 15:27:03 UTC  CROP  P19 P19_c04.jpg scan_box=1169,2050,1492,2134 size=700x182
2026-12-01 15:27:04 UTC  CROP  P19 P19_c05.jpg scan_box=1474,2050,1614,2130 size=700x400
2026-12-01 15:27:05 UTC  CROP  P12 P12_c02.jpg scan_box=780,1167,1413,1308 size=700x156
2026-12-01 15:27:05 UTC  CROP  P08 P08_c02.jpg scan_box=929,797,1100,870 size=700x299
2026-12-01 15:28:10 UTC  APPLY  places=15 changed=4 page_sha256=7f9c1739a81c642062ed1788e72da2eed2ce51510d2f46a2e7716d8829b58b27 answers_sha256=42192c65f90eeb4131a5124c9effdbb792773d90461fb55f35def2d2954f8b90 unknown_commands=0
2026-12-01 15:28:11 UTC  DONE  all conditions hold
2026-12-01 15:38:53 UTC  DONE  all conditions hold
```
