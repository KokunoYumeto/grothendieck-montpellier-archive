# How the run worked: Q29_02_29_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_02_29_043

Page: cote 29, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:40 UTC  PLACES  places=22 pictures=6 his=3 placed_by_map=22
2026-12-03 15:40:27 UTC  CROP  P01 P01_c01.jpg scan_box=323,37,853,180 size=700x189
2026-12-03 15:40:27 UTC  CROP  P02 P02_c01.jpg scan_box=943,97,1259,155 size=700x128
2026-12-03 15:40:27 UTC  CROP  P02 P02_c02.jpg scan_box=1280,88,1601,156 size=700x148
2026-12-03 15:40:28 UTC  CROP  P03 P03_c01.jpg scan_box=981,140,1449,227 size=700x130
2026-12-03 15:40:28 UTC  CROP  P04 P04_c01.jpg scan_box=1188,267,1440,347 size=700x222
2026-12-03 15:40:28 UTC  CROP  P05 P05_c01.jpg scan_box=571,353,714,418 size=700x318
2026-12-03 15:40:28 UTC  CROP  P06 P06_c01.jpg scan_box=763,347,856,423 size=700x572
2026-12-03 15:40:29 UTC  CROP  P07 P07_c01.jpg scan_box=940,319,1498,428 size=700x137
2026-12-03 15:40:29 UTC  CROP  P08 P08_c01.jpg scan_box=716,438,787,500 size=700x611
2026-12-03 15:40:29 UTC  CROP  P09 P09_c01.jpg scan_box=990,422,1441,523 size=700x157
2026-12-03 15:40:30 UTC  CROP  P10 P10_c01.jpg scan_box=668,508,1315,590 size=700x89
2026-12-03 15:40:30 UTC  CROP  P11 P11_c01.jpg scan_box=468,823,645,906 size=700x328
2026-12-03 15:40:30 UTC  CROP  P12 P12_c01.jpg scan_box=1022,758,1554,905 size=700x193
2026-12-03 15:41:19 UTC  CROP  P13 P13_c01.jpg scan_box=710,914,951,1005 size=700x264
2026-12-03 15:41:19 UTC  CROP  P14 P14_c01.jpg scan_box=279,1026,451,1124 size=700x399
2026-12-03 15:41:20 UTC  CROP  P15 P15_c01.jpg scan_box=301,1141,457,1231 size=700x404
2026-12-03 15:41:20 UTC  CROP  P16 P16_c01.jpg scan_box=1311,1244,1582,1313 size=700x178
2026-12-03 15:41:20 UTC  CROP  P17 P17_c01.jpg scan_box=293,1352,934,1448 size=700x105
2026-12-03 15:41:21 UTC  CROP  P18 P18_c01.jpg scan_box=1019,1422,1306,1495 size=700x178
2026-12-03 15:41:21 UTC  CROP  P19 P19_c01.jpg scan_box=848,1526,1085,1628 size=700x301
2026-12-03 15:41:21 UTC  CROP  P20 P20_c01.jpg scan_box=402,1769,623,1873 size=700x329
2026-12-03 15:41:22 UTC  CROP  P22 P22_c01.jpg scan_box=1327,1741,1504,1794 size=700x210
2026-12-03 15:41:22 UTC  CROP  P23 P23_c01.jpg scan_box=26,1715,328,1986 size=700x628 on=page.jpg
2026-12-03 15:41:22 UTC  CROP  X01 X01_c01.jpg scan_box=906,1742,1302,1847 size=700x186 on=G05
2026-12-03 15:43:17 UTC  READINGS  places=22 letters=41 seen_sha256=a8bfd96e15b91df13d8942df7c73bc8aa21f77b008447e3339c17a70c2ec5a0f
2026-12-03 15:46:37 UTC  CROP  P12 P12_c02.jpg scan_box=1068,763,1287,828 size=700x208 on=G02
2026-12-03 15:46:38 UTC  CROP  P23 P23_c02.jpg scan_box=255,30,698,172 size=700x224 on=page.jpg
2026-12-03 15:49:28 UTC  APPLY  places=22 changed=11 page_sha256=3339bcf112c2e9a244513502aee7b3560e584ca132c0c56b45cd55aaf7cf0549 answers_sha256=155f127cf960dad40720d08176a9f88918c2b2ea032aded3d76093432df4aaa9 unknown_commands=0
2026-12-03 15:49:28 UTC  DONE  all conditions hold
2026-12-03 15:50:05 UTC  DONE  all conditions hold
```
