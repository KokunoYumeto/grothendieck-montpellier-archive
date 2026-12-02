# How the run worked: Q126_03_126_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_03_126_014

Page: cote 126, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 24 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:53 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=38
2026-12-02 11:45:05 UTC  CROP  P01 P01_c01.jpg scan_box=208,62,524,267 size=700x454
2026-12-02 11:45:05 UTC  CROP  P01 P01_c02.jpg scan_box=328,248,768,466 size=700x347
2026-12-02 11:45:05 UTC  CROP  P05 P05_c01.jpg scan_box=1069,225,1129,275 size=700x583
2026-12-02 11:45:05 UTC  CROP  P06 P06_c01.jpg scan_box=1415,172,1671,270 size=700x268
2026-12-02 11:45:06 UTC  CROP  P09 P09_c01.jpg scan_box=1027,345,1109,431 size=667x700
2026-12-02 11:45:06 UTC  CROP  P12 P12_c01.jpg scan_box=283,563,406,639 size=700x433
2026-12-02 11:45:06 UTC  CROP  P14 P14_c01.jpg scan_box=358,504,952,586 size=700x97
2026-12-02 11:45:06 UTC  CROP  P14 P14_c02.jpg scan_box=932,488,1608,581 size=700x96
2026-12-02 11:45:06 UTC  CROP  P15 P15_c01.jpg scan_box=1083,545,1494,616 size=700x121
2026-12-02 11:45:07 UTC  CROP  P18 P18_c01.jpg scan_box=913,635,998,717 size=700x675
2026-12-02 11:45:07 UTC  CROP  P19 P19_c01.jpg scan_box=634,767,695,827 size=700x689
2026-12-02 11:45:07 UTC  CROP  P20 P20_c01.jpg scan_box=245,899,883,1018 size=700x131
2026-12-02 11:45:07 UTC  CROP  P20 P20_c02.jpg scan_box=268,1103,713,1358 size=700x401 on=G04
2026-12-02 11:45:08 UTC  CROP  P21 P21_c01.jpg scan_box=1310,809,1421,901 size=700x580
2026-12-02 11:45:08 UTC  CROP  P22 P22_c01.jpg scan_box=1415,847,1619,908 size=700x209
2026-12-02 11:45:08 UTC  CROP  P23 P23_c01.jpg scan_box=954,952,1180,1012 size=700x186
2026-12-02 11:45:08 UTC  CROP  P24 P24_c01.jpg scan_box=1392,925,1614,1009 size=700x265
2026-12-02 11:45:09 UTC  CROP  P25 P25_c01.jpg scan_box=1422,1024,1664,1106 size=700x237
2026-12-02 11:45:09 UTC  CROP  P26 P26_c01.jpg scan_box=1009,1091,1244,1152 size=700x182
2026-12-02 11:45:09 UTC  CROP  P27 P27_c01.jpg scan_box=1277,1108,1487,1177 size=700x230
2026-12-02 11:45:09 UTC  CROP  P28 P28_c01.jpg scan_box=1067,1272,1332,1361 size=700x235
2026-12-02 11:45:10 UTC  CROP  P29 P29_c01.jpg scan_box=961,1448,1372,1554 size=700x181
2026-12-02 11:45:10 UTC  CROP  P30 P30_c01.jpg scan_box=919,1570,1253,1670 size=700x210
2026-12-02 11:45:10 UTC  CROP  P31 P31_c01.jpg scan_box=1381,1572,1496,1657 size=700x517
2026-12-02 11:45:10 UTC  CROP  P32 P32_c01.jpg scan_box=915,1674,1383,1775 size=700x151
2026-12-02 11:45:11 UTC  CROP  P33 P33_c01.jpg scan_box=494,1812,582,1897 size=700x676
2026-12-02 11:45:11 UTC  CROP  P34 P34_c01.jpg scan_box=1207,1755,1332,1834 size=700x442
2026-12-02 11:45:11 UTC  CROP  P35 P35_c01.jpg scan_box=356,1885,980,1987 size=700x114
2026-12-02 11:45:11 UTC  CROP  P36 P36_c01.jpg scan_box=1015,1939,1506,2041 size=700x145
2026-12-02 11:45:12 UTC  CROP  P37 P37_c01.jpg scan_box=1132,2026,1215,2089 size=700x531
2026-12-02 11:45:12 UTC  CROP  P38 P38_c01.jpg scan_box=1385,2006,1664,2089 size=700x208
2026-12-02 11:45:58 UTC  CROP  P27 P27_c02.jpg scan_box=1472,1108,1645,1178 size=700x283
2026-12-02 11:45:58 UTC  CROP  P35 P35_c02.jpg scan_box=649,1874,776,1968 size=700x518
2026-12-02 11:46:47 UTC  READINGS  places=29 letters=56 seen_sha256=7fe121596194d3d8f1511990955c7a1f4985ba02046e3356df1512b8b981b3a9
2026-12-02 11:47:32 UTC  CROP  P14 P14_c03.jpg scan_box=394,506,576,559 size=700x204
2026-12-02 11:47:32 UTC  CROP  P20 P20_c03.jpg scan_box=253,906,426,1113 size=585x700
2026-12-02 11:48:29 UTC  CROP  X01 X01_c01.jpg scan_box=1122,1022,1193,1097 size=663x700 on=G03
2026-12-02 11:49:54 UTC  APPLY  places=29 changed=5 page_sha256=cdd7fe30153ea3bf61168301016f0d3aaf207ca5fcf5ee781fe7573287096d94 answers_sha256=01de2f5471de08627cf90f78f25daab184f625cc356e158849d53977b38c64d2 unknown_commands=0
2026-12-02 11:49:54 UTC  DONE  all conditions hold
2026-12-02 12:01:53 UTC  DONE  all conditions hold
```
