# How the run worked: Q156x7_18_156-7_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_18_156-7_097

Page: cote 156-7, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 14:28:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:19:19 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=26
2026-12-03 14:21:44 UTC  CROP  P01 P01_c01.jpg scan_box=1047,26,1541,176 size=700x213
2026-12-03 14:21:44 UTC  CROP  P02 P02_c01.jpg scan_box=509,411,793,507 size=700x237
2026-12-03 14:21:45 UTC  CROP  P03 P03_c01.jpg scan_box=820,404,1043,499 size=700x298
2026-12-03 14:21:45 UTC  CROP  P04 P04_c01.jpg scan_box=1038,465,1449,574 size=700x186
2026-12-03 14:21:45 UTC  CROP  P05 P05_c01.jpg scan_box=252,597,733,695 size=700x143
2026-12-03 14:21:45 UTC  CROP  P06 P06_c01.jpg scan_box=972,566,1241,664 size=700x255
2026-12-03 14:21:45 UTC  CROP  P07 P07_c01.jpg scan_box=1315,560,1442,667 size=700x590
2026-12-03 14:21:45 UTC  CROP  P08 P08_c01.jpg scan_box=927,636,1004,740 size=518x700
2026-12-03 14:21:46 UTC  CROP  P09 P09_c01.jpg scan_box=376,748,688,839 size=700x204
2026-12-03 14:21:46 UTC  CROP  P10 P10_c01.jpg scan_box=867,741,1053,823 size=700x309
2026-12-03 14:21:46 UTC  CROP  P11 P11_c01.jpg scan_box=1232,677,1393,793 size=700x504
2026-12-03 14:21:46 UTC  CROP  P12 P12_c01.jpg scan_box=1058,786,1633,910 size=700x151
2026-12-03 14:21:46 UTC  CROP  P12 P12_c02.jpg scan_box=326,887,528,963 size=700x263
2026-12-03 14:21:46 UTC  CROP  P13 P13_c01.jpg scan_box=673,897,1309,985 size=700x97
2026-12-03 14:21:46 UTC  CROP  P14 P14_c01.jpg scan_box=1202,974,1311,1047 size=700x469
2026-12-03 14:21:47 UTC  CROP  P16 P16_c01.jpg scan_box=236,1167,544,1280 size=700x257
2026-12-03 14:21:47 UTC  CROP  P17 P17_c01.jpg scan_box=941,1109,1594,1246 size=700x147
2026-12-03 14:21:47 UTC  CROP  P18 P18_c01.jpg scan_box=350,1273,775,1353 size=700x132
2026-12-03 14:21:47 UTC  CROP  P18 P18_c02.jpg scan_box=349,1346,1037,1429 size=700x84
2026-12-03 14:21:47 UTC  CROP  P19 P19_c01.jpg scan_box=449,1511,985,1626 size=700x150
2026-12-03 14:21:47 UTC  CROP  P20 P20_c01.jpg scan_box=735,1689,1181,1802 size=700x177
2026-12-03 14:21:47 UTC  CROP  P22 P22_c01.jpg scan_box=940,1785,1347,1881 size=700x165
2026-12-03 14:21:48 UTC  CROP  P23 P23_c01.jpg scan_box=1135,1834,1421,1968 size=700x328
2026-12-03 14:21:48 UTC  CROP  P24 P24_c01.jpg scan_box=437,2055,562,2136 size=700x454
2026-12-03 14:21:48 UTC  CROP  P25 P25_c01.jpg scan_box=919,2032,998,2107 size=700x665
2026-12-03 14:21:48 UTC  CROP  P26 P26_c01.jpg scan_box=530,2209,1002,2327 size=700x175
2026-12-03 14:21:48 UTC  CROP  P28 P28_c01.jpg scan_box=48,319,214,488 size=688x700 on=G02
2026-12-03 14:24:02 UTC  READINGS  places=25 letters=50 seen_sha256=b8955f18fff8c73c9f8af5ebe86401e5709f5338bdbf45000ab6d2b4aa346923
2026-12-03 14:25:14 UTC  CROP  P04 P04_c02.jpg scan_box=1129,507,1215,565 size=700x472
2026-12-03 14:25:14 UTC  CROP  P11 P11_c02.jpg scan_box=1348,722,1659,827 size=700x236
2026-12-03 14:25:14 UTC  CROP  X01 X01_c01.jpg scan_box=1430,1782,1611,1890 size=700x418 on=G05
2026-12-03 14:25:15 UTC  CROP  X02 X02_c01.jpg scan_box=853,2097,1031,2200 size=700x405 on=G06
2026-12-03 14:28:28 UTC  APPLY  places=25 changed=17 page_sha256=0fc0fe58fd339b316deba47d6754d3ea9e61aaf4f8cada62a1b7251874f1b5f4 answers_sha256=73ded703674fd8c4a55a6eff34b92df2b0ac587a791e333c8670f7ca0c01ee10 unknown_commands=0
2026-12-03 14:28:28 UTC  DONE  all conditions hold
```
