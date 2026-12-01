# How the run worked: FIXA41_79_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_116

Page: cote 79, scan 116. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:17:57 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=7
2026-12-01 15:18:17 UTC  CROP  P04 P04_c01.jpg scan_box=695,686,955,768 size=700x221
2026-12-01 15:18:17 UTC  CROP  P05 P05_c01.jpg scan_box=974,659,1310,743 size=700x175
2026-12-01 15:18:17 UTC  CROP  P07 P07_c01.jpg scan_box=1062,854,1412,960 size=700x212
2026-12-01 15:18:17 UTC  CROP  P10 P10_c01.jpg scan_box=1027,1169,1451,1263 size=700x155
2026-12-01 15:18:17 UTC  CROP  P11 P11_c01.jpg scan_box=1057,1268,1411,1363 size=700x188
2026-12-01 15:18:17 UTC  CROP  P14 P14_c01.jpg scan_box=247,1608,784,1769 size=700x210
2026-12-01 15:18:17 UTC  CROP  P14 P14_c02.jpg scan_box=841,1682,1303,1790 size=700x164
2026-12-01 15:18:17 UTC  CROP  P14 P14_c03.jpg scan_box=1302,1790,1627,1889 size=700x213
2026-12-01 15:18:17 UTC  CROP  P15 P15_c01.jpg scan_box=414,1949,774,2050 size=700x196
2026-12-01 15:18:17 UTC  CROP  P15 P15_c02.jpg scan_box=1033,1925,1474,2071 size=700x232
2026-12-01 15:18:17 UTC  CROP  P15 P15_c03.jpg scan_box=1281,2071,1606,2160 size=700x192
2026-12-01 15:18:17 UTC  CROP  P15 P15_c04.jpg scan_box=1038,2159,1603,2280 size=700x150
2026-12-01 15:18:17 UTC  CROP  P16 P16_c01.jpg scan_box=39,1035,442,1457 size=668x700 on=page.jpg
2026-12-01 15:18:17 UTC  CROP  P17 P17_c01.jpg scan_box=33,1733,568,1900 size=700x219 on=G03
2026-12-01 15:18:18 UTC  CROP  P17 P17_c02.jpg scan_box=18,1860,610,1982 size=700x144 on=G03
2026-12-01 15:18:18 UTC  CROP  P18 P18_c01.jpg scan_box=25,2011,470,2223 size=700x333 on=G03
2026-12-01 15:18:35 UTC  CROP  P10 P10_c02.jpg scan_box=1181,1177,1299,1264 size=700x516
2026-12-01 15:18:36 UTC  CROP  P11 P11_c02.jpg scan_box=1296,1263,1408,1355 size=700x575
2026-12-01 15:18:36 UTC  CROP  P16 P16_c02.jpg scan_box=24,1147,463,1473 size=700x520 on=G02
2026-12-01 15:18:36 UTC  CROP  P17 P17_c03.jpg scan_box=264,1851,708,1961 size=700x173 on=G03
2026-12-01 15:18:36 UTC  CROP  P15 P15_c05.jpg scan_box=1050,2191,1605,2272 size=700x102 on=G03
2026-12-01 15:19:03 UTC  READINGS  places=10 letters=17 seen_sha256=4d0c5ba0f8c667a372c9c69ce13ebda3a54e9acd8b4ad363fe4ccf4117d8e6c4
2026-12-01 15:19:20 UTC  CROP  P17 P17_c04.jpg scan_box=524,1857,702,1945 size=700x346 on=G03
2026-12-01 15:19:20 UTC  CROP  P14 P14_c04.jpg scan_box=408,1594,509,1658 size=700x444
2026-12-01 15:19:20 UTC  CROP  P10 P10_c03.jpg scan_box=1198,1188,1274,1257 size=700x636 on=G02
2026-12-01 15:19:20 UTC  CROP  P04 P04_c02.jpg scan_box=816,682,950,753 size=700x371
2026-12-01 15:20:20 UTC  APPLY  places=10 changed=9 page_sha256=22ef9d8b1d773a42d92209f4f0bf8df8cc8792c7d9414711e124556dec9703ae answers_sha256=d2d06de5726d0de7c6698529475c26067f62cbf998d661d5c29d1968ad3c1e3d unknown_commands=0
2026-12-01 15:20:31 UTC  DONE  all conditions hold
2026-12-01 15:43:49 UTC  DONE  all conditions hold
```
