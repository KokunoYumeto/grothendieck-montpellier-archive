# How the run worked: Q161x6_04_161-6_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_04_161-6_026

Page: cote 161-6, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 12 |
| low | 7 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:54:22 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=39
2026-12-03 08:56:38 UTC  CROP  P02 P02_c01.jpg scan_box=1313,162,1644,257 size=700x201 on=G01
2026-12-03 08:56:38 UTC  CROP  P05 P05_c01.jpg scan_box=371,433,708,513 size=700x166 on=G01
2026-12-03 08:56:38 UTC  CROP  P06 P06_c01.jpg scan_box=1336,381,1546,499 size=700x393 on=G01
2026-12-03 08:56:38 UTC  CROP  P07 P07_c01.jpg scan_box=612,488,992,599 size=700x204 on=G01
2026-12-03 08:56:38 UTC  CROP  P08 P08_c01.jpg scan_box=977,479,1709,603 size=700x119 on=G01
2026-12-03 08:56:38 UTC  CROP  P11 P11_c01.jpg scan_box=1381,594,1723,652 size=700x119 on=G02
2026-12-03 08:56:39 UTC  CROP  P15 P15_c01.jpg scan_box=829,774,946,871 size=700x580 on=G02
2026-12-03 08:56:39 UTC  CROP  P17 P17_c01.jpg scan_box=1390,850,1518,934 size=700x459 on=G02
2026-12-03 08:56:39 UTC  CROP  P19 P19_c01.jpg scan_box=1047,969,1255,1050 size=700x273 on=G03
2026-12-03 08:56:39 UTC  CROP  P21 P21_c01.jpg scan_box=1568,993,1691,1055 size=700x353 on=G03
2026-12-03 08:56:39 UTC  CROP  P22 P22_c01.jpg scan_box=1244,1049,1522,1103 size=700x136 on=G03
2026-12-03 08:56:39 UTC  CROP  P25 P25_c01.jpg scan_box=1310,1182,1415,1245 size=700x420 on=G03
2026-12-03 08:56:39 UTC  CROP  P26 P26_c01.jpg scan_box=1450,1173,1586,1253 size=700x412 on=G03
2026-12-03 08:56:40 UTC  CROP  P27 P27_c01.jpg scan_box=973,1249,1213,1329 size=700x233 on=G03
2026-12-03 08:56:40 UTC  CROP  P28 P28_c01.jpg scan_box=98,1417,581,1845 size=700x620 on=page.jpg
2026-12-03 08:56:40 UTC  CROP  P30 P30_c01.jpg scan_box=1228,1395,1686,1471 size=700x116 on=G04
2026-12-03 08:56:40 UTC  CROP  P31 P31_c01.jpg scan_box=1518,1417,1686,1478 size=700x254 on=G04
2026-12-03 08:56:40 UTC  CROP  P32 P32_c01.jpg scan_box=1051,1475,1161,1540 size=700x414 on=G04
2026-12-03 08:56:40 UTC  CROP  P33 P33_c01.jpg scan_box=902,1546,1042,1611 size=700x325 on=G04
2026-12-03 08:56:40 UTC  CROP  P34 P34_c01.jpg scan_box=715,1736,855,1810 size=700x370 on=G05
2026-12-03 08:56:41 UTC  CROP  P35 P35_c01.jpg scan_box=896,1742,985,1814 size=700x566 on=G05
2026-12-03 08:56:41 UTC  CROP  P36 P36_c01.jpg scan_box=959,1722,1204,1796 size=700x211 on=G05
2026-12-03 08:56:41 UTC  CROP  P37 P37_c01.jpg scan_box=319,1883,604,1949 size=700x162 on=G05
2026-12-03 08:56:41 UTC  CROP  P38 P38_c01.jpg scan_box=763,1861,1675,2056 size=700x150 on=G05
2026-12-03 08:56:41 UTC  CROP  P39 P39_c01.jpg scan_box=1205,2076,1667,2154 size=700x118 on=G06
2026-12-03 08:56:41 UTC  CROP  P41 P41_c01.jpg scan_box=3,463,389,934 size=574x700 on=page.jpg
2026-12-03 08:56:41 UTC  CROP  P42 P42_c01.jpg scan_box=7,1857,357,2187 size=700x660 on=page.jpg
2026-12-03 08:58:42 UTC  CROP  P08 P08_c02.jpg scan_box=1152,545,1705,602 size=700x72 on=G01
2026-12-03 08:58:42 UTC  CROP  P38 P38_c02.jpg scan_box=328,1937,760,2067 size=700x211 on=G05
2026-12-03 09:00:26 UTC  READINGS  places=27 letters=52 seen_sha256=c6052f95f48ed6a546075d83a4d38d8041d799c6680e827e929061644a5feba6
2026-12-03 09:01:44 UTC  CROP  P28 P28_c02.jpg scan_box=133,848,664,1370 size=700x688 on=page.jpg
2026-12-03 09:01:44 UTC  CROP  P12 P12_c01.jpg scan_box=874,649,1074,708 size=700x206 on=G02
2026-12-03 09:05:49 UTC  APPLY  places=27 changed=13 page_sha256=23548b392559fb7a698b893452f09911bf57cbc412df36d39c8850c302597c37 answers_sha256=201b6bc4dac6124e18af17d4489e8a792dc9eeea63200a5e582c0ca97c33a775 unknown_commands=0
2026-12-03 09:05:49 UTC  DONE  all conditions hold
2026-12-03 09:06:24 UTC  DONE  all conditions hold
```
