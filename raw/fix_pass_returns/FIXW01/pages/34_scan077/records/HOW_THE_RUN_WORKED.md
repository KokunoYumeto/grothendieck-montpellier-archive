# How the run worked: FIXW01_34_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_077

Page: cote 34, scan 77. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-11-30 13:09:15 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=23
2026-11-30 13:09:29 UTC  CROP  P01 P01_c01.jpg scan_box=318,105,687,196 size=700x173
2026-11-30 13:09:29 UTC  CROP  P01 P01_c02.jpg scan_box=675,100,1007,194 size=700x198
2026-11-30 13:09:29 UTC  CROP  P01 P01_c03.jpg scan_box=1010,78,1324,209 size=700x292
2026-11-30 13:09:29 UTC  CROP  P01 P01_c04.jpg scan_box=1161,14,1427,83 size=700x182
2026-11-30 13:09:30 UTC  CROP  P01 P01_c05.jpg scan_box=325,259,671,343 size=700x170
2026-11-30 13:09:30 UTC  CROP  P01 P01_c06.jpg scan_box=657,252,1061,347 size=700x165
2026-11-30 13:09:30 UTC  CROP  P01 P01_c07.jpg scan_box=1054,257,1471,346 size=700x149
2026-11-30 13:09:30 UTC  CROP  P02 P02_c01.jpg scan_box=763,364,1123,472 size=700x210
2026-11-30 13:09:41 UTC  CROP  P01 P01_c08.jpg scan_box=472,182,1139,271 size=700x93
2026-11-30 13:09:41 UTC  CROP  P06 P06_c01.jpg scan_box=1169,613,1658,736 size=700x176
2026-11-30 13:09:41 UTC  CROP  P06 P06_c02.jpg scan_box=267,768,698,831 size=700x102
2026-11-30 13:09:41 UTC  CROP  P07 P07_c01.jpg scan_box=270,884,1126,974 size=700x74
2026-11-30 13:09:41 UTC  CROP  P08 P08_c01.jpg scan_box=979,1030,1180,1105 size=700x261
2026-11-30 13:09:42 UTC  CROP  P10 P10_c01.jpg scan_box=1269,1124,1595,1187 size=700x135
2026-11-30 13:09:42 UTC  CROP  P12 P12_c01.jpg scan_box=838,1279,1099,1378 size=700x266
2026-11-30 13:09:42 UTC  CROP  P15 P15_c01.jpg scan_box=1224,1549,1442,1632 size=700x267
2026-11-30 13:09:54 UTC  CROP  P13 P13_c01.jpg scan_box=312,1502,605,1582 size=700x191
2026-11-30 13:09:54 UTC  CROP  P14 P14_c01.jpg scan_box=726,1474,1247,1557 size=700x112
2026-11-30 13:09:54 UTC  CROP  P17 P17_c01.jpg scan_box=408,1829,724,1897 size=700x151
2026-11-30 13:09:55 UTC  CROP  P18 P18_c01.jpg scan_box=626,1859,944,1939 size=700x176
2026-11-30 13:09:55 UTC  CROP  P20 P20_c01.jpg scan_box=1187,1920,1264,1975 size=700x500
2026-11-30 13:09:55 UTC  CROP  P21 P21_c01.jpg scan_box=345,2076,430,2143 size=700x552
2026-11-30 13:09:55 UTC  CROP  P22 P22_c01.jpg scan_box=1102,2041,1246,2125 size=700x408
2026-11-30 13:09:55 UTC  CROP  P23 P23_c01.jpg scan_box=1344,2036,1453,2109 size=700x469
2026-11-30 13:10:12 UTC  CROP  P18 P18_c02.jpg scan_box=599,1822,725,1929 size=700x594
2026-11-30 13:10:13 UTC  CROP  P01 P01_c09.jpg scan_box=1116,126,1321,210 size=700x287
2026-11-30 13:10:13 UTC  CROP  P17 P17_c02.jpg scan_box=309,1752,767,1849 size=700x148
2026-11-30 13:10:13 UTC  CROP  P17 P17_c03.jpg scan_box=753,1746,1188,1825 size=700x127
2026-11-30 13:10:13 UTC  CROP  P19 P19_c01.jpg scan_box=568,1943,645,2005 size=700x564
2026-11-30 13:10:13 UTC  CROP  P21 P21_c02.jpg scan_box=336,2028,450,2148 size=665x700
2026-11-30 13:10:42 UTC  READINGS  places=23 letters=37 seen_sha256=37801458626302be4b79647d8e8dddd700dea2a2f18e3d14689fdc0abc0d3e70
2026-11-30 13:10:55 UTC  CROP  P13 P13_c02.jpg scan_box=1335,1384,1558,1462 size=700x245
2026-11-30 13:10:55 UTC  CROP  P18 P18_c03.jpg scan_box=627,1838,841,1925 size=700x285
2026-11-30 13:10:55 UTC  CROP  P22 P22_c02.jpg scan_box=1119,2042,1240,2115 size=700x422
2026-11-30 13:11:30 UTC  APPLY  places=23 changed=13 page_sha256=d71652f095a27531f8348ffd0978b57907997f7e327ed73c639b08be1d11ae6e answers_sha256=ffceb17528aace3fd8f68e5a9b0f052e02bda073a892f797347399589111169c unknown_commands=0
2026-11-30 13:11:30 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
