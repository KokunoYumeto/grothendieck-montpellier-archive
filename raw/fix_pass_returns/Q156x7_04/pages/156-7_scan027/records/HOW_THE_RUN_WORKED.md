# How the run worked: Q156x7_04_156-7_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_04_156-7_027

Page: cote 156-7, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 09:38:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 26 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:33:05 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=40
2026-12-03 09:34:19 UTC  CROP  P03 P03_c01.jpg scan_box=937,142,1041,205 size=700x424
2026-12-03 09:34:19 UTC  CROP  P03 P03_c02.jpg scan_box=1201,305,1430,396 size=700x278
2026-12-03 09:34:19 UTC  CROP  P04 P04_c01.jpg scan_box=954,514,1078,573 size=700x333
2026-12-03 09:34:19 UTC  CROP  P08 P08_c01.jpg scan_box=1110,619,1252,688 size=700x340
2026-12-03 09:34:20 UTC  CROP  P11 P11_c01.jpg scan_box=322,788,493,868 size=700x327
2026-12-03 09:34:20 UTC  CROP  P14 P14_c01.jpg scan_box=1247,962,1573,1041 size=700x170
2026-12-03 09:34:20 UTC  CROP  P15 P15_c01.jpg scan_box=845,1028,1246,1119 size=700x159
2026-12-03 09:34:20 UTC  CROP  P16 P16_c01.jpg scan_box=300,1180,645,1264 size=700x170
2026-12-03 09:34:20 UTC  CROP  P17 P17_c01.jpg scan_box=1453,1268,1629,1337 size=700x274
2026-12-03 09:34:20 UTC  CROP  P19 P19_c01.jpg scan_box=340,1465,537,1550 size=700x302
2026-12-03 09:34:20 UTC  CROP  P20 P20_c01.jpg scan_box=488,1459,659,1538 size=700x323
2026-12-03 09:34:21 UTC  CROP  P22 P22_c01.jpg scan_box=322,1549,562,1640 size=700x265
2026-12-03 09:34:21 UTC  CROP  P24 P24_c01.jpg scan_box=1007,1523,1394,1608 size=700x154
2026-12-03 09:34:21 UTC  CROP  P25 P25_c01.jpg scan_box=311,1623,611,1724 size=700x236
2026-12-03 09:34:21 UTC  CROP  P26 P26_c01.jpg scan_box=1068,1578,1511,1683 size=700x166
2026-12-03 09:34:21 UTC  CROP  P28 P28_c01.jpg scan_box=586,1824,874,1928 size=700x253
2026-12-03 09:34:21 UTC  CROP  P29 P29_c01.jpg scan_box=798,1837,932,1916 size=700x413
2026-12-03 09:34:21 UTC  CROP  P30 P30_c01.jpg scan_box=1393,1813,1490,1905 size=700x664
2026-12-03 09:34:22 UTC  CROP  P31 P31_c01.jpg scan_box=355,1942,678,2033 size=700x197
2026-12-03 09:34:22 UTC  CROP  P32 P32_c01.jpg scan_box=797,1919,957,1991 size=700x315
2026-12-03 09:34:22 UTC  CROP  P33 P33_c01.jpg scan_box=1053,1907,1268,1985 size=700x254
2026-12-03 09:34:22 UTC  CROP  P34 P34_c01.jpg scan_box=1227,1854,1417,1965 size=700x409
2026-12-03 09:34:22 UTC  CROP  P36 P36_c01.jpg scan_box=871,1974,1056,2062 size=700x333
2026-12-03 09:34:23 UTC  CROP  P37 P37_c01.jpg scan_box=348,2101,439,2197 size=664x700
2026-12-03 09:34:23 UTC  CROP  P38 P38_c01.jpg scan_box=1123,2045,1199,2133 size=605x700
2026-12-03 09:34:23 UTC  CROP  P39 P39_c01.jpg scan_box=1248,2035,1342,2129 size=700x700
2026-12-03 09:34:23 UTC  CROP  P40 P40_c01.jpg scan_box=361,2162,627,2248 size=700x226
2026-12-03 09:34:24 UTC  CROP  P41 P41_c01.jpg scan_box=1392,2119,1583,2199 size=700x293
2026-12-03 09:34:24 UTC  CROP  P42 P42_c01.jpg scan_box=363,2218,565,2309 size=700x315
2026-12-03 09:34:24 UTC  CROP  P43 P43_c01.jpg scan_box=697,2209,867,2288 size=700x325
2026-12-03 09:34:24 UTC  CROP  P44 P44_c01.jpg scan_box=886,2212,972,2284 size=700x586
2026-12-03 09:34:24 UTC  CROP  P45 P45_c01.jpg scan_box=1003,2186,1208,2278 size=700x314
2026-12-03 09:34:24 UTC  CROP  P46 P46_c01.jpg scan_box=43,147,251,259 size=700x377 on=page.jpg
2026-12-03 09:34:25 UTC  CROP  P47 P47_c01.jpg scan_box=31,306,227,426 size=700x429 on=page.jpg
2026-12-03 09:34:25 UTC  CROP  P48 P48_c01.jpg scan_box=7,326,438,828 size=601x700 on=page.jpg
2026-12-03 09:34:25 UTC  CROP  X01 X01_c01.jpg scan_box=454,74,616,136 size=700x268 on=G01
2026-12-03 09:35:04 UTC  CROP  P10 P10_c01.jpg scan_box=934,700,1023,772 size=700x566
2026-12-03 09:35:50 UTC  READINGS  places=34 letters=64 seen_sha256=0f0f9a7e7688d8bfa029b57980bb4049443448be6317046c43341fa730f5c5b6
2026-12-03 09:38:09 UTC  APPLY  places=34 changed=16 page_sha256=c6297c040c0a489fade4538aed63483cbc6e4feb590b58bdb13017cda28505a9 answers_sha256=b453ffa84db9305ce73c084a3b8cb84f0660bf34e3ae77e283144edda4b963dd unknown_commands=0
2026-12-03 09:38:09 UTC  DONE  all conditions hold
```
