# How the run worked: FIXA71_83_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_143

Page: cote 83, scan 143. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 44 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:52:42 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=0
2026-12-01 10:53:15 UTC  CROP  P01 P01_c01.jpg scan_box=464,58,645,147 size=700x344
2026-12-01 10:53:16 UTC  CROP  P02 P02_c01.jpg scan_box=782,78,963,155 size=700x298
2026-12-01 10:53:17 UTC  CROP  P03 P03_c01.jpg scan_box=419,180,546,233 size=700x292
2026-12-01 10:53:18 UTC  CROP  P04 P04_c01.jpg scan_box=649,263,965,387 size=700x275 on=page.jpg
2026-12-01 10:53:19 UTC  CROP  P04 P04_c02.jpg scan_box=928,255,1108,387 size=700x513 on=page.jpg
2026-12-01 10:53:20 UTC  CROP  P04 P04_c03.jpg scan_box=1088,271,1343,431 size=700x439 on=page.jpg
2026-12-01 10:53:21 UTC  CROP  P05 P05_c01.jpg scan_box=298,567,709,672 size=700x179
2026-12-01 10:53:22 UTC  CROP  P06 P06_c01.jpg scan_box=1300,580,1453,663 size=700x380
2026-12-01 10:53:22 UTC  CROP  P07 P07_c01.jpg scan_box=651,687,737,769 size=700x667
2026-12-01 10:53:24 UTC  CROP  P08 P08_c01.jpg scan_box=807,682,886,773 size=608x700
2026-12-01 10:53:24 UTC  CROP  P09 P09_c01.jpg scan_box=489,804,681,901 size=700x354
2026-12-01 10:53:25 UTC  CROP  P10 P10_c01.jpg scan_box=1416,759,1569,861 size=700x467
2026-12-01 10:53:26 UTC  CROP  P11 P11_c01.jpg scan_box=406,903,833,1000 size=700x159
2026-12-01 10:53:26 UTC  CROP  P11 P11_c02.jpg scan_box=845,895,1097,985 size=700x250
2026-12-01 10:53:27 UTC  CROP  P12 P12_c01.jpg scan_box=1137,852,1279,964 size=700x552
2026-12-01 10:53:28 UTC  CROP  P13 P13_c01.jpg scan_box=1214,886,1288,955 size=700x653
2026-12-01 10:53:29 UTC  CROP  P14 P14_c01.jpg scan_box=557,1125,764,1215 size=700x304
2026-12-01 10:53:29 UTC  CROP  P15 P15_c01.jpg scan_box=287,1252,458,1342 size=700x368
2026-12-01 10:53:52 UTC  CROP  P16 P16_c01.jpg scan_box=854,1195,1082,1272 size=700x236
2026-12-01 10:53:53 UTC  CROP  P17 P17_c01.jpg scan_box=1211,1190,1310,1267 size=700x544
2026-12-01 10:53:53 UTC  CROP  P18 P18_c01.jpg scan_box=266,1364,462,1472 size=700x386
2026-12-01 10:53:54 UTC  CROP  P19 P19_c01.jpg scan_box=1577,1268,1659,1337 size=700x589
2026-12-01 10:53:55 UTC  CROP  P20 P20_c01.jpg scan_box=1024,1515,1191,1602 size=700x365
2026-12-01 10:53:55 UTC  CROP  P21 P21_c01.jpg scan_box=1332,1509,1497,1589 size=700x339
2026-12-01 10:53:56 UTC  CROP  P22 P22_c01.jpg scan_box=404,1638,633,1736 size=700x300
2026-12-01 10:53:56 UTC  CROP  P23 P23_c01.jpg scan_box=791,1620,989,1719 size=700x350
2026-12-01 10:53:57 UTC  CROP  P24 P24_c01.jpg scan_box=1098,1613,1271,1706 size=700x376
2026-12-01 10:53:57 UTC  CROP  P25 P25_c01.jpg scan_box=1209,1792,1376,1865 size=700x306
2026-12-01 10:53:58 UTC  CROP  P26 P26_c01.jpg scan_box=718,1870,876,1954 size=700x372
2026-12-01 10:53:59 UTC  CROP  P27 P27_c01.jpg scan_box=1423,1876,1533,1956 size=700x509
2026-12-01 10:53:59 UTC  CROP  P28 P28_c01.jpg scan_box=1119,1974,1293,2047 size=700x294
2026-12-01 10:53:59 UTC  CROP  P29 P29_c01.jpg scan_box=1300,1959,1487,2040 size=700x303
2026-12-01 10:54:00 UTC  CROP  P30 P30_c01.jpg scan_box=680,2100,1105,2236 size=700x224
2026-12-01 10:54:00 UTC  CROP  P30 P30_c02.jpg scan_box=1124,2104,1658,2253 size=700x195
2026-12-01 10:54:01 UTC  CROP  P30 P30_c03.jpg scan_box=1494,2105,1670,2273 size=700x668 on=page.jpg
2026-12-01 10:54:02 UTC  CROP  P31 P31_c01.jpg scan_box=34,2179,455,2276 size=700x161
2026-12-01 10:54:02 UTC  CROP  P31 P31_c02.jpg scan_box=358,2152,670,2262 size=700x247
2026-12-01 10:54:02 UTC  CROP  P31 P31_c03.jpg scan_box=62,2237,396,2315 size=700x163
2026-12-01 10:54:03 UTC  CROP  P31 P31_c04.jpg scan_box=326,2218,759,2316 size=700x158
2026-12-01 10:54:18 UTC  CROP  P31 P31_c05.jpg scan_box=27,2169,399,2345 size=700x331 on=page.jpg
2026-12-01 10:54:19 UTC  CROP  P31 P31_c06.jpg scan_box=366,2121,682,2345 size=700x496 on=page.jpg
2026-12-01 10:54:19 UTC  CROP  P30 P30_c04.jpg scan_box=1598,2069,1674,2201 size=403x700 on=page.jpg
2026-12-01 10:54:19 UTC  CROP  P05 P05_c02.jpg scan_box=444,599,533,661 size=700x488
2026-12-01 10:54:20 UTC  CROP  P25 P25_c02.jpg scan_box=1222,1793,1275,1860 size=554x700
2026-12-01 10:54:51 UTC  READINGS  places=31 letters=42 seen_sha256=4717a68a82f5f3be7cbec07daad5c944dc8e49f06573e42e5d16bd43a5bfd206
2026-12-01 10:56:05 UTC  APPLY  places=31 changed=5 page_sha256=02479b8786a5b3363beb58be0a7a5c036127f596c230183fd1451c2afe958316 answers_sha256=b40583787500a5317a2ec90206410090898df9f1ce35856b3aff8ff471473e19 unknown_commands=0
2026-12-01 10:56:15 UTC  DONE  all conditions hold
2026-12-01 15:31:35 UTC  DONE  all conditions hold
```
