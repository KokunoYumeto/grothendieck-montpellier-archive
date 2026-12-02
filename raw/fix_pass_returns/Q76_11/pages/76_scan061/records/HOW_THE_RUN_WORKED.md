# How the run worked: Q76_11_76_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_11_76_061

Page: cote 76, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 5 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 29 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:04 UTC  PLACES  places=35 pictures=5 his=0 placed_by_map=37
2026-12-02 09:11:22 UTC  CROP  P01 P01_c01.jpg scan_box=242,48,295,112 size=580x700
2026-12-02 09:11:22 UTC  CROP  P02 P02_c01.jpg scan_box=417,44,550,105 size=700x321
2026-12-02 09:11:22 UTC  CROP  P03 P03_c01.jpg scan_box=1013,63,1553,128 size=700x84
2026-12-02 09:11:22 UTC  CROP  P04 P04_c01.jpg scan_box=775,131,949,194 size=700x253
2026-12-02 09:11:22 UTC  CROP  P05 P05_c01.jpg scan_box=245,178,317,249 size=700x690
2026-12-02 09:11:22 UTC  CROP  P06 P06_c01.jpg scan_box=1045,206,1586,272 size=700x85
2026-12-02 09:11:22 UTC  CROP  P07 P07_c01.jpg scan_box=649,278,1075,319 size=700x67
2026-12-02 09:11:23 UTC  CROP  P07 P07_c02.jpg scan_box=1067,263,1347,319 size=700x140
2026-12-02 09:11:23 UTC  CROP  P08 P08_c01.jpg scan_box=248,279,318,359 size=612x700
2026-12-02 09:11:23 UTC  CROP  P09 P09_c01.jpg scan_box=1063,302,1639,359 size=700x69
2026-12-02 09:11:23 UTC  CROP  P10 P10_c01.jpg scan_box=1063,510,1219,582 size=700x323
2026-12-02 09:11:23 UTC  CROP  P11 P11_c01.jpg scan_box=260,630,338,711 size=674x700
2026-12-02 09:11:24 UTC  CROP  P12 P12_c01.jpg scan_box=1031,635,1623,705 size=700x83
2026-12-02 09:11:24 UTC  CROP  P13 P13_c01.jpg scan_box=1242,783,1545,857 size=700x171
2026-12-02 09:11:24 UTC  CROP  P14 P14_c01.jpg scan_box=911,935,971,1000 size=646x700
2026-12-02 09:11:24 UTC  CROP  P18 P18_c01.jpg scan_box=334,1136,413,1210 size=700x656
2026-12-02 09:11:24 UTC  CROP  P19 P19_c01.jpg scan_box=428,1130,565,1204 size=700x378
2026-12-02 09:11:25 UTC  CROP  P20 P20_c01.jpg scan_box=334,1208,410,1289 size=657x700
2026-12-02 09:11:25 UTC  CROP  P21 P21_c01.jpg scan_box=424,1211,580,1289 size=700x350
2026-12-02 09:11:25 UTC  CROP  P22 P22_c01.jpg scan_box=709,1211,1203,1283 size=700x102
2026-12-02 09:12:03 UTC  CROP  P23 P23_c01.jpg scan_box=1260,1310,1571,1393 size=700x187
2026-12-02 09:12:03 UTC  CROP  P24 P24_c01.jpg scan_box=343,1324,425,1410 size=667x700
2026-12-02 09:12:04 UTC  CROP  P25 P25_c01.jpg scan_box=424,1324,573,1402 size=700x366
2026-12-02 09:12:04 UTC  CROP  P26 P26_c01.jpg scan_box=719,1334,1224,1416 size=700x114
2026-12-02 09:12:04 UTC  CROP  P27 P27_c01.jpg scan_box=1255,1372,1492,1453 size=700x239
2026-12-02 09:12:04 UTC  CROP  P28 P28_c01.jpg scan_box=1471,1368,1659,1437 size=700x257
2026-12-02 09:12:04 UTC  CROP  P29 P29_c01.jpg scan_box=357,1442,424,1517 size=625x700
2026-12-02 09:12:05 UTC  CROP  P30 P30_c01.jpg scan_box=437,1443,590,1517 size=700x339
2026-12-02 09:12:05 UTC  CROP  P31 P31_c01.jpg scan_box=1145,1526,1248,1611 size=700x578
2026-12-02 09:12:05 UTC  CROP  P32 P32_c01.jpg scan_box=1436,1529,1499,1613 size=525x700
2026-12-02 09:12:05 UTC  CROP  P33 P33_c01.jpg scan_box=305,1855,434,1944 size=700x483
2026-12-02 09:12:05 UTC  CROP  P35 P35_c01.jpg scan_box=334,2131,465,2192 size=700x326
2026-12-02 09:12:06 UTC  CROP  P36 P36_c01.jpg scan_box=552,2081,975,2234 size=700x253
2026-12-02 09:12:06 UTC  CROP  P36 P36_c02.jpg scan_box=967,2062,1338,2174 size=700x211
2026-12-02 09:12:06 UTC  CROP  P37 P37_c01.jpg scan_box=590,2263,830,2341 size=700x228
2026-12-02 09:12:06 UTC  CROP  P37 P37_c02.jpg scan_box=971,2255,1300,2339 size=700x179
2026-12-02 09:12:06 UTC  CROP  P46 P46_c01.jpg scan_box=36,16,185,380 size=287x700
2026-12-02 09:12:06 UTC  CROP  P47 P47_c01.jpg scan_box=32,1128,177,1521 size=258x700
2026-12-02 09:13:16 UTC  READINGS  places=35 letters=66 seen_sha256=b59bbcb8f5a2577fcbe1628c6ebf6ca9b1ada065d8578439e703adb57cd41279
2026-12-02 09:14:59 UTC  CROP  P37 P37_c03.jpg scan_box=806,2274,962,2335 size=700x274
2026-12-02 09:16:25 UTC  APPLY  places=35 changed=16 page_sha256=f9fbd39c364aa210bcd3373bfb063c9516ef43a4cfd5c157c0edda9c286b0097 answers_sha256=8d0b71a9a544ddbc182bcb378946db758cd6dd26805e85ccc8e16321fd93bc08 unknown_commands=0
2026-12-02 09:16:25 UTC  DONE  all conditions hold
2026-12-02 09:35:50 UTC  DONE  all conditions hold
```
