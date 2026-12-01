# How the run worked: P78_03_78_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_03_78_012

Page: cote 78, scan 12. Written by tools/done.py from out/progress.log, 2026-12-01 18:37:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:32:07 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=22
2026-12-01 18:33:12 UTC  CROP  P02 P02_c01.jpg scan_box=1026,33,1156,106 size=700x393
2026-12-01 18:33:13 UTC  CROP  P04 P04_c01.jpg scan_box=341,176,625,279 size=700x254
2026-12-01 18:33:13 UTC  CROP  P06 P06_c01.jpg scan_box=1057,242,1446,351 size=700x196
2026-12-01 18:33:13 UTC  CROP  P07 P07_c01.jpg scan_box=498,385,804,474 size=700x204
2026-12-01 18:33:14 UTC  CROP  P07 P07_c02.jpg scan_box=866,381,1207,467 size=700x177
2026-12-01 18:33:14 UTC  CROP  P07 P07_c03.jpg scan_box=1313,383,1635,468 size=700x185
2026-12-01 18:33:14 UTC  CROP  P08 P08_c01.jpg scan_box=761,583,1175,656 size=700x123
2026-12-01 18:33:15 UTC  CROP  P09 P09_c01.jpg scan_box=1225,662,1542,769 size=700x236
2026-12-01 18:33:15 UTC  CROP  P10 P10_c01.jpg scan_box=750,765,1089,885 size=700x248
2026-12-01 18:33:16 UTC  CROP  P11 P11_c01.jpg scan_box=904,889,953,943 size=635x700
2026-12-01 18:33:16 UTC  CROP  P15 P15_c01.jpg scan_box=950,1096,1648,1200 size=700x104
2026-12-01 18:33:17 UTC  CROP  P16 P16_c01.jpg scan_box=755,1237,925,1306 size=700x284
2026-12-01 18:33:17 UTC  CROP  P17 P17_c01.jpg scan_box=1089,1419,1415,1554 size=700x290
2026-12-01 18:33:18 UTC  CROP  P18 P18_c01.jpg scan_box=1350,1640,1645,1730 size=700x214
2026-12-01 18:33:19 UTC  CROP  P20 P20_c01.jpg scan_box=901,1836,1139,1947 size=700x326
2026-12-01 18:33:19 UTC  CROP  P22 P22_c01.jpg scan_box=1404,1850,1639,1930 size=700x238
2026-12-01 18:33:19 UTC  CROP  P23 P23_c01.jpg scan_box=11,7,323,379 size=587x700 on=page.jpg
2026-12-01 18:34:13 UTC  READINGS  places=19 letters=38 seen_sha256=2a2d67c24aa087d11d9e81b58c3404b19fe4b9b70e96d137e0441d5b42d1563d
2026-12-01 18:35:26 UTC  CROP  P22 P22_c02.jpg scan_box=1470,1857,1579,1912 size=700x353
2026-12-01 18:35:27 UTC  CROP  P12 P12_c01.jpg scan_box=1218,875,1474,977 size=700x279
2026-12-01 18:35:28 UTC  CROP  P02 P02_c02.jpg scan_box=999,14,1181,99 size=700x327
2026-12-01 18:35:28 UTC  CROP  P07 P07_c04.jpg scan_box=1315,301,1591,390 size=700x226
2026-12-01 18:35:29 UTC  CROP  P11 P11_c02.jpg scan_box=886,872,1069,964 size=700x352
2026-12-01 18:37:22 UTC  APPLY  places=19 changed=6 page_sha256=065c5c1755fa755012dae9591d95d410a87c6a350d2fe34ec5ee48eae75a4e5f answers_sha256=363453705aa7038b90788fd907dd6bb31d55edd055e0a56753d8e0365f4dc20b unknown_commands=0
2026-12-01 18:37:24 UTC  DONE  all conditions hold
```
